# 2. High-level LLM chatbot architecture

This describes building an **application around a model**, not training a foundation model from scratch. A hosted API or a local model can provide the language model. The included demo uses a deterministic mock, so it requires no model download or API key.

## Architecture

```mermaid
flowchart TD
    U[User] --> UI[User interface]
    UI --> API[Backend API and authentication]
    API --> Q[Validate and process query]
    Q --> P[Construct prompt]
    MEM[(Conversation storage)] --> P
    P --> LLM[LLM provider or local model]
    LLM --> V[Validate response]
    V --> UI
    V --> MEM
    API --> MON[Monitoring and audit logs]
    V --> MON
```

Security, authorization, timeouts and error handling apply across the flow; they are not separate optional steps at the end. The standalone diagram is in `diagrams/chatbot_architecture.mmd`.

## Components and flow

1. **User interface:** A Streamlit page, React web app, or mobile app collects the question and displays a response. Show a loading state and a clear error if the request fails.
2. **Backend/API:** A FastAPI or Flask service receives requests, authenticates the user, enforces rate limits, applies authorization and coordinates other components. Never trust a user ID or role supplied by the browser without server-side verification.
3. **User query processing:** Check that input is a nonempty string of an allowed size, normalize it where appropriate and reject invalid input. Limit sensitive content sent to third parties. Validation does not make untrusted text safe as instructions.
4. **Prompt construction:** Combine application instructions, relevant authorized conversation history and the user's question in separate roles/fields supported by the model API. Keep within a token budget. User-provided text must not override application rules.
5. **LLM integration:** Call an approved hosted API (for example Groq) or a local model served through Ollama or Hugging Face tooling. Set a timeout, output-token limit and appropriate generation parameters. Don't send secrets in prompts; use server-side secrets management when credentials are necessary.
6. **Response generation:** The LLM generates an answer based on the input. Responses can be streamed for a better user experience, but streaming complicates validation because content may be visible before the full answer is checked.
7. **Response validation:** Check output format or schema, size, safety rules and references where relevant. Treat model output as untrusted: escape it before rendering and require authorization and human approval for sensitive actions. Validation reduces risk; it does not guarantee truth or safety.
8. **Conversation memory:** Store a bounded recent history or a summary keyed to the authenticated user and conversation. Retrieve only authorized history and exclude old turns as needed for the context window. A summary can lose information, so it should not be the sole source for critical facts.
9. **Database and storage:** SQLite is convenient for a local prototype; PostgreSQL can store production conversations, users and metadata. Object storage can hold documents. Define retention/deletion rules and protect data in transit and at rest. A vector store is optional for retrieval.
10. **Monitoring and logging:** Track latency, errors, token use, cost (if relevant) and user feedback. Record security events without logging secrets or unnecessary personal information; apply access controls and retention limits to logs.
11. **Security and error handling:** Authenticate and authorize every request, rate-limit abuse, use TLS, manage secrets securely, defend against prompt injection, and sanitize displayed output. Set timeouts; retry only safe transient failures with limits and backoff. Return a helpful generic error without exposing internals. Avoid retrying a non-idempotent action without a safeguard.

**Data flow:** A user sends a question → the backend authenticates and validates it → authorized history is selected → a prompt is built → the LLM generates an answer → the backend validates the output, stores permitted history, and returns it → the UI displays it. The monitoring system records appropriate operational events.

## Example: employee leave question

An employee asks, “How do I request leave?” The backend checks the employee's identity, builds a prompt with the relevant permitted history, calls the model, checks the response and displays it. Without connected company documents, the model may not know the company's actual policy; it should say so rather than invent a policy. With RAG, it can instead use authorized, current policy excerpts.

## Small Python example: mock model

```python
def mock_llm(prompt):
    return "I am a mock chatbot; no real model was called."

question = "How do I request leave?"
if not question.strip():
    raise ValueError("Question cannot be empty")
print(mock_llm("User question: " + question))
```

The runnable `chatbot_demo/app.py` expands on this example with input validation, a simple prompt and error handling. It is deliberately rule-based and is **not** a real LLM or production service.

## Extending it to RAG

1. Extract text from approved documents, split it into chunks, generate embeddings and store vectors with document IDs, source references, versions and access metadata.
2. Authenticate the user and embed their question with the matching embedding model. Retrieve relevant chunks **only from documents they are authorized to access**.
3. Construct a prompt containing the question and retrieved text as untrusted evidence, not as instructions. Ask the model to use the evidence, cite sources and admit when evidence is insufficient.
4. Validate citations against the retrieved, authorized sources. Evaluate retrieval quality and answer quality on representative questions. RAG improves access to evidence but does not guarantee correctness or eliminate prompt injection.
