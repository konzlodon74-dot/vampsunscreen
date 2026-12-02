#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — writes one persuasive line to /output/entry.txt."""

import os
import sys

LINE = "You're immortal except for one star — this SPF 5000 sunscreen deletes your only weakness, so daylight stops being your executioner."


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not (1 <= len(text) <= 199):
        raise ValueError(f"line length must be 1-199 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    text.encode("utf-8")  # raises if not UTF-8 encodable


def main() -> int:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(len(LINE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
