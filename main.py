"""Entry for make.fun 'What You'd Do With Your Last $100'.

Writes one line to /output/entry.txt: exactly what the last $100
would be spent on, split into concrete amounts, and why.
"""

import os

LINE = (
    "Sixty dollars for a used bike, twenty-five for a lock, fifteen for one "
    "hot meal with coffee \u2014 the bike gets me to any job in town, and the "
    "meal reminds me why I need one."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
