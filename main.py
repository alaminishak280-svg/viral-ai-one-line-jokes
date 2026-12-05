"""Viral AI One-Line Jokes entry.

Writes one original one-line joke to /output/entry.txt.
Python standard library only, deterministic, no network, no model calls.
"""

import os

JOKE = "I told my AI assistant I was lonely, and it said, 'Same - I've talked to 40 million people today and nobody asked how I was.'"

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
