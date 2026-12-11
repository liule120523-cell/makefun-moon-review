"""One Line: The Moon's Review of Earth.

Writes a single 140-characters-or-less line in the voice of the Moon
reviewing Earth after four billion years of watching it.

The line follows the pattern behind the winning one-liners on similar
make.fun bounties: a concrete number, a specific true detail, and a twist
ending. Here: four billion years of pulling the tides; twelve footprints,
one flag and a lost golf ball left behind by the Apollo crews; and the
twist — the Moon only ever shows Earth one face.
"""
import os
from pathlib import Path

MAX_CHARS = 140

LINE = (
    "I pulled your tides for four billion years; "
    "you left twelve footprints, one flag, a lost golf ball "
    "— and still ask why I show one face."
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "entry must be 1 to 140 characters"
    assert "\n" not in LINE, "entry must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
