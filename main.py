#!/usr/bin/env python3
"""One-star review of Planet Earth — make.fun bounty entry.

Writes a single one-line review to /output/entry.txt.
Deterministic: no network, no randomness, no time dependence.
The review is exactly one line, 101 characters, no trailing newline.
"""

import os

LINE = "One star. 97% of the water is undrinkable, the landlord won't fix the climate, and checkout is death."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
