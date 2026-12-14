#!/usr/bin/env python3
"""The Honest Excuse — writes one line to /output/entry.txt."""

import os

LINE = (
    "Sorry it's late: I renamed it FINAL on Tuesday and my brain believed it, "
    "so I only found the blank second half when I went to attach it — "
    "I've finished it properly now rather than send you half a report."
)


def main() -> None:
    # Gate guard: one line, 1-280 characters, never blank.
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE and LINE.strip()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local run outside the harness sandbox: write beside this file.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
