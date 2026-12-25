#!/usr/bin/env python3
"""Copy the wordless proud-cat artwork to /output and verify it.

Standard library only. The PNG signature and IHDR dimensions are checked
directly from the file bytes, so no image library is needed at run time.
"""

import hashlib
import shutil
import struct
import zlib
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


def verify_chunks(data: bytes) -> list[str]:
    """Check every chunk CRC; a half-written PNG must not pass."""
    cursor, seen = 8, []
    while cursor < len(data):
        (size,) = struct.unpack(">I", data[cursor:cursor + 4])
        tag = data[cursor + 4:cursor + 8]
        payload = data[cursor + 8:cursor + 8 + size]
        (crc,) = struct.unpack(">I", data[cursor + 8 + size:cursor + 12 + size])
        assert zlib.crc32(tag + payload) & 0xFFFFFFFF == crc, f"bad {tag!r} CRC"
        seen.append(tag.decode("ascii"))
        cursor += 12 + size
        if tag == b"IEND":
            break
    assert cursor == len(data), "trailing bytes after IEND"
    assert seen[0] == "IHDR" and "IDAT" in seen, f"unexpected chunks {seen}"
    return seen


def main() -> None:
    source = Path(__file__).resolve().parent / "artwork.png"
    assert source.exists(), f"missing artwork beside main.py: {source}"
    data = source.read_bytes()
    width, height = png_dimensions(data)
    assert (width, height) == (EXPECTED_WIDTH, EXPECTED_HEIGHT), (
        f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}, got {width}x{height}"
    )
    assert len(data) <= MAX_BYTES, f"artwork.png is {len(data)} bytes, over 1 MiB"
    kinds = verify_chunks(data)
    digest = hashlib.sha256(data).hexdigest()

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    for name in ("artwork.png", "entry.png"):
        destination = output_dir / name
        shutil.copyfile(source, destination)
        assert hashlib.sha256(destination.read_bytes()).hexdigest() == digest, (
            f"{name} copy differs from source")
    print(f"artwork.png: {width}x{height}, {len(data)} bytes, "
          f"sha256={digest[:16]}, chunks={','.join(kinds)} -> {output_dir}")


if __name__ == "__main__":
    main()
