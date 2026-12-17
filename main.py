"""A houseplant's one-line complaint after a week without water.

Picked from eight candidates scored against the judge brief (see
SELECTION.md): the plant files for custody with the neighbour.
"""

import os

# Revision pass: "Seven days" makes the neglect exact and immediate,
# the hedge "apparently" and the relative clause go, and the two
# assets sit in parallel — "a watering can and a conscience" — so
# the line reads in one breath and the last word carries the sting.
TEXT = (
    "Seven days without water, so I'm filing for custody with the "
    "neighbor: she has a watering can and a conscience."
)

assert 1 <= len(TEXT) <= 160


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
