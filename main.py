#!/usr/bin/env python3
"""Print the 3-Lock Formula for AI Animation Video.

Reads FORMULA.md from this repository and writes it to stdout, byte for
byte. No network, no randomness, no clock: two runs print the same bytes.
"""

import sys
from pathlib import Path


def main() -> int:
    formula = Path(__file__).resolve().parent / "FORMULA.md"
    sys.stdout.write(formula.read_text(encoding="utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
