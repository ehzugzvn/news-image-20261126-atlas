#!/usr/bin/env python3
"""news-image-20261126 ATLAS entry point (stdlib only).

The entry image is pre-rendered in this repo as entry.png (see render.py).
This program does one thing: copy entry.png to $MAKEFUN_OUTPUT_DIR/entry.png.
"""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing from repo", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Sanity: the output must be the exact bytes we shipped.
    if os.path.getsize(dst) != os.path.getsize(src):
        print("size mismatch after copy", file=sys.stderr)
        return 1
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
