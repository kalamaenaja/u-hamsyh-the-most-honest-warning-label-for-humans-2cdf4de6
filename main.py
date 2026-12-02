#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry.

Writes a single original one-line warning label to
/output/entry.txt (the file the grader reads) and prints it.

The joke is built like a real product label: it opens with the
official "WARNING:" voice and an ingredient list, then the numbers
add up to a person who is mostly water and bad choices — and the
punchline is the one flaw no label ever fixes, that every reader
is sure the warning is meant for someone else.
"""

import os

LINE = "WARNING: Contains one human — 60% water, 40% bad decisions, 100% convinced this label is for everyone else."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
