#!/usr/bin/env python3
"""Houseplant's One-Line Complaint -- make.fun bounty entry.

Writes the one-line text message a houseplant sends its owner after
a week without water to /output/entry.txt (1-160 characters).
"""

import os

LINE = "Day seven, no water. I watched you pour water into the coffee machine this morning while I turned into a raisin."

# Gate: entry must be 1-160 characters, not only whitespace.
assert 1 <= len(LINE.strip()) <= 160, f"line is {len(LINE)} characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
