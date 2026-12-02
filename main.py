#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Alarm Clock's Funniest Excuse".

Writes one line -- the alarm clock's excuse for failing to wake its
owner -- to /output/entry.txt.

Deterministic: Python 3 stdlib only, no network, no clock, no randomness.
The output is byte-identical on every run.
"""

from pathlib import Path

ENTRY = "I rang. Your pillow filed a noise complaint, and I lost the appeal."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1 to 100 characters, a single
    # line, and not only white space.
    if not 1 <= len(ENTRY) <= 100:
        raise ValueError(f"entry must be 1-100 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be only white space")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
