#!/usr/bin/env python3
"""Write the one-line cat hotel review to /output/entry.txt."""

import os

ENTRY = "The kitchen sent dinner at six sharp, then the chef hovered for praise, so I ate half and left the rest as my review."
# Written exactly as-is: no trailing newline, 117 bytes, 117 characters.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
