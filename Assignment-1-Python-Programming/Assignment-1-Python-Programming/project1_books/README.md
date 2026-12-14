# Project 1 — Books API to SQLite

Fetches a JSON array of books over HTTP, validates it, inserts unique records into SQLite and prints all stored records. The included mock API supplies reproducible example data; it does not require internet access after dependencies are installed.

## Setup and run
From this directory, create/activate a virtual environment (see root README), then:
```sh
python -m pip install -r requirements.txt
python mock_api.py
```
Leave the server running and open a second terminal in this directory (activate the same environment):
```sh
python app.py
```
The server runs on `127.0.0.1:8000/books`; stop it with Ctrl+C. To use another compatible API or database:
```sh
python app.py --url http://127.0.0.1:8000/books --db books.db
```
The API must return an array such as `[{"title":"The Hobbit","author":"J. R. R. Tolkien","publication_year":1937}]`. Invalid responses, HTTP failures and database errors produce a message and a nonzero exit code. Requests time out after 10 seconds. Re-running ignores identical title/author/year combinations, while preserving previously stored books. SQL uses bound parameters.

## Expected output
```
TITLE | AUTHOR | PUBLICATION YEAR
The Hobbit | J. R. R. Tolkien | 1937
Pride and Prejudice | Jane Austen | 1813
Things Fall Apart | Chinua Achebe | 1958
Total records: 3
```
This assumes a fresh database and the included sample data. Delete `books.db` to reset.
