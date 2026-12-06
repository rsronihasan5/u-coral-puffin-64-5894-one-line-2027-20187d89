#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes a single bold sentence predicting Bitcoin in 2027 to
/output/entry.txt. The line is a fixed, deterministic string: a
falsifiable call grounded in the verified December 2026 facts —
Bitcoin's October 2025 all-time high of $126,080, its December 5
flash-crash low of $41,541, and the ~65% drawdown between them.
Standard library only; no network, no input files.
"""

import os

ENTRY = (
    "Bitcoin closes 2027 above $200,000: the coin that fell 65% from "
    "its October high will rise fivefold from its December low of "
    "$41,541 before the year is out."
)


def main() -> None:
    # One sentence, at most 200 characters, no trailing newline:
    # the gate counts every character.
    if not (1 <= len(ENTRY) <= 200):
        raise SystemExit(f"entry is {len(ENTRY)} characters, must be 1-200")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry must not have leading/trailing whitespace")

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
