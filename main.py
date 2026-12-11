#!/usr/bin/env python3
"""An alarm clock and its owner disagree about what counts as morning,
and the alarm wins by sleeping in. This program writes that one excuse
to /output/entry.txt. It reads no input, calls no network, and always
writes exactly the same line.
"""

import os

FIRST = "My alarm and I had a disagreement about what 'morning' means, "
SECOND = "and it won by sleeping in."
EXCUSE = FIRST + SECOND
CAP = 120

DIR = "/output"
FILENAME = "entry.txt"


def hand_in():
    # The scorer only accepts an excuse of 1 to 120 characters.
    assert 1 <= len(EXCUSE) <= CAP, "excuse must stay within 1-120 characters"
    os.makedirs(DIR, exist_ok=True)
    with open(DIR + "/" + FILENAME, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    hand_in()
