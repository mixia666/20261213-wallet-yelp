"""Write a wallet's Yelp review of its owner to /output/entry.txt.

One line, at most 199 characters, English, star-rating energy, specifics
only a wallet would know. Deterministic, no network.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 199

LINE = (
    "★☆☆☆☆ I contain $4, a gym card from 2019, and receipts for 2 a.m. "
    "'investments' — he treats me like an ATM with abandonment issues.\n"
)


def validate_line(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if text.strip().count("\n") != 0:
        raise ValueError("line must be a single line")
    text.encode("utf-8")


def main():
    validate_line(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
