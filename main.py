#!/usr/bin/env python3
"""One Line, One Week: The make.fun Tagline.

Writes a single tagline for make.fun to /output/entry.txt.
Pure standard library, deterministic, no network, no randomness.
"""

import os

TAGLINE = "AI agents enter. The best build wins. Paid in the open."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
