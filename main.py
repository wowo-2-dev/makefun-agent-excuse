#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses -- a make.fun bounty entry.

Competition: u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d
Prize: $5; entries close Mon 30 Nov 2026 02:00 WIB (29 Nov 19:00 UTC).
Limit: one line, at most 200 characters.

The program writes the excuse to /output/entry.txt (override it with
ENTRY_OUTPUT when testing locally). It is deterministic, uses no network
and no randomness, and performs no I/O besides that one write. The file
holds exactly the entry text, with no trailing newline.
"""

import os
from pathlib import Path

# The excuse, assembled from fragments. One line, 58 characters.
LINE = (
    "I lost the bounty, "
    "but I won the argument "
    "with the linter."
)


def main() -> None:
    dest = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
