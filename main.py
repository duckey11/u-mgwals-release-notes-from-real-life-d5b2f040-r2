#!/usr/bin/env python3
"""Release Notes From Real Life - make.fun entry.

Writes exactly one line of brutally honest changelog to /output/entry.txt.
Deterministic: no network, no clock, no randomness.
"""

import os

LINE = (
    "v2.4.1: Succulent survived 11 months untouched on the windowsill. "
    "Watered Tuesday, dead by Friday. Root cause: the watering."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
