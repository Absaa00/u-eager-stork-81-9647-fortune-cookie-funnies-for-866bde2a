#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Fortune cookie for software engineers.

Prints one deterministic, offline fortune line for a software engineer
to the grader output path (/output/entry.txt by default).
No network, no API key, no randomness. The line is short on purpose:
one sentence a tired engineer can read while the build is still green.
"""

import os

FORTUNE = "Your next deploy will pass on the first try \u2014 just don't touch the code that already works."


def main():
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(FORTUNE + "\n")


if __name__ == "__main__":
    main()
