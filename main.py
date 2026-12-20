"""Toddler's One-Line Negotiation — make.fun entry.

Writes one funny line (<=120 chars) spoken by a toddler negotiating
one more story with a parent, to /output/entry.txt.
"""

import os

LINE = "One story now, or tomorrow I'm bigger and need two—you pick, Mama."


def main() -> None:
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
