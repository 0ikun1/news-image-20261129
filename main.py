"""News-image entry: copy the rendered front page to the output directory.

Standard library only, no network. The grader runs this twice and both
runs must write the same bytes; copying a fixed file is deterministic.
Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def check_png(path):
    """Report each gate limit the picture is past, else nothing.

    Reads the PNG magic and the IHDR size only; the gate checks the whole
    file besides, so passing here is no promise, just an early warning.
    """
    size = os.path.getsize(path)
    problems = []
    if size > MAX_BYTES:
        problems.append(f"picture cap: entry.png is {size} bytes (max {MAX_BYTES})")
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        problems.append("picture: entry.png is not a PNG")
        return problems
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        problems.append(
            f"picture cap: entry.png is {width}x{height} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
        )
    return problems


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    src = os.path.join(HERE, "entry.png")
    for problem in check_png(src):
        print(f"main.py: {problem}", file=sys.stderr)
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
