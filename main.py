#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

A worn-out wallet leaves a one-star Yelp-style review of the person who
keeps emptying it: one concrete impulse buy (a $47 candle at 2 a.m.),
one forgotten subscription ($14.99/month meditation app untouched since
March), and the wallet's own tired, fond first-person voice.

Writes exactly one line of at most 199 characters to /output/entry.txt.
Only the Python standard library is used; the program is deterministic
and takes no input.
"""

import os

REVIEW = (
    "★☆☆☆☆ One star. He bought a $47 candle at 2 a.m., forgot the "
    "$14.99 meditation app he hasn't opened since March, and still asks "
    "why I'm empty. I was full once. I remember it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} characters"
    # Keep the line safely inside the byte budget too.
    assert len(text.encode("utf-8")) <= 250, "entry exceeds 250 UTF-8 bytes"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
