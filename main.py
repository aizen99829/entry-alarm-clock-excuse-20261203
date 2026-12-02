"""Alarm clock excuse entry.

A tiny program that prints one deadpan excuse, in the alarm
clock's own voice, for why it failed to wake its owner.
"""

import os

# The excuse is a fixed string: no randomness, no system clock,
# no outside input, so every run prints exactly the same line.
# It is one sentence, one line, with no trailing whitespace.
MAX_LENGTH = 100

LINE = "I rang at seven sharp, but you slapped snooze in your sleep, so I took the hint and stopped."


def _save_copy():
    """Best-effort copy of the line to the output file, if possible.

    Uses MAKEFUN_OUTPUT_DIR when set, otherwise /output/entry.txt.
    Any failure here must never stop the program: the printed line
    above is the real output, this file is only a convenience.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if directory:
        path = os.path.join(directory, "entry.txt")
    else:
        path = "/output/entry.txt"
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


def main():
    """Print the excuse first, then save a best-effort copy."""
    print(LINE)
    _save_copy()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
