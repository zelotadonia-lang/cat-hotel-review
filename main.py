#!/usr/bin/env python3
"""Cat hotel review writer: one line, no mercy, straight to /output/entry.txt."""

import os

# Where the review lands: directory and file name kept apart on purpose.
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, OUTPUT_NAME)

# The review itself: exactly one line, exactly as the tournament winner wrote it.
ENTRY = "The gift shop sold a toy mouse for nine dollars, so I caught a real one and left it at the front desk."
# No trailing newline: the file holds the line and nothing else.


def write_review(path, text):
    """Write the review text to path exactly as given, then hand the path back."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def main():
    written = write_review(OUTPUT_PATH, ENTRY)
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
