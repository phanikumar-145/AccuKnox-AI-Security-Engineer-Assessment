# Project 3 — CSV users to SQLite

Validates a UTF-8 CSV, upserts users by ID using parameterized SQL, and prints all stored users. SQLite enforces unique emails case-insensitively. Email validation is a basic format check, not proof an address exists.

## Setup and run
From this directory, optionally create/activate a virtual environment (see root README):
```sh
python -m pip install -r requirements.txt
python app.py
```
Or specify paths: `python app.py --csv sample_users.csv --db users.db`. CSV must have exactly the columns `id,name,email` (any order), with a positive 64-bit integer ID, a nonempty name, and a basic valid email. IDs and case-insensitive emails must be unique within the CSV. Validation completes before database writes. If a database constraint fails, the transaction rolls back and the command exits nonzero. Re-importing an ID updates its name and email. Existing users not present in the CSV are retained. Delete `users.db` to reset.

## Expected output
```
ID | NAME | EMAIL
1 | Asha Rao | asha@example.com
2 | Ravi Kumar | ravi@example.com
3 | Meera Shah | meera@example.com
Total records: 3
```
This assumes a fresh database and the included CSV.
