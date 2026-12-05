#!/usr/bin/env python3
"""Indonesia in One Line — entry program.

Writes a single promotional line (at most 280 characters) to
/output/entry.txt. No network, no input files, fully deterministic.
"""

import os

LINE = (
    "At dawn on Bromo the ash sea glows gold, and by lunch you're eating "
    "rendang still steaming in a Padang warung \u2014 one morning in "
    "Indonesia, and you'll be pricing a return flight before you've even left."
)

MAX_CHARS = 280


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert line == LINE, "line must be a single line"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
