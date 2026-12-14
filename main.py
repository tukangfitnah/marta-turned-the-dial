#!/usr/bin/env python3
"""Write one alarm-clock excuse to entry.txt.

The destination is /output/entry.txt by default. When the
MAKEFUN_OUTPUT_DIR environment variable is set to a non-empty value,
entry.txt is written inside that directory instead. The file contains
exactly the line below with no trailing newline, so the file character
count equals the line character count.
"""

# Revision note: Marta turned-the-dial premise — the alarm pleads innocence, not marriage counseling.
import os
import sys

LINE = (
    'Marta reached across you at 6:30, turned my dial to OFF, '
    'and whispered, "Let him miss his flight." '
    "I'm not a marriage counselor."
)


def validate(line):
    """Return an error message, or None when the line passes the gate."""
    if not line.strip():
        return "entry must not be empty or whitespace only"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if not 1 <= len(line) <= 200:
        return "entry must be between 1 and 200 characters"
    return None


def main():
    problem = validate(LINE)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    data = LINE.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        view = memoryview(data)
        while view:
            written = os.write(fd, view)
            view = view[written:]
    finally:
        os.close(fd)
    return 0


if __name__ == "__main__":
    sys.exit(main())
