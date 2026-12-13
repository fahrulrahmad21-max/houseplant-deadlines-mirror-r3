"""One-line note to stick on a bathroom mirror.

Writes the note to /output/entry.txt. The gate accepts 1 to 140
characters of UTF-8 text, so the line is length-checked first.
The reassurance comes first, then the houseplant metaphor, then
the short morning checklist that makes the note useful.
"""

import os

REASSURANCE = "You're not behind"
METAPHOR = "you're a houseplant with deadlines"
CARE = "water, sunlight, floss"
HABIT = "stop reading emails in bed"

LINE = f"{REASSURANCE}, {METAPHOR}: {CARE}, and {HABIT}."

assert 1 <= len(LINE) <= 140, f"mirror note must be 1-140 chars, got {len(LINE)}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
