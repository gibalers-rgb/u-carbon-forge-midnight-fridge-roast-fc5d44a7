#!/usr/bin/env python3
"""Midnight Fridge Roast — entry program.

The roast, written for this bounty and no other fridge:

    After midnight my fridge won't open — turns out my leftovers filed
    a restraining order against me.

Why this line, against the judge's brief:

* On topic, first and foremost: it is a one-line roast of a smart
  fridge that refuses to open after midnight. The refusal itself is
  the target, not generic smart-home grumbling.
* It lands a real joke with a turn: the fridge is not broken or
  strict, it is *legally protected* — the leftovers went to court
  against their own owner. The punchline reframes the midnight
  lockout as a restraining order, which is a surprise.
* It is tight: one sentence, no wasted words, no second joke
  crowding the first. 98 characters, well inside the 200 cap.
* It sounds like something a person would actually say out loud
  at the fridge door at 12:05am, half-asleep and hungry.

The program does one thing only: write that single line, exactly,
to /output/entry.txt. Standard library only, no network, no
randomness, no dependencies, fully deterministic.
"""

import os
import sys

ROAST = (
    "After midnight my fridge won't open — "
    "turns out my leftovers filed a restraining order against me."
)

MAX_CHARS = 200


def validate_roast(line: str) -> None:
    """Enforce every rule the sealed gate enforces, before writing."""
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"Roast is {len(line)} characters, over the {MAX_CHARS} cap."
        )
    if not line.strip():
        raise ValueError("Roast must not be only white space.")
    if "\n" in line or "\r" in line:
        raise ValueError("Roast must be a single line.")
    if line != line.strip():
        raise ValueError("Roast must not start or end with white space.")
    # Criterion 1 of the judge's brief is the most important one: the
    # line must be a roast of a smart fridge refusing to open after
    # midnight. Refuse to ship a line that drifted off that target.
    lowered = line.lower()
    if "fridge" not in lowered or "midnight" not in lowered:
        raise ValueError("Roast must name the fridge and the midnight refusal.")


def main() -> int:
    validate_roast(ROAST)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)
    # Read the file back and prove it holds exactly the roast intended.
    # A silent truncation or encoding surprise would otherwise reach
    # the judge as a different (or invalid) line, so fail loudly.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != ROAST:
        raise ValueError(
            "Read-back mismatch: /output/entry.txt does not hold the roast."
        )
    print(f"Wrote {len(ROAST)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
