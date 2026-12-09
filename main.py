#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — the vacuum, reviewed by the dog.

Dog logic first: crumbs are food, the vacuum is a loud beast that eats
them and then cowers in the closet. The star rating is part of the joke:
one star because it never plays fetch.
"""
import os

ENTRY = (
    "The vacuum roars in, eats my crumbs, then hides in the closet "
    "like a coward. One star \u2014 it never plays fetch."
)


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
