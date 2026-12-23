#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM.

Writes one text message (115 characters) to /output/entry.txt:
an empty desk mug texting its drinker at 3 PM to beg for a refill,
noting the phone got charged at 40% while the mug sits at 0%.
"""
import os

# The joke lands because the phone gets rescued long before empty:
# 40% is treated as an emergency, while the mug at 0% is told to keep
# performing. Framing the mug as an unpaid employee turns a refill
# request into a tiny workplace complaint the reader has also made.
TEXT = (
    "3pm. mug here: you charged your phone at 40%, i'm at 0%, "
    "empty, and still expected to perform. refill the employee."
)


def write_entry(text):
    """Write the single text message, keeping the trailing newline."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return path


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    write_entry(TEXT)


if __name__ == "__main__":
    main()
