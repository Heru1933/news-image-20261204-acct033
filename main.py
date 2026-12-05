#!/usr/bin/env python3
"""Copy the finished front page into the grader's folder.

This account's submission is one picture: a 1024-by-1024 newspaper
front page for Friday 4 December 2026, stored next to this script as
entry.png. The grader runs this file and expects the picture to show
up in its output folder; that is all this script does. Before it
finishes it checks the copy byte-for-byte, by size and by sha256,
and fails loudly instead of handing the grader a damaged picture.

It uses nothing beyond the standard library, and it never touches
anything inside this repository. The output folder comes from the
MAKEFUN_OUTPUT_DIR environment variable, falling back to a fresh
directory under the system temporary directory.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "entry.png")
FALLBACK = os.path.join(os.environ.get("TMPDIR", "/tmp"),
                        "news-image-20261204-acct033-result")


def pick_folder():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return chosen if chosen else FALLBACK


def digest(path):
    """sha256 of a file, read in chunks."""
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def place_picture():
    if not os.path.isfile(PICTURE):
        print("entry.png is missing from the script folder", file=sys.stderr)
        return 1
    folder = pick_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.png")
    shutil.copyfile(PICTURE, target)
    got = os.path.getsize(target)
    want = os.path.getsize(PICTURE)
    if got != want:
        print("copy stopped short: %d of %d bytes" % (got, want),
              file=sys.stderr)
        return 1
    if digest(target) != digest(PICTURE):
        print("copy failed its checksum", file=sys.stderr)
        return 1
    print("entry.png (%d bytes) is now at %s" % (got, target))
    return 0


if __name__ == "__main__":
    sys.exit(place_picture())
