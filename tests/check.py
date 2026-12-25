"""Run the contest command twice and inspect the delivered files independently."""

import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]


def inspect_output(path: Path) -> bytes:
    data = path.read_bytes()
    if not 0 < len(data) < 1_000_000:
        raise AssertionError(f"Unexpected file size of {len(data)} bytes")
    if data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise AssertionError("Incomplete JPEG")
    frame = data.index(b"\xff\xc0")
    if frame >= data.index(b"\xff\xda"):
        raise AssertionError("Frame header must precede the scan")
    height = int.from_bytes(data[frame + 5:frame + 7], "big")
    width = int.from_bytes(data[frame + 7:frame + 9], "big")
    if (width, height) != (1024, 1024):
        raise AssertionError(f"Unexpected dimensions of {width} by {height}")
    print(f"{width} x {height}, {len(data)} bytes")
    return data


def run_once(directory: Path) -> bytes:
    directory.mkdir()
    subprocess.run(
        [sys.executable, "-P", "-s", str(ROOT / "main.py")],
        env={**os.environ, "MAKEFUN_OUTPUT_DIR": str(directory)},
        cwd=directory,
        check=True,
    )
    return inspect_output(directory / "entry.png")


def main() -> None:
    with TemporaryDirectory(dir=ROOT) as temporary:
        first = run_once(Path(temporary) / "first")
        second = run_once(Path(temporary) / "second")
    if first != second or first != (ROOT / "picture.jpg").read_bytes():
        raise AssertionError("Both runs must match the chosen picture byte for byte")
    print("Both runs reproduced picture.jpg exactly.")


if __name__ == "__main__":
    main()
