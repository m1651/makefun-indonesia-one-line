#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes a single line promoting Indonesia to /output/entry.txt.
Deterministic, no network, no input files.
"""

LINE = (
    "At dawn, Bromo's ash sea glows gold under your boots; by lunch, rendang "
    "steams in a Padang warung and the sea is warm enough to swim in all "
    "afternoon \u2014 Indonesia is one flight away."
)


def main() -> None:
    line = LINE

    # Gate checks, mirroring the sealed scorer:
    # UTF-8 text, 1 to 280 characters, not only whitespace, single line.
    if not line or line.strip() == "":
        raise SystemExit("gate failed: line is empty or only whitespace")
    if len(line) > 280:
        raise SystemExit(f"gate failed: line is {len(line)} characters (> 280)")
    if "\n" in line or "\r" in line:
        raise SystemExit("gate failed: line is not a single line")
    line.encode("utf-8")  # raises if not valid UTF-8-encodable text

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)  # no trailing newline

    # Re-read the written file and re-verify the gate on the actual bytes.
    with open("/output/entry.txt", "rb") as f:
        written = f.read().decode("utf-8")
    if written != line:
        raise SystemExit("gate failed: written file differs from the line")
    if written.endswith("\n"):
        raise SystemExit("gate failed: trailing newline written")


if __name__ == "__main__":
    main()
