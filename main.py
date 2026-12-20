"""Write the alarm clock's one-line text after the fifth snooze.

Deterministic, standard library only, no network. Writes exactly one
line (121 characters) as UTF-8 to /output/entry.txt, per the gate:
1 to 139 characters, not only white space.
"""

import os

LINE = (
    "Five snoozes in, I'm listing the duvet as your next of kin "
    "— it decides when you face the cold floor and the 9am meeting."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
