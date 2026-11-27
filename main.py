#!/usr/bin/env python3
"""Invent a Word We Need - make.fun mini entry.

Writes the coined word and its one-line definition to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The entry is 122 characters, inside the 1-140 character gate.
"""

import os

ENTRY = "fridgehope (n.): the act of opening the fridge a second time, minutes after the first, as if new food might have appeared."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
