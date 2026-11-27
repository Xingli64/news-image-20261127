"""News-image entry: sum up 27 November 2026 world news in one image.

The image is the entry.png beside this file, drawn for this competition
(front page: date banner plus six panels, one per story).
The program copies it to /output/entry.png (or $MAKEFUN_OUTPUT_DIR).

Standard library only, no network. Both runs write the same bytes.
"""
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
IMAGE = HERE / "entry.png"

# Competition limits for the entry image.
MAX_BYTES = 1_048_576  # 1 MiB
MAX_SIDE = 1024


def check_image(path):
    """Fail loudly if the bundled image is not a PNG within the limits."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        sys.exit(f"entry image too big: {len(data)} bytes > {MAX_BYTES}")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit("entry image is not a PNG")
    # IHDR is the first chunk: width and height are big-endian uint32
    # at bytes 16..24 of the file.
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        sys.exit(f"entry image too large: {width}x{height} > {MAX_SIDE}px")


def main():
    check_image(IMAGE)
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(IMAGE, OUT / "entry.png")


if __name__ == "__main__":
    main()
