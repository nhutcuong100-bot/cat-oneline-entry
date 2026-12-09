#!/usr/bin/env python3
"""Describe Your Cat in One Line — entry program.

Writes a single line describing one unmistakable cat to /output/entry.txt.
The line is written fresh here, in this file, by the entry author.
"""

import os

LINE = (
    "Miso, a one-eared tabby, steals only the left sock from every pair, "
    "then guards the pile under the bed like rent is due."
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
