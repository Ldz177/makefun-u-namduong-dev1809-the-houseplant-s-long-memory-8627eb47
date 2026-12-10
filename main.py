#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun one-line entry.

Writes the plant's note to /output/entry.txt.
Stdlib only, no network.
"""

import os

LINE = "I don't mean to be dramatic, but my lowest leaf just gave up and fell off while you were scrolling your phone."
# 110 characters: well inside the 1-200 gate. Written with no trailing
# newline so the file holds exactly the line, nothing else.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
