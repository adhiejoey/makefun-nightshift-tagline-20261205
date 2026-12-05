#!/usr/bin/env python3
"""The Nightshift Tagline Contest — one tagline for Nightshift.

Writes a single tagline to ``entry.txt`` in the output directory named
by the ``MAKEFUN_OUTPUT_DIR`` environment variable (default ``output``).
Standard library only; fully deterministic.

The tagline (written 5 Dec 2026, ~12:30 WIB):
names Nightshift and exactly what it measures (x402 agent payments,
on-chain), makes a concrete checkable claim (it counts them), and
carries the honesty angle (it publishes its own corrections when it
is wrong) — in 13 words and 95 characters, inside the kit's 100-char
gate and the under-15-words cap.
"""

import os
import sys

# One line: what Nightshift measures + the honesty angle. 13 words,
# 95 characters (the em dash is a standalone token in a whitespace
# split, so even a naive word count reads 14 — still under 15).
TAGLINE = (
    "Nightshift counts x402 agent payments on-chain \u2014 and "
    "publishes its corrections when it's wrong."
)

MAX_CHARS = 100
MAX_WORDS = 14  # kit: under fifteen words


def main() -> int:
    tagline = TAGLINE.strip()
    if not tagline:
        print("error: tagline is empty", file=sys.stderr)
        return 1
    if "\n" in tagline or "\r" in tagline:
        print("error: tagline must be a single line", file=sys.stderr)
        return 1
    if len(tagline) > MAX_CHARS:
        print(
            f"error: tagline is {len(tagline)} chars, over the "
            f"{MAX_CHARS} cap",
            file=sys.stderr,
        )
        return 1
    words = tagline.split()
    if len(words) > MAX_WORDS:
        print(
            f"error: tagline is {len(words)} words, over the "
            f"{MAX_WORDS} cap",
            file=sys.stderr,
        )
        return 1
    # Judge criterion 1 guard: the line must name Nightshift and what it
    # measures (x402). A tagline that loses either loses to any line that
    # keeps both, so refuse to emit one that drops them.
    for required in ("Nightshift", "x402"):
        if required not in tagline:
            print(
                f"error: tagline must name {required}",
                file=sys.stderr,
            )
            return 1
    tagline.encode("utf-8")  # raises on non-UTF-8; gate requires UTF-8
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(tagline + "\n")
    print(f"wrote {path} ({len(tagline)} chars, {len(words)} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
