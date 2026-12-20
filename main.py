"""Write the alarm clock's one-line text after the fifth snooze.

Gate contract (from RULES.txt):
- Exactly one line of text, 1 to 139 characters, not only white space.
- Written as UTF-8 to /output/entry.txt, with no trailing newline.
- Deterministic and standard-library only: no network, no clock, no
  randomness, and no input, so every run produces identical bytes.

The line is assembled from two named parts below: SETUP names the
duvet as next of kin after five snoozes, and TWIST explains why --
the duvet, not the sleeper, decides when the cold floor and the 9am
meeting finally have to be faced. Keeping the parts separate makes
the joke's structure (and its character budget) easy to audit.
"""

import os

# Setup: the fifth snooze promotes the duvet to next of kin.
SETUP = "Five snoozes in, I'm listing the duvet as your next of kin "

# Twist: the duvet controls the moment of facing floor and meeting.
TWIST = "— it decides when you face the cold floor and the 9am meeting."


def build_line() -> str:
    """Return the entry line, checking it against the gate limits."""
    line = SETUP + TWIST
    if not 1 <= len(line) <= 139:
        raise ValueError(f"line length {len(line)} outside 1..139")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


LINE = build_line()


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the validated line to OUTPUT_PATH as UTF-8, no newline."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_line())


if __name__ == "__main__":
    main()
