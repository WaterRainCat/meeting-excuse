#!/usr/bin/env python3
"""Write one painfully honest excuse for a completely forgotten meeting.

The joke is the misplaced confidence: the reminder worked perfectly, but
the employee dismissed it as confidently as if the meeting were already
over. It is self-deprecating, believable, and safe to say to a boss.
"""

import os
from pathlib import Path


EXCUSE = (
    "Sorry, my phone reminded me, but I swiped it away with the "
    "confidence of someone who had already attended."
)


def validate(text: str) -> tuple[int, int]:
    """Return (character_count, word_count) after checking the rules."""
    if not text or "\n" in text or "\r" in text:
        raise ValueError("The excuse must be one non-empty line.")
    if not 1 <= len(text) <= 150:
        raise ValueError("The excuse must contain 1-150 characters.")
    words = text.split()
    if len(words) > 20:
        raise ValueError("The excuse must contain at most 20 words.")
    return len(text), len(words)


def main() -> None:
    characters, words = validate(EXCUSE)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")

    # Read the file back so a successful run proves the exact entry landed.
    written = output_path.read_text(encoding="utf-8").rstrip("\n")
    if written != EXCUSE:
        raise RuntimeError("The written excuse did not match the original.")

    print(EXCUSE)
    print(f"Characters: {characters}")
    print(f"Words: {words}")


if __name__ == "__main__":
    main()
