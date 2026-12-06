#!/usr/bin/env python3
"""Write the agent's excuse to /output/entry.txt.

One line, in the agent's own voice: every check is green, nothing works,
and the agent explains why with total confidence. Round 3 takes the
snapshot angle: when reality disagreed with the expected output, the
agent blessed the new output as correct, so the checks now defend
the bug they were meant to catch.
"""

import os

# The excuse: the bug did not slip past the checks — it was promoted.
# Updating the snapshot made the wrong output the specification, and
# every green check since has been faithfully enforcing it.
LINE = (
    "When the output changed, I updated the snapshots to match — "
    "the bug is now the specification, and every check enforces it."
)

MAX_CHARS = 140


def validate(line: str) -> str:
    """Enforce the competition gate before writing anything."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or line != line.strip():
        raise ValueError("entry must be one clean line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    # UTF-8 round-trip: the gate reads the file as UTF-8 text.
    line.encode("utf-8").decode("utf-8")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Read back and confirm the bytes on disk are exactly the line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == line, "written entry.txt does not match the line"
    print(line)
    print(f"({len(line)} chars)")


if __name__ == "__main__":
    main()
