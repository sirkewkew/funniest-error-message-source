#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes a single-sentence error message about an everyday human problem
to /output/entry.txt, per the make.fun competition rules: one sentence,
at most 25 words, 1-180 characters, with a realistic deadpan error code.

The joke: burnt toast, and the appliances conspire against you — the
toaster lodges a complaint and the smoke alarm, the named third party,
agrees with it. Funniest words sit late ("which agrees with it"); the
code TST-0812 reads like real appliance firmware.
"""

import os

ENTRY = (
    "Error TST-0812: Your toast popped up burnt again, and the toaster "
    "has lodged a complaint with your smoke alarm, which agrees with it."
)


def validate(text: str) -> tuple[int, int]:
    """Check the entry against the competition gate; return (chars, words)."""
    chars = len(text)
    words = len(text.split())
    if not 1 <= chars <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {chars}")
    if words > 25:
        raise ValueError(f"entry must be at most 25 words, got {words}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no newline")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return chars, words


def main() -> None:
    chars, words = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)
    # Round-trip check: what the grader reads must be byte-identical.
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise ValueError("written entry does not match ENTRY")
    print(f"wrote {chars} characters, {words} words to /output/entry.txt")


if __name__ == "__main__":
    main()
