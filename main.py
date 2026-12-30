#!/usr/bin/env python3
"""One-liner entry: the bus excuses itself for driving past your stop.

Standard library only. Prints the sentence and writes it, as a single
line, to ``entry.txt`` in ``MAKEFUN_OUTPUT_DIR`` when that variable is
set to a non-empty path, otherwise in the current working directory.

The write is atomic: the text is first written to a temporary file in
the destination directory, flushed and fsynced, given mode 0644, and
then moved over the target with ``os.replace``. A grader therefore
never observes a half-written ``entry.txt``, and a failure mid-write
leaves any previous ``entry.txt`` intact with no temp file behind.
"""

import os
import sys
import tempfile
from pathlib import Path

SENTENCE = (
    "I swear I meant to stop, but you waved so politely "
    "I mistook you for someone just saying goodbye to the 7:42 to work."
)


def output_dir() -> Path:
    """Resolve the destination directory, honouring MAKEFUN_OUTPUT_DIR.

    A blank or whitespace-only value is treated as unset. ``~`` is
    expanded so a home-relative path from the environment still works.
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if raw:
        return Path(raw).expanduser()
    return Path.cwd()


def write_entry(target: Path) -> None:
    """Atomically write the one-line entry to ``target`` with mode 0644."""
    target.parent.mkdir(parents=True, exist_ok=True)

    payload = SENTENCE + "\n"
    # Guard the one-line contract before touching the filesystem.
    if payload.count("\n") != 1 or not payload.strip():
        raise ValueError("entry must be exactly one non-empty line")

    fd, tmp_name = tempfile.mkstemp(
        dir=target.parent, prefix=".entry-", suffix=".tmp"
    )
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        # Set the mode on the temp file so the replaced target is
        # world-readable (0644) from the moment it appears, regardless
        # of the process umask or mkstemp's restrictive 0600 default.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        # Never leave a stray temp file behind on failure.
        tmp_path.unlink(missing_ok=True)
        raise


def main() -> int:
    print(SENTENCE)
    target = output_dir() / "entry.txt"
    try:
        write_entry(target)
    except OSError as exc:
        print(f"error: could not write {target}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
