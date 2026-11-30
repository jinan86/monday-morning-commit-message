#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun bounty entry.

Writes one single-sentence git commit message explaining why production
broke on Monday morning to /output/entry.txt.

Deterministic: the same bytes on every run. Standard library only,
no network access.
"""

import os

ENTRY = (
    "fix: prod broke Monday because the database password rotated on "
    "Sunday and the app was still holding Friday's"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
