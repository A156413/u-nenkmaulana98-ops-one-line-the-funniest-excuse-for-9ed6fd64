"""One Line: The Funniest Excuse for Being Late entry.

Writes the one-line excuse to /output/entry.txt, as the competition requires.
"""

import os

LINE = (
    "Sorry I\u2019m late \u2014 my GPS called this route "
    "\u2018character-building,\u2019 and it built several characters "
    "I never want to meet again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
