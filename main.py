#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

The joke: the phone has survived drops, a toilet dunk, and the owner's
3 a.m. doomscrolling, yet the owner still won't spend a cent on a case.
The punchline lands on the owner's cheapness, not the phone's suffering —
the phone did all the surviving, the owner did none of the protecting.
"""

import os

LINE = "I've survived three drops, one toilet, and your 3 a.m. doomscrolling — and you still won't buy me a case."


def main() -> None:
    line = LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    length = len(line)  # characters, not bytes: the em dash is 1 char
    if not 1 <= length <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {length}")
    if len(line.encode("utf-8")) > 200:
        raise ValueError("entry must be at most 200 UTF-8 bytes")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(f"Wrote /output/entry.txt ({length} characters)")


if __name__ == "__main__":
    main()
