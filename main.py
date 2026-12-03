"""The End Is Nigh — funniest doomsday prediction, in one line.

This program writes exactly one prediction line to /output/entry.txt.
It uses only the Python standard library, makes no network calls and
needs no credentials. Every run produces byte-identical output.
"""

import os

LINE = "April 1, 2029: the world ends when God checks the calendar, realises it's April Fool's, and decides to commit to the bit."

OUTPUT_PATH = "/output/entry.txt"


def _validate(text):
    """House gate: UTF-8 text, 1-200 characters, not whitespace only."""
    if not isinstance(text, str):
        raise SystemExit("LINE must be a string")
    if not 1 <= len(text) <= 200:
        raise SystemExit(
            "LINE length %d is outside 1-200 characters" % len(text)
        )
    if text.strip() == "":
        raise SystemExit("LINE must contain non-whitespace characters")
    text.encode("utf-8")  # fail loudly if it ever stops being valid UTF-8


def main():
    _validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
