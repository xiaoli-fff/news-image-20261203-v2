#!/usr/bin/env python3
# Entry point for the news-image-20261203 v2 front page.
#
# The page itself is drawn ahead of time by draw_frontpage.py and stored
# next to this file as entry.png. All this program does at run time is
# place that image where the grader looks for it and prove the placed
# copy is byte-identical to the stored one. It reads no clock, opens no
# network connection and uses no randomness, so two runs agree exactly.

import os
import shutil
import sys
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).parent
SOURCE = HERE / "entry.png"

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
SIZE_LIMIT = 1_048_576
BLOCK = 1 << 16


def hash_path(path):
    digest = sha256()
    with open(path, "rb") as stream:
        while True:
            block = stream.read(BLOCK)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def place_entry(destination_dir):
    destination_dir.mkdir(parents=True, exist_ok=True)
    target = destination_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    return target


def check_source():
    blob = SOURCE.read_bytes()
    if len(blob) > SIZE_LIMIT:
        print("entry.png is %d bytes, over the 1 MiB limit" % len(blob),
              file=sys.stderr)
        return False
    if blob[:8] != PNG_SIGNATURE:
        print("entry.png is not a PNG file", file=sys.stderr)
        return False
    return True


def run():
    if not check_source():
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    placed = place_entry(out_dir)
    source_hash = hash_path(SOURCE)
    placed_hash = hash_path(placed)
    if placed.stat().st_size != SOURCE.stat().st_size:
        print("copy size mismatch: %d != %d"
              % (placed.stat().st_size, SOURCE.stat().st_size),
              file=sys.stderr)
        return 1
    if source_hash != placed_hash:
        print("copy mismatch: %s != %s" % (source_hash, placed_hash),
              file=sys.stderr)
        return 1
    print("placed entry.png at %s (sha256 %s)" % (placed, placed_hash))
    return 0


if __name__ == "__main__":
    sys.exit(run())
