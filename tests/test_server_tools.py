#!/usr/bin/env python3
"""Unit & integration tests for HMBTN_OTA_HD_Server delta layer builder and manifest publisher."""

from __future__ import annotations

import json
from pathlib import Path
import struct
import sys
import tempfile
import zlib

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build_delta_layer as bdl  # noqa: E402
import publish_manifest as pm  # noqa: E402


def write_test_png_rgba(path: Path, w: int, h: int, color: tuple[int, int, int, int]) -> None:
    r, g, b, a = color
    row = bytes((0,)) + bytes((r, g, b, a)) * w
    raw = row * h

    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw, 3))
        + chunk(b"IEND", b"")
    )
    path.write_bytes(png)


def qoi_decode_check(qoi: bytes) -> tuple[int, int, bytes]:
    magic, w, h, ch, _ = struct.unpack_from(">4sIIBB", qoi, 0)
    assert magic == b"qoif" and ch == 4
    total = w * h
    out = bytearray(total * 4)
    idx = [(0, 0, 0, 0)] * 64
    pr = pg = pb = 0
    pa = 255
    pos = 14
    end_limit = len(qoi) - 8
    px_i = 0
    while px_i < total:
        if pos >= end_limit:
            out[px_i * 4 : px_i * 4 + 4] = bytes((pr, pg, pb, pa))
            px_i += 1
            continue
        b1 = qoi[pos]
        pos += 1
        if b1 == 0xFE:
            pr, pg, pb = qoi[pos], qoi[pos + 1], qoi[pos + 2]
            pos += 3
            idx[(pr * 3 + pg * 5 + pb * 7 + pa * 11) & 63] = (pr, pg, pb, pa)
        elif b1 == 0xFF:
            pr, pg, pb, pa = qoi[pos], qoi[pos + 1], qoi[pos + 2], qoi[pos + 3]
            pos += 4
            idx[(pr * 3 + pg * 5 + pb * 7 + pa * 11) & 63] = (pr, pg, pb, pa)
        elif (b1 & 0xC0) == 0x00:
            pr, pg, pb, pa = idx[b1]
        elif (b1 & 0xC0) == 0x40:
            pr = (pr + ((b1 >> 4) & 3) - 2) & 255
            pg = (pg + ((b1 >> 2) & 3) - 2) & 255
            pb = (pb + (b1 & 3) - 2) & 255
            idx[(pr * 3 + pg * 5 + pb * 7 + pa * 11) & 63] = (pr, pg, pb, pa)
        elif (b1 & 0xC0) == 0x80:
            b2 = qoi[pos]
            pos += 1
            vg = (b1 & 0x3F) - 32
            vr = vg + ((b2 >> 4) & 0xF) - 8
            vb = vg + (b2 & 0xF) - 8
            pr = (pr + vr) & 255
            pg = (pg + vg) & 255
            pb = (pb + vb) & 255
            idx[(pr * 3 + pg * 5 + pb * 7 + pa * 11) & 63] = (pr, pg, pb, pa)
        else:
            run = (b1 & 0x3F) + 1
            for _ in range(run):
                out[px_i * 4 : px_i * 4 + 4] = bytes((pr, pg, pb, pa))
                px_i += 1
            continue
        out[px_i * 4 : px_i * 4 + 4] = bytes((pr, pg, pb, pa))
        px_i += 1
    return w, h, bytes(out)


def run_tests() -> None:
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        spr_dir = repo / "sprites"
        spr_dir.mkdir()

        fn1 = "texpage-P4-1122334455667788-aabbccddeeff0011-256x256-0-0-16x16-P0-15.png"
        fn2 = "texpage-P8-8877665544332211-1100ffeeddccbbaa-256x256-32-16-24x24.png"
        write_test_png_rgba(spr_dir / fn1, 64, 64, (12, 180, 240, 255))
        write_test_png_rgba(spr_dir / fn2, 96, 96, (250, 90, 40, 200))

        tomb_path = repo / "tombstones.json"
        tomb_path.write_text(
            json.dumps({"tombstones": ["texpage-P4-9999888877776666-aabbccddeeff0011-256x256-16-0-16x16"]}),
            encoding="utf-8",
        )

        recs = bdl.collect_records([spr_dir], tomb_path)
        assert len(recs) == 3

        pak_path = repo / "layers" / "hd_layer_01_test.pak"
        parts = bdl.build_split_paks(recs, pak_path, max_mb=25.0)
        assert len(parts) == 1
        assert parts[0]["tex_count"] == 3

        # Inspect binary header + verify QOI roundtrip + tombstone 0x0
        raw = pak_path.read_bytes()
        magic, ver, tc, pc, rc, ec, qsz = struct.unpack_from("<IIIIIIQ", raw, 0)
        assert (magic, ver, tc) == (bdl.MAGIC_HDPK, 1, 3)
        metas = [struct.unpack_from("<QIHH", raw, 32 + i * 16) for i in range(tc)]
        assert metas[0] == (0, 0, 0, 0), f"Tombstone meta expected (0,0,0,0), got {metas[0]}"
        blob_off = 32 + tc * 16 + pc * 24 + rc * 16 + ec * 16
        w1, h1, dec1 = qoi_decode_check(raw[blob_off + metas[1][0] : blob_off + metas[1][0] + metas[1][1]])
        assert (w1, h1) == (64, 64) and dec1[:4] == bytes((12, 180, 240, 255))

        # Test auto-split on tight --max-mb budget
        split_parts = bdl.build_split_paks(recs, repo / "layers" / "split_test.pak", max_mb=0.0004)
        assert len(split_parts) >= 2

        # Test publish_manifest + verify_manifest
        cfg_path = repo / "layers_config.json"
        mf_path = repo / "hd_manifest.json"
        cfg_path.write_text(
            json.dumps({
                "schema": 1,
                "pack_revision": 3,
                "min_launcher_ver": "02.07",
                "latest_launcher_ver": "02.07",
                "prune_unlisted": 1,
                "layers": [{
                    "id": "layer_01_test",
                    "priority": 100,
                    "version": 1,
                    "enabled": 1,
                    "file": "layers/hd_layer_01_test.pak",
                }],
            }),
            encoding="utf-8",
        )
        mf = pm.build_manifest(cfg_path, repo)
        mf_path.write_text(json.dumps(mf, indent=2), encoding="utf-8")
        pm.verify_manifest(mf_path, repo)
        assert mf["layers"][0]["tex_count"] == 3
        assert mf["layers"][0]["sha256"] == parts[0]["sha256"]

    print("HMBTN_OTA_HD_Server tool tests PASSED!")


if __name__ == "__main__":
    run_tests()
