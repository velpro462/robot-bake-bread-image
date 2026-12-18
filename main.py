"""Entry for make.fun: One Image: A Friendly Robot Trying to Bake Bread.

Validates the bundled entry-image.png against the competition gate
(a whole PNG, exactly 1024x1024 pixels, at most 1 MiB) and copies it
to /output/entry.png.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry-image.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # 1 MiB gate cap
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def validate_png(path):
    """Assert the file is a PNG of exactly 1024x1024 and within the cap."""
    with open(path, "rb") as fh:
        data = fh.read()

    assert len(data) <= MAX_BYTES, (
        f"entry image is {len(data)} bytes, over the {MAX_BYTES}-byte gate cap"
    )
    assert data[:8] == PNG_SIGNATURE, "entry image is not a PNG (bad signature)"
    # IHDR is the first chunk: length (4) + type (4) + width (4) + height (4).
    assert data[12:16] == b"IHDR", "entry image has no IHDR chunk"
    # A whole PNG ends with the IEND chunk; reject a truncated file.
    assert data[-8:-4] == b"IEND", "entry image is truncated (no IEND chunk)"
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == (EXPECTED_WIDTH, EXPECTED_HEIGHT), (
        f"entry image is {width}x{height}, gate requires "
        f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
    )
    return len(data), width, height


def main():
    size, width, height = validate_png(SOURCE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"Wrote {OUTPUT}: {width}x{height} PNG, {size} bytes")


if __name__ == "__main__":
    main()
