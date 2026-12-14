"""Validate users from a CSV file, upsert them into SQLite, and display records."""
import argparse
from contextlib import closing
import csv
import re
import sqlite3
import sys

EMAIL = re.compile(r"^[^\s@,]+@[^\s@,.]+(?:\.[^\s@,.]+)+$")

def read_users(path):
    users, ids, emails = [], set(), set()
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None or len(reader.fieldnames) != 3 or set(reader.fieldnames) != {"id", "name", "email"}:
            raise ValueError("CSV header must contain exactly id,name,email")
        for line, row in enumerate(reader, 2):
            if None in row or any(v is None for v in row.values()):
                raise ValueError(f"Line {line}: incorrect number of fields")
            raw_id, name, email = row["id"].strip(), row["name"].strip(), row["email"].strip()
            if not raw_id.isascii() or not raw_id.isdigit() or not 1 <= int(raw_id) <= 9223372036854775807:
                raise ValueError(f"Line {line}: ID must be a positive 64-bit integer")
            user_id = int(raw_id)
            if not name:
                raise ValueError(f"Line {line}: name must not be empty")
            if not EMAIL.fullmatch(email):
                raise ValueError(f"Line {line}: invalid email address")
            if user_id in ids or email.lower() in emails:
                raise ValueError(f"Line {line}: duplicate ID or email in CSV")
            ids.add(user_id)
            emails.add(email.lower())
            users.append((user_id, name, email))
    return users

def save_users(db_path, users):
    with closing(sqlite3.connect(db_path)) as db, db:
        db.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY CHECK(id > 0), name TEXT NOT NULL,
            email TEXT NOT NULL COLLATE NOCASE UNIQUE)""")
        db.executemany("""INSERT INTO users (id, name, email) VALUES (?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET name=excluded.name, email=excluded.email""", users)
        return db.execute("SELECT id, name, email FROM users ORDER BY id").fetchall()

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", default="sample_users.csv")
    parser.add_argument("--db", default="users.db")
    args = parser.parse_args(argv)
    try:
        rows = save_users(args.db, read_users(args.csv))
        print("ID | NAME | EMAIL")
        for user_id, name, email in rows:
            print(f"{user_id} | {name} | {email}")
        print(f"Total records: {len(rows)}")
        return 0
    except (OSError, UnicodeError, csv.Error, ValueError, sqlite3.Error) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
