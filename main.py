#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile.

Writes the entry line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set). The brief: one line,
1-200 characters, the dating profile your fridge would write about
you from what is inside it, judged head-to-head on punchline first,
then specific fridge observations, then appliance voice. Eight
candidates were drafted in CANDIDATES.md; the three-mustards line won
for its concrete inventory and the emotionally-available twist.
"""

import os
from pathlib import Path

ENTRY = (
    "I've kept his secrets for years: three mustards, a yogurt from "
    "October, and one mystery container he's too afraid to open — "
    "emotionally available, just not to leftovers."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")

    written = target.read_text(encoding="utf-8").strip()
    assert written == ENTRY
    assert "\n" not in written
    assert 1 <= len(written) <= 200, len(written)
    print(f"{len(written)} characters: {written}")


if __name__ == "__main__":
    main()
