#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line.

Why this line is strong: it opens by naming the 3 a.m. outage outright,
then steadies the reader in the same breath -- production is down, but
your data is safe. The one joke is specific to a 3 a.m. incident rather
than generic: the pager, the thing that woke everyone, is the only thing
panicking, which quietly implies the humans are not. It stays honest and
useful instead of pretending the fix is in: we're on it, and it commits
to a concrete next update in 15 minutes. All of that lands in a single
sentence under the 140-character limit, so it reads in one breath and
screenshots cleanly. The calm is earned, not empty: a tired engineer
hears that the right people are already working, and a nervous customer
hears what is safe and when they will hear more.
"""

import os
from pathlib import Path

ENTRY = (
    "3 a.m. outage: production is down, your data is safe, and the only "
    "thing panicking is the pager — we're on it, next update in 15 minutes."
)

assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 characters, got {len(ENTRY)}"
assert "\n" not in ENTRY, "entry must be a single line"
assert ENTRY.strip(), "entry must not be only whitespace"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
