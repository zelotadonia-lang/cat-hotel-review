#!/usr/bin/env python3
"""Write the one-line cat hotel review to /output/entry.txt."""

import os

ENTRY = "The gift shop sold a toy mouse for nine dollars, so I caught a real one and left it at the front desk."
# Written exactly as-is: no trailing newline, 102 bytes, 102 characters. (rev2: blind-tournament winner #9)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
