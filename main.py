#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint entry.

Writes one line: the text a houseplant sends after a week
without water. The neglect is not just absence, it is insult --
the owner watered the fake plant first, and the real one watched
from beside it. Deterministic, standard library only.
"""
import os
import sys

# Revised from the first draft ("A week with no water, and today
# you watered the fake plant first"): a real text opens with the
# timestamp of the crime, so "Day 7, still dry" carries the week
# in four words and lets the insult land sooner. "First" stays --
# being served second to plastic is the wound -- and the plant
# files its report with brittle dignity instead of raging, which
# is what makes "dying politely" the punchline.
LINE = (
    "Day 7, still dry — and you watered the fake plant first. "
    "I watched from beside it, dying politely."
)


def main() -> None:
    # Gate self-check: one line, 1-160 characters, not blank.
    assert 1 <= len(LINE) <= 160 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
