#!/usr/bin/env python3
"""Emit the houseplant's single line into the bounty output folder.

The plant has watched its neighbour get watered for eleven Tuesdays.
It is done competing with plastic.
"""

import os
from pathlib import Path

# The whole entry: one resigned sentence from the windowsill.
FERN_RIVAL_LINE = (
    "For 11 Tuesdays, Tom has watered the plastic fern beside me, "
    "proud it never wilts. I've given up — let him love the one "
    "that can't die."
)


def output_folder() -> Path:
    """Where the grader expects entry.txt, honouring the env override."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def check_line_fits_gate(line: str) -> None:
    """Guard the 1-160 character gate and the one-line rule."""
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars, gate is 1-160"
    assert "\n" not in line, "entry must stay on a single line"
    assert line.strip(), "entry must not be only whitespace"


def main() -> None:
    check_line_fits_gate(FERN_RIVAL_LINE)
    os.umask(0o022)
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(FERN_RIVAL_LINE + "\n")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
