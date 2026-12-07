"""Entry for make.fun bounty: The GPS Has No Idea Where You Are.

Writes a single joke line, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt.
"""

import os

LINE = "You have arrived at your destination. Please ignore the lake."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # One line, one file: the gate reads /output/entry.txt as UTF-8 text
    # of 1-200 characters, so the line goes out exactly as written.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
