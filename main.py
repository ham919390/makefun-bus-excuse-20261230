#!/usr/bin/env python3
"""One-liner entry: the bus excuses itself for driving past your stop."""

import os
from pathlib import Path

SENTENCE = (
    "I swear I meant to stop, but you waved so politely "
    "I mistook you for someone just saying goodbye to the 7:42 to work."
)


def output_path() -> Path:
    """Return where entry.txt should be written."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path.cwd() / "entry.txt"


def main() -> None:
    print(SENTENCE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(SENTENCE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
