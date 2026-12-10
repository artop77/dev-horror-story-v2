#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes one single-sentence developer horror story (172 characters) to
/output/entry.txt. Stdlib only.
"""

import os

TEXT = (
    "The migration passed every test because the tests ran against an "
    "empty database, and by the time anyone noticed, the real data had "
    "already been reshaped beyond recognition."
)


def main():
    # Gate: 1-200 characters, exactly one sentence, not only whitespace.
    assert 1 <= len(TEXT) <= 200, f"entry length {len(TEXT)} outside 1-200"
    assert TEXT.strip(), "entry must not be only whitespace"
    assert TEXT.count(".") == 1 and TEXT.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
