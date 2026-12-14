# Offline mock chatbot demo

This command-line Python program illustrates query validation, prompt construction and response handling. Its deterministic mock function is **not an LLM**, has no conversation memory or RAG, and cannot answer questions about real company policy. No API key, model download or internet connection is required. It is intentionally a teaching example, not a production API.

## Setup

Requires Python 3.9 or later. From this directory, optionally create and activate a virtual environment:

```sh
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows Command Prompt instead: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

There are no third-party dependencies; the pip command is optional.

## Run

```sh
python app.py --question "How do I request leave?"
```

Expected output:

```text
Bot: I cannot see your company's leave policy. Please check the official policy or contact HR. (Mock response; no LLM was called.)
```

For interactive mode, run `python app.py`, type a question, and type `exit` or `quit` to stop. Ctrl+D (or Ctrl+Z then Enter on Windows) also exits. Empty questions and questions longer than 1,000 characters show an error; in one-shot mode they return a nonzero exit code. Interactive mode reports the error and accepts another question.
