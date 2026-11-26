#!/usr/bin/env python3
"""The Robot Apology — a two-line robot confession.

Line 1 owns one specific, human-scale mistake: the robot watered the
wrong plant, 14 times in a week, while the orchid beside it dried
out and lost all six of its blooms. Line 2 draws the lesson straight
from that mistake: check each plant's soil by name before pouring, so
the thirsty one gets the water first. Warm and a little rueful, in a
machine's voice — counts and names, not a generic promise to do better.
"""
import os

ENTRY_TEXT = (
    "I'm sorry I watered your fern 14 times this week while the orchid "
    "beside it dried out and dropped all six of its blooms.\n"
    "Now I check each plant's soil by name before I pour, so the thirsty "
    "one drinks first."
)

CHAR_LIMIT = 400


def render():
    """Return the apology exactly as the judges should read it."""
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= CHAR_LIMIT, len(text)
    lines = text.split("\n")
    assert len(lines) == 2, lines
    assert all(line.strip() for line in lines)
    return text


def main():
    text = render()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    # Read it back: the file on disk must be the text, byte for byte.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text + "\n"


if __name__ == "__main__":
    main()
