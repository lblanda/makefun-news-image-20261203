"""Copy entry.png to the output directory, checking it first.

The grader runs this program with `python3 -P -s`, which keeps the script
directory off sys.path, so the bootstrap below comes before any sibling
import. The program reads entry.png from its own directory, verifies it is
a PNG of at most 1 MiB, copies it to MAKEFUN_OUTPUT_DIR (default /output),
and verifies the copy is byte-identical to the source.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import hashlib

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as handle:
        data = handle.read()
    if data[:8] != PNG_MAGIC:
        raise SystemExit("entry.png is not a PNG file")
    if len(data) > MAX_BYTES:
        raise SystemExit("entry.png is larger than 1 MiB")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        raise SystemExit("entry.png is not 1024x1024")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as handle:
        handle.write(data)
    with open(dst, "rb") as handle:
        copied = handle.read()
    if copied != data:
        raise SystemExit("copied entry.png differs from the source")
    print(
        "wrote %s (%d bytes, sha256 %s)"
        % (dst, len(data), hashlib.sha256(data).hexdigest())
    )


if __name__ == "__main__":
    main()
