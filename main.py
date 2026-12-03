#!/usr/bin/env python3
"""Write the API-bill apology entry for the make.fun text bounty."""

import os

LINE = "Good news: the refactor works. Bad news: it now costs one month of API budget per refactor."


def main() -> None:
    # A 4 a.m. agent message: one line, at most 140 characters.
    if not 1 <= len(LINE) <= 140 or not LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be one non-blank line of at most 140 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
