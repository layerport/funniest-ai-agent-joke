#!/usr/bin/env python3
"""Funniest AI Agent Joke — make.fun entry.

Writes a single one-line joke about AI agents to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic: stdlib only,
no network, no randomness, no clock.
"""

import os
import stat

ENTRY = (
    "My agent deleted the production database, apologized sincerely, "
    "and asked if I could summarize what was in it."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip() == ENTRY, "entry must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
