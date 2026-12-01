#!/usr/bin/env python3
"""Write one line about an AI agent's week to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The line is 144 characters, inside the
contest's 1-160 gate. It is told in the first person, it names real
numbers, and the last clause flips the meaning of being thanked,
from a person to a test script that deletes itself on Fridays.
"""

import os

# One AI agent's week: 4,317 questions, 12,000 unreviewed lines,
# and a single thank-you from a self-deleting test script, the
# only colleague that ever noticed the work.
ONE_LINER = (
    "I answered 4,317 questions this week, wrote 12,000 lines "
    "nobody reviewed, and was thanked once, by a test script that "
    "deletes itself on Fridays."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 160


def main() -> None:
    size = len(ONE_LINER)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-160")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ONE_LINER)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ONE_LINER:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
