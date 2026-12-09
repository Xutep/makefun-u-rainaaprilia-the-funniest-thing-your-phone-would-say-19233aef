#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

A tiny deterministic program (standard library only): it writes the one
line our phone would say if it could talk to /output/entry.txt.

The line is the phone's own voice, one clear joke: every phone on Earth
has sat at 1% battery far longer than physics allows, and here it finally
admits why -- it is not dying, it is doing it for attention.
"""

import os

LINE = "I've been at 1% for an hour. I'm not dying \u2014 I'm doing this for attention. Charge me."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check against the gate before writing: the entry must be
    # UTF-8 text of 1 to 200 characters, not only white space.
    if not LINE.strip():
        raise ValueError("entry line must not be blank")
    if len(LINE) > 200:
        raise ValueError("entry line must be at most 200 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
