#!/usr/bin/env python3
"""Drama Queen Houseplant — entry 1.

Writes the plant's one-line complaint to /output/entry.txt.
Python standard library only.
"""

import os

ENTRY = "You watered the succulent. The succulent. I am standing right here, dying in 4K."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify: one line, 1-140 chars, byte-exact.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 140, "entry must be 1-140 chars"
    print(f"entry.txt OK: {len(written)} chars, 1 line")


if __name__ == "__main__":
    main()
