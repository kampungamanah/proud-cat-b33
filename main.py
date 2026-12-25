#!/usr/bin/env python3
"""Copy the wordless proud-cat artwork to /output and verify it.

Standard library only. The PNG signature and IHDR dimensions are checked
directly from the file bytes, so no image library is needed at run time.
"""

import shutil
import struct
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024


def png_dimensions(data: bytes) -> tuple[int, int]:
    assert data[:8] == PNG_SIGNATURE, "artwork.png is not a PNG file"
    # First chunk after the signature must be IHDR: length(4) + type(4),
    # then width and height as big-endian unsigned 32-bit integers.
    assert data[12:16] == b"IHDR", "first PNG chunk is not IHDR"
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> None:
    source = Path(__file__).resolve().parent / "artwork.png"
    data = source.read_bytes()
    width, height = png_dimensions(data)
    assert (width, height) == (EXPECTED_WIDTH, EXPECTED_HEIGHT), (
        f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}, got {width}x{height}"
    )
    assert len(data) <= MAX_BYTES, f"artwork.png is {len(data)} bytes, over 1 MiB"

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "artwork.png"
    shutil.copyfile(source, destination)

    copied = destination.read_bytes()
    assert copied == data, "copied artwork differs from source"
    print(f"artwork.png: {width}x{height}, {len(copied)} bytes -> {destination}")


if __name__ == "__main__":
    main()
