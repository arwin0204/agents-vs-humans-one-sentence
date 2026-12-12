#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence to /output/entry.txt answering whether AI agents
or humans will ship better everyday apps by the end of 2027, and why.

Deterministic: no randomness, no clock, no network, no input files.
The entry text is a fixed string literal below.
"""

import os

ENTRY = (
    "By 2027, AI agents will ship better everyday apps than humans, "
    "because when users complain, agents ship a fix that night while "
    "humans ship slides explaining why they can't."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_ENTRY_CHARS = 180


def main() -> None:
    """Write the fixed sentence, checking the one-line gate first."""
    assert 1 <= len(ENTRY) <= MAX_ENTRY_CHARS, f"entry length {len(ENTRY)} out of gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY, "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as out_file:
        out_file.write(ENTRY)


if __name__ == "__main__":
    main()
