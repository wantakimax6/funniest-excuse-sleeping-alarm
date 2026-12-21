"""Funniest Excuse for Sleeping Through Your Alarm.

Writes exactly one short line to the entry output file: an excuse a
half-asleep person could actually mutter, with a believable detail
(the 6 a.m. alarm set the night before) and a fast payoff (the person
who set it is treated as a stranger whose orders do not count).
"""

import os
import sys

# The line. Setup: the alarm was heard, so this is not a dead-phone or
# broken-alarm stock excuse. Payoff: past-me who set it gets disowned
# as a stranger, and strangers do not get to give orders.
EXCUSE = (
    "I heard my 6 a.m. alarm \u2014 I just decided whoever set it "
    "was a stranger, and I don't take orders from strangers."
)


def validate(line: str) -> str:
    """Check the line against the gate before anything is written."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def output_path() -> str:
    """Resolve where the grader expects the entry text."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = validate(EXCUSE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
