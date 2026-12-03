"""Doomsday prediction entry for make.fun.

Writes a single-line prediction to /output/entry.txt.
Standard library only, no network, fully deterministic.
"""

import os

ENTRY = "February 29, 2028: the leap day files for overtime, and the calendar pays it with the other 365 days."


def main():
    line = ENTRY.strip()
    if not 1 <= len(line) <= 200 or "\n" in line:
        raise SystemExit("entry fails gate: must be one line of 1-200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
