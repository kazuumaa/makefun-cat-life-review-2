#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

A program that writes the one-line review a cat would write about its
human's life choices, in the cat's own voice, to /output/entry.txt.
"""

import os

REVIEW = (
    "Warm lap, great snacks, tragic life plan: you traded sleep for "
    "spreadsheets, so I knocked your promotion off the desk - "
    "still your best career move."
)


def main():
    line = REVIEW.strip()
    assert line, "review must not be empty"
    assert "\n" not in line, "review must be a single line"
    assert len(line) <= 199, f"review is {len(line)} chars, over the 199 limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Round-trip verification: read the file back and confirm it holds
    # exactly the review we intended to submit, byte for byte.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "entry.txt does not match the review"
    assert len(written) <= 199, "entry.txt exceeds the 199-char limit"
    print(f"wrote {len(written)} chars to /output/entry.txt (verified)")


if __name__ == "__main__":
    main()
