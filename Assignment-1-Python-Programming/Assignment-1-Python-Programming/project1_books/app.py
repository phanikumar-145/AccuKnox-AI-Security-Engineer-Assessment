"""Fetch books from a JSON API, persist them in SQLite, and display them."""
import argparse
from contextlib import closing
import sqlite3
import sys
import requests

DEFAULT_URL = "http://127.0.0.1:8000/books"

def fetch_books(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, list):
        raise ValueError("API response must be a JSON array of books")
    books = []
    for i, item in enumerate(data, 1):
        if not isinstance(item, dict):
            raise ValueError(f"Book {i} must be an object")
        title, author, year = item.get("title"), item.get("author"), item.get("publication_year")
        if not isinstance(title, str) or not title.strip() or not isinstance(author, str) or not author.strip():
            raise ValueError(f"Book {i} needs a non-empty title and author")
        if type(year) is not int or not 1 <= year <= 9999:
            raise ValueError(f"Book {i} has an invalid publication year")
        books.append((title.strip(), author.strip(), year))
    return books

def save_books(db_path, books):
    with closing(sqlite3.connect(db_path)) as db, db:
        db.execute("""CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY, title TEXT NOT NULL, author TEXT NOT NULL,
            publication_year INTEGER NOT NULL CHECK(publication_year BETWEEN 1 AND 9999),
            UNIQUE(title, author, publication_year))""")
        db.executemany("INSERT OR IGNORE INTO books (title, author, publication_year) VALUES (?, ?, ?)", books)
        return db.execute("SELECT title, author, publication_year FROM books ORDER BY id").fetchall()

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=DEFAULT_URL)
    parser.add_argument("--db", default="books.db")
    args = parser.parse_args(argv)
    try:
        rows = save_books(args.db, fetch_books(args.url))
        print("TITLE | AUTHOR | PUBLICATION YEAR")
        for title, author, year in rows:
            print(f"{title} | {author} | {year}")
        print(f"Total records: {len(rows)}")
        return 0
    except (requests.RequestException, ValueError, sqlite3.Error, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
