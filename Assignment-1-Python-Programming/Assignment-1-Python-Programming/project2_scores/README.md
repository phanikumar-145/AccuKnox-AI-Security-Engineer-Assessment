# Project 2 — Student scores and chart

Fetches a JSON array of students and their scores, validates it, computes arithmetic means, saves the latest snapshot in SQLite and plots the stored results with Matplotlib. A sample chart, `student_averages.png`, is included.

## Setup and run
From this directory, create/activate a virtual environment (see root README):
```sh
python -m pip install -r requirements.txt
python mock_api.py
```
Keep the server running and, in a second terminal in this directory, activate the environment and run:
```sh
python app.py
```
The server uses `127.0.0.1:8000/scores`; stop it with Ctrl+C. Options: `python app.py --url http://127.0.0.1:8000/scores --db scores.db --chart student_averages.png`. Run the two projects' mock servers separately, or start one with `--port 8001` and set its app URL accordingly.

Expected API format: `[{"name":"Asha","scores":[80,90,85]}]`. Names must be unique; each score must be a number from 0 to 100. The table is replaced transactionally on a successful fetch. A chart-writing failure can occur after the database commit. Errors return a nonzero exit status. The chart uses the noninteractive Agg backend, so no GUI is needed.

## Expected output
```
STUDENT | AVERAGE
Asha | 85.00
Meera | 95.00
Ravi | 75.00
Chart saved to: student_averages.png
```
See the included generated chart. Delete `scores.db` to reset.
