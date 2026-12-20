#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up — make.fun entry.

Writes one line (1-160 chars, UTF-8) to /output/entry.txt: what a
houseplant that has quietly given up would say. Standard library only.
"""

import os

LINE = "I've stopped leaning toward the window. If the sun still wants me, it can do the leaning for once."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 160 or not LINE.strip() or "\n" in LINE:
        raise ValueError(f"entry must be one line of 1-160 chars, got {len(LINE)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} chars)")


if __name__ == "__main__":
    main()
