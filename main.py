#!/usr/bin/env python3
"""Entrypoint for the news-image-20261204 submission (account 33).

The submitted image is a pre-rendered 1024x1024 newspaper front page
for Friday 4 December 2026, shipped in this repository as ``entry.png``.
Running this file places an exact copy of that image in the output
folder the grader provides and then stops with exit code 0.

Only the Python standard library is used. Nothing is written back
into this repository: the copy lands in ``$MAKEFUN_OUTPUT_DIR`` when
that variable is set, and in a throwaway directory under the system
temporary directory otherwise.
"""

import os
import shutil
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"
SOURCE = Path(__file__).resolve().parent / IMAGE_NAME


def destination_folder() -> Path:
    """Where the grader wants the finished image."""
    provided = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if provided:
        return Path(provided)
    return Path(os.environ.get("TMPDIR", "/tmp")) / "news-image-20261204-acct033"


def run() -> int:
    if not SOURCE.is_file():
        print("error: %s not found beside main.py" % IMAGE_NAME,
              file=sys.stderr)
        return 1
    folder = destination_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / IMAGE_NAME
    shutil.copyfile(SOURCE, target)
    written = target.stat().st_size
    expected = SOURCE.stat().st_size
    if written != expected:
        print("error: wrote %d bytes, expected %d" % (written, expected),
              file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (target, written))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
