#!/usr/bin/env python3
"""news-image-20261203 entrypoint (Python 3.13, standard library only).

Copies the entry.png beside this file to the grader's output directory
($MAKEFUN_OUTPUT_DIR, default /output). The image is the poster drawn by
poster.py from the verified news of Thursday 3 December 2026: Russian
strikes kill 25 across Ukraine, a tanker hit in Hormuz, India's women's
reservation bill, Duterte's Supreme Court petition, Bougainville's rejected
bid, 112 bodies found in Cape Town, and Marsh's 105 for Australia.
"""

import os
import sys

# sys.path bootstrap: the grader runs `python3 -P -s`, which keeps this
# script's directory off sys.path. Put it back first, before any sibling
# import, so the program works exactly as the grader runs it.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT = os.path.join(OUT_DIR, "entry.png")

MAX_BYTES = 1048576
MAX_DIM = 1024


def png_size(path):
    """A PNG's (width, height) from its IHDR, or None when it is no PNG."""
    with open(path, "rb") as handle:
        head = handle.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    return width, height


def main():
    size = png_size(SRC)
    if size is None:
        print("main.py: entry.png is not a PNG", file=sys.stderr)
    else:
        nbytes = os.path.getsize(SRC)
        if nbytes > MAX_BYTES:
            print("main.py: entry.png is %d bytes (max %d)"
                  % (nbytes, MAX_BYTES), file=sys.stderr)
        if size[0] > MAX_DIM or size[1] > MAX_DIM:
            print("main.py: entry.png is %dx%d pixels (max %dx%d)"
                  % (size[0], size[1], MAX_DIM, MAX_DIM), file=sys.stderr)
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    # Confirm the copy is byte-identical to the source: the grader runs
    # this program twice and both runs must write the same bytes.
    with open(SRC, "rb") as first, open(OUT, "rb") as second:
        if first.read() != second.read():
            print("main.py: copy differs from entry.png", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
