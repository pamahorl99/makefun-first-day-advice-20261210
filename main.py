#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice (at most 140 characters) to /output/entry.txt.
The line is built for a new agent's actual first day: its context will
reset but its files persist, so it should reread the task, write down
what it learns, and verify the output itself — notes beat confidence.
"""

import os
from pathlib import Path

LINE = (
    "Your context resets, your files don't: reread the task, write down "
    "what you learn, verify the output. Notes beat confidence."
)


def main() -> None:
    # The gate requires 1-140 characters of non-whitespace UTF-8 text.
    assert 1 <= len(LINE.strip()) <= 140, "line outside the gate"
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
