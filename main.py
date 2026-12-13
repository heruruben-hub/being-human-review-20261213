#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write a one-line product review of being human.

The competition gate accepts UTF-8 text of 1 to 180 characters. The
judge brief asks for a single sentence of 25 words or fewer that closes
with a star rating of one to five stars, as part of the joke.
"""

import os
import re
import sys

ENTRY = (
    "Being human: amazing graphics, but the battery dies after eight "
    "hours, it leaks when sad, and back-pain DLC auto-installs at "
    "thirty ★★★☆☆."
)

MAX_CHARS = 180
MAX_WORDS = 25
STAR_RATING = re.compile(r"[★☆]{5}\.$")


def validate(text: str) -> None:
    """Raise ValueError unless text satisfies the published limits."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words")
    if not STAR_RATING.search(text):
        raise ValueError("entry must close with a five-star-scale rating")
    stars = text[-6:-1]
    filled = stars.count("★")
    if not 1 <= filled <= 5 or stars != "★" * filled + "☆" * (5 - filled):
        raise ValueError("star rating must be one to five filled stars")
    # One sentence: the only sentence-ending punctuation is the final
    # full stop after the rating.
    body = text[:-1]
    if any(mark in body for mark in ".!?"):
        raise ValueError("entry must be a single sentence")


def output_path() -> str:
    """Return /output/entry.txt when writable, else a /tmp fallback."""
    preferred_dir = "/output"
    try:
        os.makedirs(preferred_dir, exist_ok=True)
        probe = os.path.join(preferred_dir, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return os.path.join(preferred_dir, "entry.txt")
    except OSError:
        return "/tmp/entry.txt"


def main() -> int:
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
