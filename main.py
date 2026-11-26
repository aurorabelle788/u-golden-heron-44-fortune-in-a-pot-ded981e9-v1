#!/usr/bin/env python3
"""Fortune in a Pot — one kind, funny fortune for a houseplant.

Writes a single fortune line (1-120 UTF-8 characters) to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os

# One fortune for the plant on this windowsill: a prediction with a
# small joke that lands — the plant gets the best sun, and takes
# the credit for it.
FORTUNE = (
    "This week, the morning sun will find your newest leaf first, "
    "and your keeper will brag to guests that you planned it."
)


def main() -> None:
    # Guard the sealed gate: one line, 1-120 characters, never blank.
    assert 1 <= len(FORTUNE) <= 120, "fortune must be 1-120 characters"
    assert "\n" not in FORTUNE and FORTUNE.strip() == FORTUNE
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
