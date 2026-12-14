# Assignment 1 — Python Programming

Three independent, executable example projects. See each project README for its exact API/CSV schema, commands, expected output and error behavior. The sample data is illustrative; replace it with your own or point the apps to a compatible API. The generated chart is in `project2_scores/student_averages.png`. SQLite databases are created automatically in the current working directory; none are required in advance.

## Requirements
Python 3.9+ and pip. SQLite is bundled with typical Python installations. For project 3, SQLite 3.24+ is required for UPSERT. On Windows use `python` or `py` as appropriate.

## Virtual environment
From the project directory:
```sh
python -m venv .venv
```
Activate with `source .venv/bin/activate` on macOS/Linux or `.venv\Scripts\activate` in Windows Command Prompt. Install that project's `requirements.txt` as described in its README. Project 3 has no external dependencies.

## Tests
From this root directory, after installing the dependencies in projects 1 and 2 into your active environment:
```sh
python -m pip install -r project1_books/requirements.txt -r project2_scores/requirements.txt
python -m unittest discover -s tests -v
```
Tests start the local sample APIs on ephemeral localhost ports and use temporary databases, without relying on external services. See `PERSONAL_EXPERIENCE.md` for placeholders for your own actual work and links.
