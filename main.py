#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes a single-sentence error message about an everyday human problem
(burnt toast, with the appliances conspiring against you) to
/output/entry.txt, per the make.fun competition rules:
one sentence, at most 25 words, 1-180 characters, realistic deadpan
error code included.
"""

import os

# The entry: one scene, one twist. The toaster lodges a complaint and the
# smoke alarm — the named third party — agrees with it. Funniest words
# sit late ("which agrees with it"); the code TST-0812 is the kind of
# string a real appliance firmware would print.
ENTRY = (
    "Error TST-0812: Your toast popped up burnt again, and the toaster "
    "has lodged a complaint with your smoke alarm, which agrees with it."
)


def main() -> None:
    chars = len(ENTRY)
    words = len(ENTRY.split())
    if not 1 <= chars <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {chars}")
    if words > 25:
        raise ValueError(f"entry must be at most 25 words, got {words}")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line with no newline")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote {chars} characters, {words} words to /output/entry.txt")


if __name__ == "__main__":
    main()
