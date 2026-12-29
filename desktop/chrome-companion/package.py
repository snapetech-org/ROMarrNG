#!/usr/bin/env python3
"""Build a deterministic Chrome Web Store ZIP for ROMarrNG Companion."""
from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIXED_DATE = (2026, 1, 1, 0, 0, 0)
RUNTIME_FILES = (
    "manifest.json",
    "scanner.js",
    "background.js",
    "app.html",
    "app.css",
    "app.js",
    "popup.html",
    "popup.css",
    "popup.js",
    "icons/icon-16.png",
    "icons/icon-32.png",
    "icons/icon-48.png",
    "icons/icon-128.png",
)


def package(output: Path) -> Path:
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for rel in sorted(RUNTIME_FILES):
            src = ROOT / rel
            info = zipfile.ZipInfo(rel, date_time=FIXED_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, src.read_bytes())
    return output


def default_output() -> Path:
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    version = manifest.get("version")
    if not isinstance(version, str) or not version:
        raise ValueError("Companion manifest has no version")
    return ROOT / f"romarrng-chrome-companion-{version}.zip"


def main(argv: list[str]) -> int:
    out = Path(argv[1]) if len(argv) > 1 else default_output()
    package(out)
    print(f"Packaged {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
