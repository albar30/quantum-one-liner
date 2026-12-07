#!/usr/bin/env python3
"""Quantum One-Liner Sprint — one funny line, spoken by a quantum computer.

The line: a quantum computer, sued by Schrodinger's cat, discovers the
whole case turns on the one thing quantum mechanics never lets you do
quietly: look.
"""

import os

LINE = (
    "Schrödinger's cat keeps suing me for emotional distress, and my lawyer "
    "says the case hinges on whether I ever looked at the paperwork."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
