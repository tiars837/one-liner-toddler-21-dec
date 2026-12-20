#!/usr/bin/env python3
"""Toddler's One-Line Negotiation entry for the make.fun bounty.

Writes one funny line (at most 120 characters) that a toddler says
while negotiating bedtime with a parent, to /output/entry.txt.
The output directory can be overridden with MAKEFUN_OUTPUT_DIR for
local testing; the directory itself is never deleted.
"""

import os

LINE = (
    "I'm not sleepy. My eyes are just practicing blinking "
    "real slow, and one more story is their homework."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
