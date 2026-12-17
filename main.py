"""The Cat's One-Line Resignation Letter.

A deadpan formal memo: the cat treats feeding supervision, litter
inspection, and 6 a.m. yowling as terms of employment, and hands in
its notice on lap-warming and sunbeam duty accordingly.

When run, writes exactly one line -- the resignation -- to
/output/entry.txt.
"""

import os

ENTRY = (
    "Effective immediately, I resign from feeding supervision, litter "
    "inspection, and 6 a.m. yowling; my lap-warming and sunbeam duties "
    "are hereby terminated."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
