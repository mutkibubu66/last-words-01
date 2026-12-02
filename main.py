#!/usr/bin/env python3
"""Last Words at One Percent.

Writes exactly one line -- the last words a phone battery at 1% says
to its owner before the screen goes black -- to /output/entry.txt.
Deterministic: the same line every run. Pure standard library only.
"""

import os
import sys

LINE = "Your boarding pass dies with me. The gate closes in ten minutes."

MAX_CHARS = 200


def validate_line(line: str) -> None:
    """Check the line is a single non-blank line of 1-200 characters.

    Exits non-zero with a clear error if the check fails, so a bad
    line never reaches the output file.
    """
    if not line or not line.strip():
        print("error: line must not be empty or only whitespace",
              file=sys.stderr)
        sys.exit(1)
    lines = line.splitlines()
    if len(lines) != 1:
        print(
            f"error: line must be exactly one line, got {len(lines)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if len(line) > MAX_CHARS:
        print(
            f"error: line must be at most {MAX_CHARS} characters, "
            f"got {len(line)}",
            file=sys.stderr,
        )
        sys.exit(1)


def main() -> None:
    validate_line(LINE)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read the file back and confirm it holds exactly the line we
    # validated: a partial write must never pass as a good entry.
    with open(output_path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("error: /output/entry.txt does not hold the validated line",
              file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
