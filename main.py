#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Writes the dish-and-trick line to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output).
"""

import os
from pathlib import Path

TEXT = (
    "mom's opor ayam, coconut chicken: keep frying the spice paste till "
    "the oil splits red at the edges, 12 min of stirring. bored yet? "
    "good, now it tastes like hers."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 200


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
