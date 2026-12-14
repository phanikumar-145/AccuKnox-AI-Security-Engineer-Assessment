"""Fetch student scores, store averages in SQLite and generate a bar chart."""
import argparse
from contextlib import closing
import math
import sqlite3
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import requests

DEFAULT_URL = "http://127.0.0.1:8000/scores"

def fetch_averages(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, list) or not data:
        raise ValueError("API response must be a non-empty array of students")
    rows, names = [], set()
    for i, student in enumerate(data, 1):
        if not isinstance(student, dict):
            raise ValueError(f"Student {i} must be an object")
        name, scores = student.get("name"), student.get("scores")
        if not isinstance(name, str) or not name.strip():
            raise ValueError(f"Student {i} needs a name")
        name = name.strip()
        if name in names:
            raise ValueError(f"Duplicate student name: {name}")
        if not isinstance(scores, list) or not scores or any(type(s) not in (int, float) or not math.isfinite(s) or not 0 <= s <= 100 for s in scores):
            raise ValueError(f"Student {name} needs numeric scores between 0 and 100")
        names.add(name)
        rows.append((name, sum(scores) / len(scores)))
    return rows

def save_averages(db_path, rows):
    # This table is a snapshot of the latest successful fetch.
    with closing(sqlite3.connect(db_path)) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS student_averages (name TEXT PRIMARY KEY, average REAL NOT NULL CHECK(average BETWEEN 0 AND 100))")
        db.execute("DELETE FROM student_averages")
        db.executemany("INSERT INTO student_averages (name, average) VALUES (?, ?)", rows)
        return db.execute("SELECT name, average FROM student_averages ORDER BY name").fetchall()

def make_chart(rows, output):
    fig, ax = plt.subplots(figsize=(8, 5))
    try:
        bars = ax.bar([r[0] for r in rows], [r[1] for r in rows], color="#4472c4")
        ax.bar_label(bars, fmt="%.2f", padding=3)
        ax.set(title="Average Student Scores", ylabel="Average score", xlabel="Student", ylim=(0, 110))
        fig.tight_layout()
        fig.savefig(output, dpi=150)
    finally:
        plt.close(fig)

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=DEFAULT_URL)
    parser.add_argument("--db", default="scores.db")
    parser.add_argument("--chart", default="student_averages.png")
    args = parser.parse_args(argv)
    try:
        rows = save_averages(args.db, fetch_averages(args.url))
        make_chart(rows, args.chart)
        print("STUDENT | AVERAGE")
        for name, average in rows:
            print(f"{name} | {average:.2f}")
        print(f"Chart saved to: {args.chart}")
        return 0
    except (requests.RequestException, ValueError, sqlite3.Error, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
