#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes the single funniest line a CAPTCHA challenge could say to a
human proving they are not a robot, to /output/entry.txt.

The joke is in the machine's own voice: polite, suspicious, faintly
smug — and it lets slip the open secret that the challenge itself is
free labour. The line is fixed, so every run writes byte-identical
output.
"""

from pathlib import Path

ENTRY_LINE = (
    "Select all images with traffic lights. "
    "Robots, please select them too \u2014 "
    "your free labour is what keeps this website running."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def validate(line: str) -> str:
    """The gate wants UTF-8 text of 1 to 200 characters, not only whitespace."""
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    return line


def main() -> None:
    line = validate(ENTRY_LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    print(f"Wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
