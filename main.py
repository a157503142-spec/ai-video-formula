#!/usr/bin/env python3
"""Print the 3-Lock Formula and write it to /output/entry.txt.

Reads FORMULA.md next to this file and writes it byte-for-byte to
stdout and to /output/entry.txt. No network, no randomness, no clock:
two runs produce identical bytes.
"""
import sys
from pathlib import Path


def main():
    text = Path(__file__).with_name("FORMULA.md").read_bytes()
    sys.stdout.buffer.write(text)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
