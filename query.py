#!/usr/bin/env python3
import argparse
import re
import sqlite3


def load() -> list[str]:
    conn = sqlite3.connect("wordle.sqlite")
    cur = conn.cursor()
    return [w[0] for w in cur.execute("SELECT word FROM Words").fetchall()]


def match(word: str, pattern: re.Pattern[str]):
    return pattern.fullmatch(word) is not None


def has_none(word: str, chars: str):
    for c in chars:
        if c in word:
            return True
    return False


def has_all(word: str, chars: str):
    for c in chars:
        if c not in word:
            return False
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pattern", default=".....")
    parser.add_argument("--exclude", default="")
    parser.add_argument("--include", default="")
    args = parser.parse_args()

    pattern = re.compile(args.pattern)
    exclude = args.exclude
    include = args.include

    words = load()
    words = sorted(
        [
            w
            for w in words
            if match(w, pattern) and has_all(w, include) and not has_none(w, exclude)
        ]
    )
    print("\n".join(words))


if __name__ == "__main__":
    main()
