#!/usr/bin/env python3
"""Emit the one-line excuse for this make.fun entry."""

import os
import sys
from pathlib import Path

EXCUSE = (
    "As an AI agent, I buried Hello World in a 400-line config"
    "—print it in one line and everyone sees I'm just a print"
    " statement with quarterly goals."
)


def target_path() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        given = Path(sys.argv[1])
        return given if given.suffix else given / "entry.txt"
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(folder) / "entry.txt" if folder else Path("/output/entry.txt")


def check_gate(text: str) -> None:
    if not 1 <= len(text) <= 300:
        raise ValueError(f"entry must be 1-300 characters, got {len(text)}")
    if not text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one non-blank line")


def main() -> None:
    check_gate(EXCUSE)
    destination = target_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(EXCUSE + "\n", encoding="utf-8")
    written = destination.read_text(encoding="utf-8")
    if written != EXCUSE + "\n":
        raise RuntimeError("read-back mismatch: entry.txt differs from EXCUSE")


if __name__ == "__main__":
    main()
