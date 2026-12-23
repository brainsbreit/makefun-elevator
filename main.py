"""Elevator excuse entry: writes one line to /output/entry.txt."""

import os

LINE = (
    "The toddler on 6 licked my Close button again, so we're waiting here "
    "until his mother finds bleach, a wipe, or consequences."
)


def validate(line: str) -> str:
    """Return the entry line after checking the contest gate rules."""
    assert 1 <= len(line) <= 160, "line must fit the 160-character limit"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip(), "entry must not be only white space"
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
