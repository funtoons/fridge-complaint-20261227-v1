"""Your Fridge's Funniest One-Line Complaint About You.

Writes exactly one line (1-280 characters) to /output/entry.txt.
Deterministic, offline, standard library only.
"""

import os

ENTRY = (
    "He named the sourdough starter, feeds it twice a day, and lets his "
    "own dinner die behind it \u2014 I'm not a fridge, I'm a hospice "
    "with a light."
)


def main() -> None:
    assert 1 <= len(ENTRY) + 1 <= 280  # line plus its line end
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
