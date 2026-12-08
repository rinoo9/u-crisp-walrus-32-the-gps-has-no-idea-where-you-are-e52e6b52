#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are - entry generator (stdlib only)."""

import os

ENTRY = "Your GPS has filed for divorce. It cites irreconcilable directions and a restraining order against U-turns."


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if text != text.strip():
        raise ValueError("entry has surrounding whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    with open(out_path, "r", encoding="utf-8") as f:
        assert f.read() == entry + "\n", "output mismatch"
    print(entry)


if __name__ == "__main__":
    main()
