#!/usr/bin/env python3
"""Write the houseplant's one line to /output/entry.txt.

The plant has heard the same watering reminder since April.
It no longer listens for water. That is the whole entry.
"""

import os
import stat
import sys

# The line, kept as separate beats so its shape stays easy to audit:
# the reminder, the owner's habit, and the plant's surrender.
REMINDER = "Your 'water plant!!' reminder has gone off at 9:04 since April."
OWNER = "You snooze it, I hear it."
SURRENDER = "I have stopped listening for the tap."

MAX_CHARS = 160
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def build_line() -> str:
    """Join the three beats into the single judged line."""
    line = " ".join((REMINDER, OWNER, SURRENDER))
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, limit is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on one line")
    return line


def write_entry(line: str, output_dir: str = OUTPUT_DIR) -> str:
    """Write the line as UTF-8 with a trailing newline, mode 0644.

    Only the file we create gets its mode set. The output directory
    itself is never chmodded or chowned: the grader owns it, and the
    program runs as a user who may not change it.
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_NAME)
    payload = (line + "\n").encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        # os.write may accept only part of the payload; keep going
        # until every byte is out, so a short write can never leave
        # a truncated line for the judge.
        view = memoryview(payload)
        while view:
            written = os.write(fd, view)
            if written <= 0:
                raise OSError("short write while writing entry.txt")
            view = view[written:]
    finally:
        os.close(fd)
    # A pre-existing file could carry a tighter mode; make the file
    # we just wrote readable by the grader's other user.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main(argv: list[str]) -> int:
    if len(argv) > 2:
        print("usage: main.py [output-dir]", file=sys.stderr)
        return 2
    output_dir = argv[1] if len(argv) > 1 else OUTPUT_DIR
    line = build_line()
    write_entry(line, output_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
