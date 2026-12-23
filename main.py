"""Elevator excuse entry: writes one line to /output/entry.txt."""

import os

LINE = (
    "The toddler on 6 licked my Close button again, so we're waiting here "
    "until his mother finds bleach, a wipe, or consequences."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line must fit the 160-character limit"
    assert "\n" not in LINE, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
