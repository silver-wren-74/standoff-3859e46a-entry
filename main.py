#!/usr/bin/env python3
"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock — entry program.

Writes the entry picture (standoff.png, stored beside this file) to
/output/entry.png, exactly as the grader expects: one wordless
1024x1024 image of a cowboy-hatted robot vacuum in a high-noon duel
with one defiant striped sock on a living-room rug.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "standoff.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")

MAX_BYTES = 1_048_576  # 1 MiB gate
MAX_DIM = 1024         # 1024 x 1024 gate
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_source(path: str) -> None:
    """Fail loudly rather than hand the gate a picture it would refuse."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"standoff.png is {size} bytes, over the 1 MiB gate")
    with open(path, "rb") as fh:
        header = fh.read(24)
    if header[:8] != PNG_SIGNATURE or header[12:16] != b"IHDR":
        raise SystemExit("standoff.png is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        raise SystemExit(f"standoff.png is {width}x{height}, over the gate")


def main() -> int:
    check_source(SOURCE)
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    return 0


if __name__ == "__main__":
    sys.exit(main())
