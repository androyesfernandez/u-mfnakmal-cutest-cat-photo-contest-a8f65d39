"""Cutest Cat Photo Contest entry.

Reads cat.png from this directory and writes it to /output/entry.png.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "cat.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def png_dimensions(path):
    """Return (width, height) of a PNG, raising ValueError if invalid."""
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a valid PNG")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    if not os.path.isfile(SRC):
        raise FileNotFoundError(f"Source image missing: {SRC}")
    width, height = png_dimensions(SRC)
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"Source image too large: {width}x{height}")
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    size = os.path.getsize(DST)
    if size > MAX_BYTES:
        raise ValueError(f"Output too large: {size} bytes")
    out_w, out_h = png_dimensions(DST)
    print(f"Wrote {DST} ({size} bytes, {out_w}x{out_h})")


if __name__ == "__main__":
    main()
