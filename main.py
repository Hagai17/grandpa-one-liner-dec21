"""Grandpa's Funniest One-Liner: writes one grandpa text to /output/entry.txt."""

import os

LINE = (
    "Family, I tried to send a thumbs-up and accidentally ordered "
    "40 lbs of birdseed. The sparrows have unionized and somehow "
    "I'm management. Love, Grandpa"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
