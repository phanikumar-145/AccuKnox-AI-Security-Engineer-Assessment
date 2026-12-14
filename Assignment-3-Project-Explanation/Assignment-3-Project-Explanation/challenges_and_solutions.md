# Challenges and Possible Solutions

The project source code and a detailed account of the owner's implementation were not available. The challenges below are realistic for this type of system, and the solutions are **possible approaches**, not claims that these issues were encountered or solved in the existing project. Verify what actually applies before presenting it as personal experience.

## 1. Extracting text from PDFs

**Challenge:** Some PDFs have complex layouts, tables or scanned images; extracted text can be missing or out of order.

**Possible approach:** Check that PyPDFLoader returns usable text and preserve page metadata. For image-only pages, consider a separate OCR step; review extraction quality on representative files. Provide an understandable error when no text is extracted.

## 2. Selecting chunk sizes

**Challenge:** Small chunks may lose context; large chunks can include unrelated material and use more model context.

**Possible approach:** Try a text splitter with controlled chunk size and overlap, then evaluate retrieval using questions whose answers are known. Preserve meaningful boundaries where practical. The best settings depend on document content and embedding model limits.

## 3. Generating useful embeddings

**Challenge:** A model may not represent specialized terminology well, or long input may be truncated according to the model's limits.

**Possible approach:** Choose an embedding model suitable for the language and content, respect its input limits, and use compatible document and query embeddings. Evaluate on representative document questions before changing the model.

## 4. Retrieving relevant information

**Challenge:** The closest vectors may not contain the answer, and exact identifiers may be poorly represented by semantic similarity alone.

**Possible approach:** Test different top-k values and evaluate retrieved passages against known relevant examples. Consider keyword/vector hybrid search or reranking when needed; check the index configuration and distance metric. These are options, not verified project features.

## 5. Reducing incorrect or unsupported answers

**Challenge:** The model can produce a plausible answer not supported by the retrieved text, even when relevant context is supplied. Retrieved documents can also contain malicious instructions.

**Possible approach:** Instruct the model to use the provided context and acknowledge insufficient evidence. Where implemented, cite source pages and check citations against retrieved text. Treat document content as untrusted data, test prompt-injection cases, and verify critical answers manually. None of these steps guarantees correctness or complete safety.

## 6. API errors and missing documents

**Challenge:** A user may ask a question before uploading a document; uploads or extraction may fail; the API may time out, reject a request or hit a rate limit.

**Possible approach:** Validate file and extracted text before retrieval, check API configuration without displaying secrets, set timeouts, and show a clear user-facing error. Retry only appropriate transient failures with bounded backoff. Keep API keys out of source code and logs. Confirm which checks actually exist in the project.
