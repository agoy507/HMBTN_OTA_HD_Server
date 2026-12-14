#!/usr/bin/env python3
"""Build one or more HDPK v1 delta .pak layers for HMBTN_OTA_HD_Server (100% pure Python stdlib).

Supports:
  - Packing folders of `texpage-P{bpp}-{th}-{ph}-{tw}x{tht}-{ox}-{oy}-{pw}x{ph}[_P{min}-{max}].png`
    (with optional RGBA or .rgba metadata) into valid HDPK v1 QOI `.pak` files.
  - Injecting Tombstone entries (`width=0, height=0, qoi_size=0`) via `--tombstones <json>` so a
    high-priority hotfix layer can disable problematic textures in the Base PKG without reinstalling.
  - Automatic size splitting (`--max-mb 25`) into `_p1.pak`, `_p2.pak`, ... to stay cleanly under
    GitHub Pages / Git size limits and PS4 OTA streaming budgets.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
import struct
import sys
import zlib

MAGIC_HDPK = 0x4B504448  # 'HDPK'
HDPK_VERSION = 1

TEX_KEY_RE = re.compile(
    r"^texpage-P(4|8|16)-([0-9a-fA-F]+)(?:-([0-9a-fA-F]+))?"
    r"-(\d+)x(\d+)-(\d+)-(\d+)-(\d+)x(\d+)(?:-P(\d+)-(\d+))?$"
)


def parse_texpage_key_full(name: str) -> tuple[int, int, int, int, int, int, int, int, int]:
    """Parse texpage stem into (bpp, pal_start, pal_words, pal_hash, ox, oy, pw, ph, tex_hash)."""
    m = TEX_KEY_RE.match(name)
    if not m:
        raise ValueError(f"Invalid texpage key: {name}")
    bpp_s, th_s, ph_s, _tw, _tht, ox_s, oy_s, pw_s, ph2_s, pmin_s, pmax_s = m.groups()
    bpp = int(bpp_s)
    th = int(th_s, 16)
    ph = int(ph_s, 16) if ph_s else 0
    ox, oy = int(ox_s), int(oy_s)
    pw, ph2 = int(pw_s), int(ph2_s)
    pmin = int(pmin_s) if pmin_s is not None else 0
    pmax = int(pmax_s) if pmax_s is not None else (15 if bpp == 4 else (255 if bpp == 8 else 0))
    pal_words = (pmax - pmin + 1) if bpp in (4, 8) else 0
    return bpp, pmin, pal_words, ph, ox, oy, pw, ph2, th


def read_png_rgba(path: Path) -> tuple[int, int, bytes]:
    """Pure-Python 8-bit PNG decoder (RGBA/RGB/Indexed/Gray/GrayAlpha -> RGBA8888 bytes)."""
    b = path.read_bytes()
    if b[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"Not a PNG file: {path}")
    pos = 8
    idat = bytearray()
    w = h = ct = bd = 0
    plte = None
    trns = None
    while pos < len(b):
        ln, tag = struct.unpack(">I4s", b[pos : pos + 8])
        data = b[pos + 8 : pos + 8 + ln]
        pos += 12 + ln
        if tag == b"IHDR":
            w, h, bd, ct, _c, _f, il = struct.unpack(">IIBBBBB", data)
            if bd != 8 or il != 0:
                raise ValueError(f"Unsupported PNG bitdepth={bd} interlace={il} in {path}")
        elif tag == b"PLTE":
            plte = data
        elif tag == b"tRNS":
            trns = data
        elif tag == b"IDAT":
            idat += data

    ch = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[ct]
    raw = zlib.decompress(bytes(idat))
    stride = w * ch
    out = bytearray(w * h * 4)
    prev = bytearray(stride)
    p = 0
    for y in range(h):
        flt = raw[p]
        line = bytearray(raw[p + 1 : p + 1 + stride])
        p += 1 + stride
        if flt == 1:
            for i in range(ch, stride):
                line[i] = (line[i] + line[i - ch]) & 255
        elif flt == 2:
            for i in range(stride):
                line[i] = (line[i] + prev[i]) & 255
        elif flt == 3:
            for i in range(stride):
                a = line[i - ch] if i >= ch else 0
                line[i] = (line[i] + ((a + prev[i]) >> 1)) & 255
        elif flt == 4:
            for i in range(stride):
                a = line[i - ch] if i >= ch else 0
                bb = prev[i]
                c = prev[i - ch] if i >= ch else 0
                pa, pb, pc = abs(bb - c), abs(a - c), abs(a + bb - 2 * c)
                pr = a if (pa <= pb and pa <= pc) else (bb if pb <= pc else c)
                line[i] = (line[i] + pr) & 255
        prev = line
        for x in range(w):
            o = (y * w + x) * 4
            if ct == 6:
                out[o : o + 4] = line[x * 4 : x * 4 + 4]
            elif ct == 2:
                out[o : o + 3] = line[x * 3 : x * 3 + 3]
                out[o + 3] = 255
            elif ct == 3:
                idx = line[x]
                out[o : o + 3] = plte[idx * 3 : idx * 3 + 3]
                out[o + 3] = trns[idx] if trns and idx < len(trns) else 255
            elif ct == 0:
                out[o] = out[o + 1] = out[o + 2] = line[x]
                out[o + 3] = 255
            elif ct == 4:
                out[o] = out[o + 1] = out[o + 2] = line[x * 2]
                out[o + 3] = line[x * 2 + 1]
    return w, h, bytes(out)


def qoi_encode_rgba(rgba: bytes, w: int, h: int) -> bytes:
    """Encode tight RGBA8888 bytes to QOI stream (channels=4, colorspace=0)."""
    out = bytearray(struct.pack(">4sIIBB", b"qoif", w, h, 4, 0))
    index = [0] * 64
    pr, pg, pb, pa = 0, 0, 0, 255
    prev_px = 0xFF000000
    run = 0
    n = w * h
    mv = memoryview(rgba)
    for i in range(0, n * 4, 4):
        r, g, b, a = mv[i], mv[i + 1], mv[i + 2], mv[i + 3]
        px = r | (g << 8) | (b << 16) | (a << 24)
        if px == prev_px:
            run += 1
            if run == 62 or i + 4 >= n * 4:
                out.append(0xC0 | (run - 1))
                run = 0
            continue
        if run > 0:
            out.append(0xC0 | (run - 1))
            run = 0
        hidx = (r * 3 + g * 5 + b * 7 + a * 11) & 63
        if index[hidx] == px:
            out.append(hidx)
        else:
            index[hidx] = px
            if a == pa:
                vr = ((r - pr + 128) & 255) - 128
                vg = ((g - pg + 128) & 255) - 128
                vb = ((b - pb + 128) & 255) - 128
                vg_r = vr - vg
                vg_b = vb - vg
                if -2 <= vr <= 1 and -2 <= vg <= 1 and -2 <= vb <= 1:
                    out.append(0x40 | ((vr + 2) << 4) | ((vg + 2) << 2) | (vb + 2))
                elif -32 <= vg <= 31 and -8 <= vg_r <= 7 and -8 <= vg_b <= 7:
                    out.append(0x80 | (vg + 32))
                    out.append(((vg_r + 8) << 4) | (vg_b + 8))
                else:
                    out.extend((0xFE, r, g, b))
            else:
                out.extend((0xFF, r, g, b, a))
        pr, pg, pb, pa = r, g, b, a
        prev_px = px
    out.extend(b"\x00\x00\x00\x00\x00\x00\x00\x01")
    return bytes(out)


def write_hdpk_v1(out_pak: Path, records: list[tuple[tuple, int, int, bytes]]) -> dict:
    """Serialize list of ((bpp, pal_start, pal_words, pal_hash, ox, oy, pw, ph, tex_hash), w, h, qoi) -> HDPK v1."""
    # Deduplicate exact texture payloads by (w, h, qoi) only when identical, or keep 1:1 with unique hashes
    encoded: list[tuple[int, int, bytes]] = []
    buckets: dict[tuple, dict] = defaultdict(lambda: defaultdict(list))

    seen_key = set()
    for key_tuple, w, h, qoi in records:
        if key_tuple in seen_key:
            continue
        seen_key.add(key_tuple)
        bpp, pal_start, pal_words, pal_hash, ox, oy, pw, ph2, tex_hash = key_tuple
        tid = len(encoded)
        encoded.append((w, h, qoi))
        buckets[(bpp, pal_start, pal_words, pal_hash)][(ox, oy, pw, ph2)].append((tex_hash, tid))

    pal_rows = []
    rect_rows = []
    entry_rows = []
    for bpp, pal_start, pal_words, pal_hash in sorted(buckets.keys()):
        rect_map = buckets[(bpp, pal_start, pal_words, pal_hash)]
        first_rect = len(rect_rows)
        for ox, oy, pw, ph2 in sorted(rect_map.keys(), key=lambda r: (r[2] * r[3], r[0], r[1], r[2], r[3])):
            elist = sorted(rect_map[(ox, oy, pw, ph2)], key=lambda x: x[0])
            first_entry = len(entry_rows)
            seen_th = None
            cnt = 0
            for th, tid in elist:
                if th != seen_th:
                    entry_rows.append((th, tid))
                    seen_th = th
                    cnt += 1
            rect_rows.append((first_entry, cnt, ox, oy, pw, ph2))
        pal_rows.append((pal_hash, first_rect, len(rect_rows) - first_rect, bpp, pal_start, pal_words))

    qoi_total = sum(len(q) for _, _, q in encoded)
    out_pak.parent.mkdir(parents=True, exist_ok=True)
    with out_pak.open("wb") as f:
        f.write(
            struct.pack(
                "<IIIIIIQ",
                MAGIC_HDPK,
                HDPK_VERSION,
                len(encoded),
                len(pal_rows),
                len(rect_rows),
                len(entry_rows),
                qoi_total,
            )
        )
        off = 0
        for w, h, qoi in encoded:
            f.write(struct.pack("<QIHH", off, len(qoi), w, h))
            off += len(qoi)
        for ph, fr, rc, bpp, pal_start, pw_cnt in pal_rows:
            f.write(struct.pack("<QIHBBHHI", ph, fr, rc, bpp, pal_start, pw_cnt, 0, 0))
        for fe, ec, ox, oy, pw, ph2 in rect_rows:
            f.write(struct.pack("<IHHHHHH", fe, ec, ox, oy, pw, ph2, 0))
        for th, tid in entry_rows:
            f.write(struct.pack("<QII", th, tid, 0))
        for _, _, qoi in encoded:
            f.write(qoi)

    with out_pak.open("rb") as f:
        sha256 = hashlib.file_digest(f, "sha256").hexdigest()
    return {
        "file": str(out_pak),
        "bytes": out_pak.stat().st_size,
        "sha256": sha256,
        "tex_count": len(encoded),
        "pal_count": len(pal_rows),
        "rect_count": len(rect_rows),
        "entry_count": len(entry_rows),
    }


def collect_records(input_dirs: list[Path], tombstone_json: Path | None) -> list[tuple[tuple, int, int, bytes]]:
    records: list[tuple[tuple, int, int, bytes]] = []
    # Tombstones first so if both tombstone & PNG accidentally collide, explicit tombstone wins cleanly
    if tombstone_json is not None:
        raw = json.loads(tombstone_json.read_text(encoding="utf-8"))
        items = raw.get("tombstones", raw) if isinstance(raw, dict) else raw
        for item in items:
            if isinstance(item, str):
                key_t = parse_texpage_key_full(Path(item).stem)
            elif isinstance(item, dict) and "key" in item:
                key_t = parse_texpage_key_full(Path(item["key"]).stem)
            elif isinstance(item, dict):
                key_t = (
                    int(item["bpp"]),
                    int(item.get("pal_start", 0)),
                    int(item.get("pal_words", 16 if int(item["bpp"]) == 4 else 256)),
                    int(str(item["pal_hash"]), 16),
                    int(item["ox"]),
                    int(item["oy"]),
                    int(item["pw"]),
                    int(item["ph"]),
                    int(str(item["tex_hash"]), 16),
                )
            else:
                raise ValueError(f"Unsupported tombstone entry: {item}")
            records.append((key_t, 0, 0, b""))

    for d in input_dirs:
        if not d.is_dir():
            raise FileNotFoundError(f"Missing input sprite dir: {d}")
        for p in sorted(d.rglob("texpage-*.png")):
            key_t = parse_texpage_key_full(p.stem)
            w, h, rgba = read_png_rgba(p)
            qoi = qoi_encode_rgba(rgba, w, h)
            records.append((key_t, w, h, qoi))
    return records


def build_split_paks(
    records: list[tuple[tuple, int, int, bytes]],
    out_pak: Path,
    max_mb: float,
) -> list[dict]:
    if not records:
        raise ValueError("No sprites or tombstones provided; refusing to emit empty delta .pak")

    max_bytes = int(max_mb * 1024 * 1024)
    # Estimate payload overhead generously: 128 B metadata per record + QOI blob
    chunks: list[list] = []
    cur: list = []
    cur_est = 64
    for rec in records:
        est = len(rec[3]) + 128
        if cur and (cur_est + est > max_bytes):
            chunks.append(cur)
            cur = [rec]
            cur_est = 64 + est
        else:
            cur.append(rec)
            cur_est += est
    if cur:
        chunks.append(cur)

    outputs: list[dict] = []
    if len(chunks) == 1:
        info = write_hdpk_v1(out_pak, chunks[0])
        if info["bytes"] > max_bytes:
            # Edge case if index tables pushed a single chunk slightly over max_bytes: force 2-way split
            mid = len(chunks[0]) // 2
            outputs.append(write_hdpk_v1(out_pak.with_name(f"{out_pak.stem}_p1{out_pak.suffix}"), chunks[0][:mid]))
            outputs.append(write_hdpk_v1(out_pak.with_name(f"{out_pak.stem}_p2{out_pak.suffix}"), chunks[0][mid:]))
        else:
            outputs.append(info)
    else:
        for idx, ch in enumerate(chunks, start=1):
            part_path = out_pak.with_name(f"{out_pak.stem}_p{idx}{out_pak.suffix}")
            outputs.append(write_hdpk_v1(part_path, ch))
    return outputs


def main() -> None:
    ap = argparse.ArgumentParser(description="Build HDPK v1 delta .pak layer(s) for HMBTN_OTA_HD_Server.")
    ap.add_argument("--input-dir", action="append", type=Path, default=[], help="Sprite PNG directory (repeatable)")
    ap.add_argument("--tombstones", type=Path, default=None, help="Optional JSON listing Base textures to suppress (0x0)")
    ap.add_argument("--out", required=True, type=Path, help="Output .pak path (e.g. layers/hd_layer_01_b2_harbour.pak)")
    ap.add_argument("--max-mb", type=float, default=25.0, help="Auto-split threshold in MiB (default: 25)")
    args = ap.parse_args()

    records = collect_records(args.input_dir, args.tombstones)
    results = build_split_paks(records, args.out, args.max_mb)
    print(json.dumps({"parts": results}, indent=2))


if __name__ == "__main__":
    main()
