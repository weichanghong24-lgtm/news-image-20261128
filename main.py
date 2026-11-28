#!/usr/bin/env python3
"""The World in One Image — Saturday 28 November 2026.

Entry program for the make.fun bounty news-image-20261128.
The image itself is rendered by build_image.py (Python + Pillow) and
committed to this repository as entry.png. This program is the
entrypoint the grader runs: it only copies that image to
$MAKEFUN_OUTPUT_DIR/entry.png using the standard library alone, so
it runs in the grader's minimal Python image with no extra packages,
no network access and no fonts. Deterministic: the copy is
byte-identical on every run.
"""
import os
import shutil
import sys


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not outdir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        raise SystemExit(1)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("error: entry.png not found beside main.py", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)


if __name__ == "__main__":
    main()
