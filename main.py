#!/usr/bin/env python3
"""Write one funny excuse for being late to the output entry file."""

import os


LINE = (
    "I followed a man who looked exactly like me, assuming "
    "he knew a shortcut, and he led me to his job."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
