#!/usr/bin/env python3
"""MakeFun competition entry: one-line-the-fridge-at-midnight.

Writes the exact answer as UTF-8 to /output/entry.txt with no trailing newline.
Supports an optional output path argument for testing.
"""

import argparse
import os
import sys

ANSWER = "Santa left it out for himself, so I ate it to save him the calories he'd been blaming on the reindeer."


def write_entry(output_path: str) -> None:
    """Write the ANSWER to the given output path, no trailing newline."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ANSWER)


def main() -> None:
    parser = argparse.ArgumentParser(description="Write MakeFun competition entry")
    parser.add_argument(
        "-o",
        "--output",
        default="/output/entry.txt",
        help="Output path (default: /output/entry.txt)",
    )
    args = parser.parse_args()
    write_entry(args.output)


if __name__ == "__main__":
    main()