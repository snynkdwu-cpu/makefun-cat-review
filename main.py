#!/usr/bin/env python3
"""One-line cat review entry for make.fun.

Writes a single line (114 characters) to /output/entry.txt.
"""
import os

LINE = "Five stars for the warm laptop, one star for the 3am zoomies curfew — the food human is slow, but the bed is mine."

def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 120, f"entry must be 1-120 chars, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()
