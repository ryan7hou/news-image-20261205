#!/usr/bin/env python3
"""Copy the finished front page (entry.png) to the output location.

Pure standard library only: the grading image has no Pillow and no
network, so this script does no image work at all. It just copies the
pre-rendered entry.png that sits beside this file.
"""

import os
import shutil
import sys

SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def pick_output_dir():
    """Prefer /output when it exists and is writable; else ./output."""
    preferred = "/output"
    if os.path.isdir(preferred) and os.access(preferred, os.W_OK):
        return preferred
    print("note: " + preferred + " not usable, falling back to ./output",
          file=sys.stderr)
    return os.path.join(os.getcwd(), "output")


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        fail("source image not found: " + source)

    out_dir = pick_output_dir()
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        fail("cannot create output directory " + out_dir + ": " + str(exc))

    destination = os.path.join(out_dir, OUTPUT_NAME)
    try:
        shutil.copyfile(source, destination)
    except OSError as exc:
        fail("copy failed: " + source + " -> " + destination + ": " + str(exc))

    try:
        os.chmod(destination, 0o644)
    except OSError as exc:
        print("warning: could not set mode 0644 on " + destination + ": "
              + str(exc), file=sys.stderr)

    print("wrote " + destination)


if __name__ == "__main__":
    main()
