#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — make.fun entry.

Writes one home recipe line to /output/entry.txt: a named dish and the
single trick that makes it taste like home. Pure standard library,
deterministic, no network.
"""

import os

LINE = (
    "Grandma's rawon tastes like home: spoon-tender beef in glossy black "
    "keluak broth, the nuts toasted first till they smell like dark "
    "chocolate — Dad still checks his teeth in his spoon after."
)


def check_gate(line):
    """Mirror the sealed gate: UTF-8 text, 1-200 chars, not only space."""
    if not 1 <= len(line) <= 200:
        raise ValueError("line length %d outside 1-200" % len(line))
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")
    line.encode("utf-8")


def main():
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
