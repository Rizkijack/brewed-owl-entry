#!/usr/bin/env python3
"""make.fun entry: "Brewed to Perfection: A Sleepy Owl Barista's First Latte Art".

The picture ships beside this file as entry.png (a hand-drawn SVG scene
rasterised to 1024x1024). This program publishes it where the grader
reads it: /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png).
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # read it back: the gate wants a whole PNG, so fail loudly on a bad copy
    with open(dst, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG: %r" % head, file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
