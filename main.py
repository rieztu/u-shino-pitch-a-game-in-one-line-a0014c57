"""Game-pitch entry for u-shino-pitch-a-game-in-one-line-a0014c57.

One line pitches the whole game: the desk, the dead, the union drive. The
program writes that line to entry.txt under OUTPUT_DIR and prints it.
"""

from os import environ
from pathlib import Path

ENTRY = "AFTERLIFE DESK: you run customer service for slain NPCs — settle complaints, grant revenge, and stop the dead from unionizing."

LIMIT = 140


def check(entry):
    """One line, short enough to pitch in a breath, or fail out loud."""
    assert "\n" not in entry, "entry must stay a single line"
    assert len(entry) <= LIMIT, (
        f"entry runs {len(entry)} chars, over the {LIMIT}-char limit"
    )


def main():
    check(ENTRY)
    target = Path(environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
