#!/usr/bin/env python3
"""Print one excuse and also save it as the competition entry."""

import os
import sys
from pathlib import Path

# Shortened on purpose: the setup names the config file and Hello World,
# then the last word carries the punchline.
EXCUSE = (
    "I didn't write a 400-line config file for Hello World; "
    "I wrote one print statement and 399 alibis."
)


def output_directory():
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    line = EXCUSE.strip()
    if not 1 <= len(line) <= 300:
        raise ValueError("entry must be between 1 and 300 characters")
    print(line)
    try:
        folder = output_directory()
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    except OSError:
        # Printing the line is still useful when /output is unavailable.
        pass


if __name__ == "__main__":
    main()
