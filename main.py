#!/usr/bin/env python3
"""Best Excuse Wins — a one-sentence excuse for make.fun.

Writes the excuse to ``entry.txt`` in the harness output directory so the
gate can read it back: UTF-8, 1-140 characters, one sentence.
"""

import os
import sys

ENTRY = (
    "My laptop updated at 11:58, restarted at 11:59, and by the time "
    "it asked how my day was going, the deadline had left without me."
)

MAX_CHARS = 140


def validate(text):
    """Check the entry against the gate rules; raise ValueError if it fails."""
    if not text:
        raise ValueError("entry is empty")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry contains a control character")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def output_dir():
    """Resolve where entry.txt goes: harness dir, env override, or local out/."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    if os.access("/output", os.W_OK):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "out")


def main():
    excuse = validate(ENTRY)
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(excuse + "\n")
    print(excuse)
    print("characters: %d" % len(excuse))
    return 0


if __name__ == "__main__":
    sys.exit(main())
