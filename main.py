#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M.

Writes ONE image to /output/entry.png: two leftover halves (avocado and
lemon) on a candlelit spaghetti date inside the fridge, served ketchup
like wine by a deadpan pickle waiter.

The artwork was rendered at build time by render_art.py (kept in this
repo) into fridge.png. This entrypoint is standard-library only -- the
grading sandbox installs nothing -- so it simply copies the shipped PNG.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "fridge.png")
OUTPUT = "/output/entry.png"


def check_png(path):
    """Stdlib-only sanity check: PNG signature + IHDR dimensions within caps."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        sys.exit("artwork is not a PNG")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if width > 1024 or height > 1024:
        sys.exit(f"artwork too large: {width}x{height}")
    if os.path.getsize(path) > 1_048_576:
        sys.exit("artwork over the 1 MiB cap")
    return width, height


def main():
    if not os.path.isfile(SOURCE):
        sys.exit(f"missing artwork: {SOURCE}")
    width, height = check_png(SOURCE)
    print(f"artwork {width}x{height}, {os.path.getsize(SOURCE)} bytes")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"wrote {OUTPUT} ({os.path.getsize(OUTPUT)} bytes)")


if __name__ == "__main__":
    main()
