#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun bounty entry.

Writes one brutally honest changelog line (at most 160 characters) for
an everyday habit to /output/entry.txt. Deterministic: no network, no
clock, no randomness — every run writes the same bytes.
"""

import os

ENTRY = "v0.9.8 — Diet postponed to Monday for the 37th consecutive week; Monday has asked not to be contacted again."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert text.strip(), "entry must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the entry text.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
