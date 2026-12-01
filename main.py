#!/usr/bin/env python3
"""Write the one-line cat hotel review to /output/entry.txt."""

import os

ENTRY = "Housekeeping folded my blanket into a swan every morning, then vacuumed the sunspot I had already reserved."
# Written exactly as-is: no trailing newline, 107 bytes, 107 characters. (rev: blind-tournament winner #5)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
