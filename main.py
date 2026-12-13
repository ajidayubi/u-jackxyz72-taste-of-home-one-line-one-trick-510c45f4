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


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
