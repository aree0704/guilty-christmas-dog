"""Deliver the finished Christmas cartoon to the contest runner."""

import os
from hashlib import sha256
from pathlib import Path
from struct import unpack_from

PICTURE_SHA256 = "e0d0b40b64625675e1977facde1113334499cb2268bcacda91e7feb6ea60d309"


def dimensions(data: bytes) -> tuple[int, int]:
    """Read the frame size of our baseline JPEG, skipping its preceding tables."""
    offset = 2
    while offset + 4 <= len(data):
        marker, length = unpack_from(">HH", data, offset)
        end = offset + 2 + length
        if length < 2 or end > len(data):
            break
        if marker == 0xFFC0 and length >= 8:
            height, width = unpack_from(">HH", data, offset + 5)
            return width, height
        if marker != 0xFFDB:
            break
        offset = end
    raise ValueError("Missing or malformed JPEG frame header")


def validate(data: bytes) -> None:
    if not 0 < len(data) < 1_000_000:
        raise ValueError("Picture is empty or exceeds the size limit")
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise ValueError("Missing JPEG start or end marker")
    if dimensions(data) != (1024, 1024):
        raise ValueError("Expected a 1024 by 1024 picture")
    # A damaged scan can still have a valid frame header and end marker.
    if sha256(data).hexdigest() != PICTURE_SHA256:
        raise ValueError("Picture differs from the verified Christmas cartoon")


def main() -> None:
    picture = Path(__file__).resolve().with_name("picture.jpg")
    data = picture.read_bytes()
    validate(data)

    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
