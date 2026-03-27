#!/usr/bin/env python3
import json
import os
import re
import sqlite3

import bs4
import httpx


def init_db(words: list[str]):
    os.unlink("wordle.sqlite")
    conn = sqlite3.connect("wordle.sqlite")

    conn.execute("CREATE TABLE words (word VARCHAR(5) PRIMARY KEY)")
    for word in words:
        conn.execute("INSERT INTO words (word) VALUES (?)", (word,))
    conn.commit()


def fetch_words() -> list[str]:
    html = httpx.get("https://www.nytimes.com/games/wordle/index.html").text
    soup = bs4.BeautifulSoup(html, "html.parser")
    scripts = [str(tag["src"]) for tag in soup.find_all("script", src=True)]
    for script in scripts:
        js = httpx.get(script).text
        match = re.search(r'=(\["[\w]{5}"(?:,"[\w]{5}")+\])', js)
        if match:
            return json.loads(f"{match.group(1)}")
    raise Exception("Failed to fetch Wordle words")


if __name__ == "__main__":
    words = fetch_words()
    init_db(words)
