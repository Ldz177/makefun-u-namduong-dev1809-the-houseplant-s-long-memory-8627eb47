#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun one-line entry.

Writes the plant's note to /output/entry.txt.
Stdlib only, no network.
"""

import os

LINE = "I don't mean to be dramatic, but my lowest leaf just gave up and fell off while you were scrolling your phone."
# 110 characters: well inside the 1-200 gate. Written with no trailing
# newline so the file holds exactly the line, nothing else.


def check_line(line):
    """Gate self-check: mirror the sealed scorer's rules before writing.

    The entry must be 1-200 characters, a single line, and not
    whitespace-only. Fails loudly (non-zero exit, clear message) so a
    bad line can never be silently submitted as a valid-looking file.
    """
    if not line.strip():
        raise SystemExit("ERROR: entry line is blank or whitespace-only")
    if "\n" in line or "\r" in line:
        raise SystemExit("ERROR: entry must be a single line (no newline)")
    if not 1 <= len(line) <= 200:
        raise SystemExit(
            "ERROR: entry is %d characters; gate requires 1-200" % len(line)
        )


def main():
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
