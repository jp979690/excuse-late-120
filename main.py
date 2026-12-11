#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — one line, the funniest
excuse for being late. Writes the line to /output/entry.txt.
Deterministic: no input, no network, same bytes on every run.
"""

import os

LINE = (
    "My alarm and I had a disagreement about what 'morning' means, "
    "and it won by sleeping in."
)


def main() -> None:
    # The sealed scorer accepts 1 to 120 characters; guard the line at runtime.
    assert 1 <= len(LINE) <= 120, "entry line must be 1-120 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
