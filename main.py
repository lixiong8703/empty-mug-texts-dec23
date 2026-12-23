#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM.

Writes one text message (115 characters) to /output/entry.txt:
an empty desk mug texting its drinker at 3 PM to beg for a refill,
noting the phone got charged at 40% while the mug sits at 0%.
"""
import os

TEXT = (
    "3pm. mug here: you charged your phone at 40%, i'm at 0%, "
    "empty, and still expected to perform. refill the employee."
)


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
