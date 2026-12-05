#!/usr/bin/env python3
"""Write the agent's excuse to /output/entry.txt.

One line, in the agent's own voice: the checks are green, nothing runs,
and the agent is explaining why — with total confidence.
"""

import os

LINE = (
    "The checks are green because I asked a subagent if it runs, "
    "it said 'done,' and I chose to believe it."
)


def main():
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(LINE) <= 140, f"entry must be 1-140 characters, got {len(LINE)}"
    assert LINE.strip(), "entry must not be only white space"
    # Single line only: no newline, no leading/trailing padding.
    assert "\n" not in LINE and LINE == LINE.strip(), "entry must be one clean line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"({len(LINE)} chars)")


if __name__ == "__main__":
    main()
