#!/usr/bin/env python3
"""
build.py — Package ClaudeUNO into a .oxt file.

Usage:
    python build.py

Output:
    dist/ClaudeUNO.oxt

A .oxt file is a ZIP archive with a specific internal layout understood by
LibreOffice's extension manager.
"""

import os
import sys
import zipfile
import shutil

_ROOT     = os.path.dirname(os.path.abspath(__file__))
_DIST_DIR = os.path.join(_ROOT, "dist")
_OXT_NAME = "ClaudeUNO.oxt"
_OXT_PATH = os.path.join(_DIST_DIR, _OXT_NAME)

# Files/directories to include in the .oxt (relative to _ROOT)
_INCLUDE = [
    "ClaudeUNO.py",
    "Addons.xcu",
    "description.xml",
    "description-en-US.txt",
    "META-INF/manifest.xml",
    "lib/__init__.py",
    "lib/claude_client.py",
    "lib/config_manager.py",
    "lib/context_detector.py",
    "lib/dialog_helper.py",
    "lib/handlers/__init__.py",
    "lib/handlers/writer_handler.py",
    "lib/handlers/calc_handler.py",
    "lib/handlers/impress_handler.py",
    "lib/handlers/draw_handler.py",
    "lib/handlers/math_handler.py",
    "lib/handlers/base_handler.py",
]


def build():
    os.makedirs(_DIST_DIR, exist_ok=True)

    if os.path.exists(_OXT_PATH):
        os.remove(_OXT_PATH)

    missing = [f for f in _INCLUDE if not os.path.isfile(os.path.join(_ROOT, f))]
    if missing:
        print("ERROR: Missing files:")
        for m in missing:
            print(f"  {m}")
        sys.exit(1)

    with zipfile.ZipFile(_OXT_PATH, "w", zipfile.ZIP_DEFLATED) as zf:
        for rel_path in _INCLUDE:
            abs_path = os.path.join(_ROOT, rel_path)
            # Use forward slashes inside the archive (required by OXT spec)
            arc_path = rel_path.replace(os.sep, "/")
            zf.write(abs_path, arc_path)
            print(f"  + {arc_path}")

    size_kb = os.path.getsize(_OXT_PATH) / 1024
    print(f"\nBuilt:  {_OXT_PATH}  ({size_kb:.1f} KB)")
    print("\nInstall with:")
    print("  LibreOffice: Tools > Extension Manager > Add...")
    print(f"  then select  {_OXT_PATH}")


if __name__ == "__main__":
    build()
