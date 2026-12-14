# Project Overview: Document Q&A — RAG System

## What the project does

This project lets a user upload a PDF and ask questions about its contents. It uses retrieval-augmented generation (RAG): relevant parts of the document are retrieved and supplied to a language model, which generates an answer using that context. The intended result is a more document-focused answer than asking a model without the document. The answer may still be incomplete or incorrect and should be checked against the original document.

## Why build it and what problem it solves

Long PDFs can take time to read or search, especially when a user does not know the exact keywords. The project explores a simpler way to find relevant information by asking a natural-language question. It is useful for navigating documents, but it is not a guarantee that every answer is supported or suitable for high-stakes decisions.

## Technologies

- **Python:** application and processing logic.
- **Streamlit:** PDF upload, question input and answer display.
- **LangChain:** tools for coordinating parts of the document-processing and retrieval workflow.
- **PyPDFLoader:** extracts text and document metadata from PDF pages where text is available.
- **Hugging Face Sentence Transformers:** embedding models that convert text into numerical vectors.
- **FAISS:** a similarity-search library used as a vector index for finding relevant document chunks. FAISS is not by itself a complete database service.
- **Groq LLM API:** provides access to a language model that generates an answer from the question and retrieved context.

## Complete workflow

The user uploads a PDF in Streamlit. The application extracts text, splits it into manageable chunks, creates embeddings for those chunks, and adds them to a FAISS index. When the user asks a question, the application embeds the question and searches the index for similar chunks. It sends the question and selected context to a model through the Groq API, then shows the response in Streamlit. See `project_architecture.md` for the stages and diagram.

## My contribution and implementation details

The project owner described practical experience with this technology stack, but the project source was not available for inspection. Do not assume a particular component was personally implemented, or that all proposed safeguards exist. Complete the following with your actual contribution after reviewing the code:

- **My role and work:** [DESCRIBE THE COMPONENTS YOU PERSONALLY BUILT OR MODIFIED]
- **Implementation details:** [ADD THE ACTUAL EMBEDDING MODEL, CHUNKING METHOD, RETRIEVAL SETTINGS AND PROMPT APPROACH IF KNOWN]
- **Actual project link:** [INSERT YOUR ACTUAL PROJECT OR GITHUB LINK]

The project purpose and high-level workflow follow the supplied description. Specific settings, features, deployment and results are not independently verified.
