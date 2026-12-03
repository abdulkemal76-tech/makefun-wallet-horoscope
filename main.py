#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes a single line (at most 20 words, 1-140 characters) forecasting
next week's horoscope for a crypto wallet to /output/entry.txt.
"""

import os

ENTRY = "Mercury retrogrades: your wallet finds $12 in a forgotten coin, pays $14 gas to move it, calls it a win."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
