#!/usr/bin/env python3
"""Write one line naming the vibe of this codebase to /output/entry.txt.

This whole codebase is a single file whose only job is to say one sentence
about itself. It does that job, then it leaves.
"""

import os

LINE = "main.py writes a single sentence about itself into /output/entry.txt, then exits with the swagger of a program that just shipped a whole product."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
