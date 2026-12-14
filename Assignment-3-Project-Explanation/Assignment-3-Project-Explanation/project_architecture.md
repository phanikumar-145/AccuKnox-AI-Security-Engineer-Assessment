# Project Architecture

The diagram shows the workflow described for the project. The source code was not available, so confirm the exact components, data flow and settings against the actual implementation. The diagram is conceptual; it does not imply features such as OCR, persistence, citations or access control.

## Architecture diagram

```mermaid
flowchart TD
    U[User] --> UP[Upload PDF in Streamlit]
    UP --> LOAD[Extract PDF text with PyPDFLoader]
    LOAD --> SPLIT[Split text into chunks]
    SPLIT --> EMB[Generate chunk embeddings]
    EMB --> IDX[(FAISS vector index)]
    U --> Q[Enter question in Streamlit]
    Q --> QE[Generate question embedding]
    QE --> SEARCH[Search for similar chunks]
    IDX --> SEARCH
    SEARCH --> PROMPT[Combine retrieved context and question]
    Q --> PROMPT
    PROMPT --> LLM[Generate answer using Groq LLM API]
    LLM --> SHOW[Display answer in Streamlit]
    SHOW --> U
```

The same diagram is available in `diagrams/rag_architecture.mmd`.

## Stages

1. **Upload PDF:** The user selects a PDF through the Streamlit interface. The application receives the file for processing.
2. **Extract text:** PyPDFLoader reads the PDF and extracts text from pages containing machine-readable text. A scanned image-only PDF may need OCR, which is not implied by PyPDFLoader alone.
3. **Split into chunks:** The extracted text is divided into smaller passages to make retrieval more targeted and fit within model context limits. The exact splitting method, chunk size and overlap need verification.
4. **Generate document embeddings:** A Hugging Face Sentence Transformers embedding model converts each chunk into a numerical vector that represents its text for similarity search.
5. **Build the FAISS index:** The chunk vectors are indexed in FAISS, with a way to map search results back to the corresponding text. FAISS is a similarity-search library; it does not automatically provide a full database, security or persistent storage.
6. **Ask a question:** The user enters a question in Streamlit.
7. **Embed the question:** The question is converted to a vector using a compatible embedding model, generally the same model family and preprocessing used for the document chunks.
8. **Retrieve relevant chunks:** FAISS searches for vectors close to the question vector according to the configured index and similarity metric. These chunks are candidates, not guaranteed correct evidence.
9. **Construct LLM input:** The application combines the user's question with retrieved document text and sends the input through the Groq LLM API. The actual prompt and number of chunks require code verification.
10. **Generate an answer:** The Groq-served LLM generates a response conditioned on the input. It may misread the context or add unsupported claims, so retrieval does not guarantee correctness.
11. **Display the answer:** Streamlit shows the returned response to the user. Users should verify important details against the document.

## Practical boundaries

LangChain may coordinate loading, splitting, retrieval or prompting; its exact role and integration versions need confirmation from the actual code. The selected context sent to Groq leaves the local process, so sensitive documents should only be processed if the application's data-handling policy permits it. See `challenges_and_solutions.md` for possible safeguards, not claims that they are implemented.
