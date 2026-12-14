# Assignment 2 — AI Fundamentals

## Objective

Present a realistic fresher self-assessment, describe a practical LLM chatbot architecture, and explain vector databases using an internal-document search scenario. The documents use the provided background without claiming unverified work or expertise.

## Contents

- `01_self_assessment.md` — suggested A/B/C ratings, key concepts, examples and interview questions.
- `02_llm_chatbot_architecture.md` — component-by-component architecture, Mermaid diagram, data flow, security, a mock Python example and a RAG extension.
- `03_vector_databases.md` — embeddings, search concepts, product comparisons and a conditional recommendation for company PDFs.
- `chatbot_demo/` — a small offline command-line mock chatbot, its dependency list and instructions. It is not a real LLM.
- `diagrams/chatbot_architecture.mmd` — standalone Mermaid source matching the architecture document.

## Tools and technologies

Python 3 and its standard library run the demo. Mermaid represents the architecture. The documents discuss possible tools such as Streamlit, FastAPI, LangChain, FAISS, ChromaDB, Pinecone and Weaviate; none of these are required to run the demo. No paid APIs, credentials or model downloads are needed.

## Run the chatbot

From this folder:

```sh
cd chatbot_demo
python app.py --question "How do I request leave?"
# Or run interactively:
python app.py
```

See `chatbot_demo/README.md` for setup, Windows notes, example output and error handling. Python 3.9+ is recommended.

## Key learnings

- An LLM application needs more than a model: input handling, security, context management, output checks and monitoring matter.
- RAG retrieves relevant evidence but does not guarantee accurate or secure answers.
- Vector search finds semantically similar chunks; access control must be enforced independently in a trusted backend.
- A database recommendation depends on scale, deployment, privacy, operations, budget and evaluation.
