"""A Dog's One-Line Yelp Review — make.fun entry.

Writes one dog-voiced Yelp review to /output/entry.txt (or $MAKEFUN_OUTPUT).
Deterministic, stdlib only, no network.
"""

import os
import sys

ENTRY = (
    "The mailman smells like every dog in town, never knocks, "
    "never stays for pets \u2014 five stars, would bark at him again tomorrow."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Gate check: 1-200 UTF-8 chars, not only whitespace, single line."""
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace-only")
    if len(text) != len(text.encode("utf-8").decode("utf-8")):
        raise ValueError("entry is not valid UTF-8 text")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 200-char gate")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")


def main() -> int:
    validate(ENTRY)
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
