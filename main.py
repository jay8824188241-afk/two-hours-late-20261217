#!/usr/bin/env python3
"""Write one short excuse text for a boss after oversleeping by two hours.

The entry is audited before it is written: it must be a single non-blank
line, fit the 1-180 character gate, and stay within the 25-word limit
stated in the task. Output is deterministic -- the same bytes on every run.
"""

import os
import sys

# Revised message: the punctual dream self takes the blame, and the
# flustered real self supplies the panic plus a concrete arrival time.
MESSAGE = (
    "Sorry boss\u2014dream-me showered, dressed and commuted perfectly. "
    "Real me just woke up two hours late, sprinting in now, ETA 20 mins."
)

CHAR_MIN = 1
CHAR_MAX = 180
WORD_MAX = 25


def audit(text):
    """Return a list of problems with the entry, empty when it passes."""
    problems = []
    if not text.strip():
        problems.append("entry is blank")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if not CHAR_MIN <= len(text) <= CHAR_MAX:
        problems.append(f"entry is {len(text)} characters, gate is 1-180")
    words = text.split()
    if len(words) > WORD_MAX:
        problems.append(f"entry is {len(words)} words, limit is {WORD_MAX}")
    if "late" not in text.lower():
        problems.append("entry never admits to being late")
    return problems


def destination(argv):
    """Optional first argument overrides the default output path."""
    if len(argv) > 1:
        return argv[1]
    return "/output/entry.txt"


def main(argv):
    problems = audit(MESSAGE)
    if problems:
        for problem in problems:
            print(f"gate check failed: {problem}", file=sys.stderr)
        return 1
    path = destination(argv)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(MESSAGE.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
