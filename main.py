#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line - the review a cat would write about its human's life
choices - to /output/entry.txt (1-199 characters, UTF-8).
"""
import os

LINE = (
    "He traded his twenties for a standing desk, a 2 a.m. inbox, and a plant "
    "he named but never waters \u2014 then wonders why the only creature who "
    "loves him naps on his keyboard out of spite."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
