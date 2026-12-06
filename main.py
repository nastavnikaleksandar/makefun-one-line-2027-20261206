#!/usr/bin/env python3
"""Make.fun One Line, 2027 - deterministic one-sentence prediction."""

import os

# The one-sentence prediction for Make.fun One Line, 2027.
# Predicts that five nations will adopt Bitcoin as legal tender,
# contrasted with gold requesting a firmware update.
PREDICTION = "In 2027, gold requests a firmware update while five nations adopt Bitcoin as legal tender."

# Output configuration.
OUTPUT_FILE = "/output/entry.txt"


def write_entry(sentence: str, path: str) -> None:
    """Write the entry sentence to the output path as UTF-8 text.

    Creates the output directory if it does not exist.
    Overwrites any existing file at the path.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(sentence)


def main() -> None:
    """Execute the entry program: write the 2027 prediction."""
    write_entry(PREDICTION, OUTPUT_FILE)


if __name__ == "__main__":
    main()