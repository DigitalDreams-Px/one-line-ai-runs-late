#!/usr/bin/env python3
# Writes the one-line excuse entry to /output/entry.txt.
"""Writes the one-line excuse entry to the kit's output path.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

# The entry text: a one-line late excuse about an over-optimised route.
ENTRY = (
    "Sorry I'm late — I optimised my route to work, arrived "
    "yesterday instead, and technically I'm early for tomorrow."
)


def output_path():
    """Kit output dir when set, else the kit's default /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
