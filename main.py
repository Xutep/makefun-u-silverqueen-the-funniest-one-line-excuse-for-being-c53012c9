#!/usr/bin/env python3
"""Write one short, believable excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late \u2014 my alarm did its job perfectly; "
    "I just spent twenty minutes negotiating with it like it was open to terms."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
