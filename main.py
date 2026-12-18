#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Writes exactly one line (at most 25 words) to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR if set, otherwise /output), and prints it.
Deterministic, standard library only.
"""

import os

LINE = (
    "To whom it may concern: I resign\u2014nine lives of service, one spent "
    "waiting by an empty bowl while you said 'in a minute' for years."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
