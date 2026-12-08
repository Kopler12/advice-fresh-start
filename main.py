#!/usr/bin/env python3
"""Advice for a Fresh Start — make.fun entry.

Writes one line of advice for someone starting over to /output/entry.txt.
Deterministic, no network, no outside reads.
"""

import os

# Starting over feels impossible until you shrink it to one step small enough to take today.
LINE = "A fresh start isn't a new life; it's one small honest step, taken today and repeated tomorrow."


def main():
    text = LINE.strip()
    assert text, "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 120, "entry must be 1-120 chars, got %d" % len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
