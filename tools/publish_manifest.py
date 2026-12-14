#!/usr/bin/env python3
"""Publish and verify `hd_manifest.json` for HMBTN_OTA_HD_Server.

Usage:
  python tools/publish_manifest.py                # Recompute sizes/SHA-256/tex_count -> write hd_manifest.json
  python tools/publish_manifest.py --verify-only  # CI mode: assert hd_manifest.json matches disk & constraints
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "layers_config.json"
MANIFEST_PATH = ROOT / "hd_manifest.json"

MAGIC_HDPK = 0x4B504448
HDPK_VERSION = 1
MAX_LAYER_BYTES = 25 * 1024 * 1024
LAYER_ID_RE = re.compile(r"^[a-z0-9_]{1,48}$")


def inspect_hdpk(pak_path: Path) -> tuple[int, int, str]:
    if not pak_path.is_file():
        raise FileNotFoundError(f"Missing layer .pak: {pak_path}")
    size = pak_path.stat().st_size
    if size < 32 or size > MAX_LAYER_BYTES:
        raise ValueError(f"{pak_path.name}: size {size} B outside [32 .. {MAX_LAYER_BYTES}]")
    with pak_path.open("rb") as f:
        hdr = f.read(32)
        magic, ver, tex_count, _pc, _rc, _ec, _qsz = struct.unpack("<IIIIIIQ", hdr)
        if magic != MAGIC_HDPK or ver != HDPK_VERSION:
            raise ValueError(f"{pak_path.name}: invalid HDPK magic=0x{magic:08x} ver={ver}")
        f.seek(0)
        sha256 = hashlib.file_digest(f, "sha256").hexdigest()
    return size, tex_count, sha256


def build_manifest(config_path: Path, repo_root: Path) -> dict:
    cfg = json.loads(config_path.read_text(encoding="utf-8"))
    if cfg.get("schema") != 1:
        raise ValueError(f"Unsupported schema: {cfg.get('schema')}")

    seen_ids: set[str] = set()
    out_layers: list[dict] = []
    for entry in cfg.get("layers", []):
        lid = entry["id"]
        if not LAYER_ID_RE.match(lid):
            raise ValueError(f"Invalid layer id: '{lid}'")
        if lid in seen_ids:
            raise ValueError(f"Duplicate layer id: '{lid}'")
        seen_ids.add(lid)

        prio = int(entry["priority"])
        if prio < 1 or prio > 999:
            raise ValueError(f"{lid}: invalid priority {prio}")
        ver = int(entry["version"])
        if ver < 1:
            raise ValueError(f"{lid}: invalid version {ver}")
        enabled = 1 if int(entry.get("enabled", 1)) != 0 else 0
        rel_file = str(entry["file"]).replace("\\", "/")
        if not rel_file.startswith("layers/") or not rel_file.endswith(".pak") or ".." in rel_file:
            raise ValueError(f"{lid}: unsafe file path '{rel_file}'")

        pak_path = repo_root / rel_file
        if enabled:
            size, tex_count, sha256 = inspect_hdpk(pak_path)
        else:
            size = int(entry.get("size", 1))
            tex_count = int(entry.get("tex_count", 0))
            sha256 = str(entry.get("sha256", "0" * 64))

        out_layers.append({
            "id": lid,
            "priority": prio,
            "version": ver,
            "enabled": enabled,
            "file": rel_file,
            "size": size,
            "tex_count": tex_count,
            "sha256": sha256,
        })

    out_layers.sort(key=lambda x: (-x["priority"], x["id"]))
    return {
        "schema": 1,
        "pack_revision": int(cfg.get("pack_revision", 1)),
        "min_launcher_ver": str(cfg.get("min_launcher_ver", "02.07")),
        "latest_launcher_ver": str(cfg.get("latest_launcher_ver", "02.07")),
        "launcher_note": str(cfg.get("launcher_note", "")),
        "prune_unlisted": 1 if int(cfg.get("prune_unlisted", 1)) != 0 else 0,
        "layers": out_layers,
    }


def verify_manifest(manifest_path: Path, repo_root: Path) -> None:
    mf = json.loads(manifest_path.read_text(encoding="utf-8"))
    if mf.get("schema") != 1:
        raise ValueError(f"Unsupported manifest schema: {mf.get('schema')}")
    seen_ids: set[str] = set()
    for entry in mf.get("layers", []):
        lid = entry["id"]
        if not LAYER_ID_RE.match(lid) or lid in seen_ids:
            raise ValueError(f"Invalid or duplicate id: '{lid}'")
        seen_ids.add(lid)
        rel_file = entry["file"]
        if not rel_file.startswith("layers/") or not rel_file.endswith(".pak") or ".." in rel_file:
            raise ValueError(f"Unsafe path in manifest: '{rel_file}'")
        if int(entry.get("enabled", 1)) != 0:
            size, tex_count, sha256 = inspect_hdpk(repo_root / rel_file)
            if int(entry["size"]) != size:
                raise ValueError(f"{lid}: size mismatch (manifest={entry['size']} disk={size})")
            if int(entry["tex_count"]) != tex_count:
                raise ValueError(f"{lid}: tex_count mismatch (manifest={entry['tex_count']} disk={tex_count})")
            if str(entry["sha256"]).lower() != sha256.lower():
                raise ValueError(f"{lid}: sha256 mismatch")


def main() -> None:
    ap = argparse.ArgumentParser(description="Publish or verify hd_manifest.json for HMBTN_OTA_HD_Server.")
    ap.add_argument("--config", type=Path, default=CONFIG_PATH)
    ap.add_argument("--manifest", type=Path, default=MANIFEST_PATH)
    ap.add_argument("--repo-root", type=Path, default=ROOT)
    ap.add_argument("--verify-only", action="store_true")
    args = ap.parse_args()

    if args.verify_only:
        verify_manifest(args.manifest, args.repo_root)
        print(f"VERIFIED OK: {args.manifest}")
        return

    mf = build_manifest(args.config, args.repo_root)
    args.manifest.write_text(json.dumps(mf, indent=2) + "\n", encoding="utf-8")
    verify_manifest(args.manifest, args.repo_root)
    print(f"PUBLISHED & VERIFIED: {args.manifest} (rev={mf['pack_revision']}, layers={len(mf['layers'])})")


if __name__ == "__main__":
    main()
