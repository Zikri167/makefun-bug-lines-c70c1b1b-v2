#!/usr/bin/env python3
"""Write one fixed bug-report subject line to the entry file.

The program is fully offline and deterministic: it checks the line
against the entry rules, then writes it exactly as-is, with no
trailing newline.
"""

import os
import sys

LINE = (
    "BUG: My calendar leaked my surprise party "
    "-- I scheduled it and invited myself."
)


def check(line):
    """Raise ValueError unless the line satisfies every entry rule."""
    if not 1 <= len(line) <= 200:
        raise ValueError("line length must be between 1 and 200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing padding")
    for char in line:
        if not 32 <= ord(char) <= 126:
            raise ValueError("line must contain printable ASCII only")


def main():
    check(LINE)
    if os.path.isdir("/output"):
        destination = os.path.join("/output", "entry.txt")
    else:
        destination = os.path.join(".", "entry.txt")
    with open(destination, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
