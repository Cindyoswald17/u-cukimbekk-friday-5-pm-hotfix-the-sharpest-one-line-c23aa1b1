#!/usr/bin/env python3
"""Friday 5 PM Hotfix — a one-line commit message writer.

The program writes a single git commit subject for a Friday 5 PM
production hotfix to /output/entry.txt. The line is fixed and
deterministic: every run writes the same bytes, so the two grading
runs agree exactly.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The commit subject, kept in two halves so the fix and the cause
# stay readable: what is done, then what broke.
ACTION = "hotfix: revert Friday deploy"
CAUSE = "that broke checkout"


def build_line() -> str:
    """Join the action and the cause with one space into a single
    commit subject."""
    line = ACTION.strip() + " " + CAUSE.strip()
    return line.strip()


def check_line(line: str) -> None:
    """Refuse anything the gate would refuse, and anything a
    commit subject should not carry: blank, multi-line, longer
    than 100 characters, a trailing period, or an exclamation
    mark doing the work of precision."""
    if not line or line.isspace():
        raise ValueError("commit line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("commit line must be a single line")
    if len(line) > 100:
        raise ValueError("commit line must be at most 100 characters")
    if line.endswith("."):
        raise ValueError("commit subject takes no trailing period")
    if "!" in line:
        raise ValueError("commit subject takes no exclamation mark")


def main() -> None:
    line = build_line()
    check_line(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
