"""One Line: The Funniest Excuse for Being Late entry.

Writes the one-line excuse to /output/entry.txt, as the competition requires.
"""

import os

# Competition gate: the one-line excuse must be at most 200 characters.
MAX_CHARS = 200

LINE = (
    "Sorry I\u2019m late \u2014 my GPS took the \u2018scenic route,\u2019 "
    "and the scenery included three detours, a goat, and a road "
    "that ended in someone\u2019s garden."
)


def main() -> None:
    # Fail loudly rather than submit an over-limit or multi-line entry.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
