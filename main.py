#!/usr/bin/env python3
"""BTC Tomorrow: one exact BTC/USD close call for Friday 11 December 2026."""

import os

ENTRY = "Bitcoin closes Friday at $51,250 as Thursday's soft November CPI print revives rate-cut bets and buyers defend the reclaimed $50,000 level."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
