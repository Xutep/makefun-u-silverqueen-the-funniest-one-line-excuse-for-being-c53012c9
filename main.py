#!/usr/bin/env python3
"""Write one short, believable excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late \u2014 my alarm did its job perfectly; "
    "I just spent twenty minutes negotiating with it like it was open to terms."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
