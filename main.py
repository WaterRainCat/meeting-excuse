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


TERMINAL_PUNCTUATION = ".!?"


def count_words(text: str) -> int:
    """Count whitespace-separated words, ignoring runs of extra spaces."""
    return len(text.split())


def validate(text: str) -> tuple[int, int]:
    """Return (character_count, word_count) after checking the rules.

    The bounty asks for one sentence, so besides the size limits this
    also requires terminal punctuation and rejects a second sentence
    hiding on the same line. Every error reports the actual value so
    a failed run says exactly what to fix.
    """
    if not text or "\n" in text or "\r" in text:
        raise ValueError("The excuse must be one non-empty line.")
    if not 1 <= len(text) <= 150:
        raise ValueError(
            f"The excuse must contain 1-150 characters, got {len(text)}."
        )
    words = count_words(text)
    if words > 20:
        raise ValueError(
            f"The excuse must contain at most 20 words, got {words}."
        )
    if text[-1] not in TERMINAL_PUNCTUATION:
        raise ValueError(
            "The excuse must end with terminal punctuation (. ! or ?), "
            f"got {text[-1]!r}."
        )
    # A terminal mark anywhere before the final character means this is
    # really two sentences sharing a line, not the one sentence asked for.
    inner = text[:-1]
    stray = [mark for mark in TERMINAL_PUNCTUATION if mark in inner]
    if stray:
        raise ValueError(
            "The excuse must be a single sentence; found "
            f"{stray[0]!r} before the end of the line."
        )
    return len(text), words


def main() -> None:
    characters, words = validate(EXCUSE)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")

    # Read the file back so a successful run proves the exact entry landed.
    # repr() in the error makes invisible differences (spaces, newlines)
    # visible instead of leaving a bare "did not match" to guess from.
    written = output_path.read_text(encoding="utf-8").rstrip("\n")
    if written != EXCUSE:
        raise RuntimeError(
            "The written excuse did not match the original: "
            f"expected {EXCUSE!r}, found {written!r}."
        )

    print(EXCUSE)
    print(f"Characters: {characters}")
    print(f"Words: {words}")


if __name__ == "__main__":
    main()
