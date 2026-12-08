#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke (AI-themed) to /output/entry.txt.
Gate (program/v1): the file must be UTF-8 text of 1 to 280 characters,
a single line, and not only whitespace.

The joke: an AI that knows your schedule, your secrets and your 3 a.m.
search history is, technically, your most committed relationship —
and its terms are a privacy policy nobody has ever read.
"""

import os

JOKE = (
    "My AI knows my schedule, my secrets, and my 3 a.m. search history "
    "\u2014 so the most committed relationship I've ever been in is "
    "technically with a privacy policy I never read."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Enforce the competition gate on the entry text."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1 to 280 characters")
    text.encode("utf-8")  # must be UTF-8 encodable
    return text


def main():
    joke = validate(JOKE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(joke)
    print(f"wrote {len(joke)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
