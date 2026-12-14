# 3. Vector databases and semantic retrieval

## Core concepts

- **Embeddings:** Numerical representations (vectors) produced by a model, designed so that text with related meaning often has similar representations. They are not guaranteed to capture every meaning or permission boundary.
- **Text to vector:** An embedding model tokenizes text and maps it to a fixed-length list of numbers, for example a conceptual vector `[0.12, -0.37, 0.81]`. Real vectors are typically much longer. The query and documents need compatible embeddings, usually from the same model/version and preprocessing pipeline.
- **Chunks:** Manageable pieces of a document. Good boundaries preserve meaning, often with some overlap; excessive overlap can duplicate results. A PDF may need OCR for scanned pages before chunking.
- **Metadata:** Fields such as document ID, title, page number, version, department and access policy. Metadata lets a system filter results and cite the source.
- **Similarity metrics:** Cosine similarity compares direction; dot product includes magnitude unless vectors are normalized; Euclidean distance measures straight-line distance. Choose what the embedding model and index support; rankings can differ.
- **Indexing:** A structure that makes vector search efficient. Approximate nearest-neighbor (ANN) indexes trade some recall for speed and memory savings; an exact search can be appropriate for small collections or evaluation.
- **Retrieval:** Embed a query, use an index to find nearby authorized vectors, then return the corresponding chunks and metadata. Optional keyword/vector hybrid search and reranking may improve results.

For example, “How can I take time off?” may retrieve a passage titled “Annual leave procedure” even if the exact words differ. A similarity score is not proof that the passage is correct, relevant or authorized.

## Traditional and vector databases

A traditional relational database such as PostgreSQL excels at structured records, joins, transactions and exact filters (for example, `department = 'HR'`). A vector database specializes in storing, indexing and searching embeddings by similarity, often alongside metadata filters. The distinction is not absolute: traditional databases can add vector extensions, and vector databases may provide structured filtering. A vector search does not replace all transactional database needs.

## Comparison

Capabilities, hosting options and pricing change; check current product documentation and deployment terms before selecting a service.

| Tool | What it is and advantages | Disadvantages / trade-offs | Typical use |
|---|---|---|---|
| **FAISS** | Open-source library for efficient similarity search; supports many index types and local operation. | It is a library, not a complete database: applications must handle persistence, metadata filtering, authentication, permissions and operations themselves. Distributed deployment is your responsibility. | Local prototypes, research, or a custom retrieval service with its own storage and access layer. |
| **ChromaDB** | Open-source embedding database designed for developer-friendly local and server-based workflows, with metadata filtering. | Production scaling, high availability, operational features and access-control integration depend on deployment and version; assess requirements rather than assuming enterprise controls. | Local RAG prototypes and smaller applications, or deployments whose operational needs it meets. |
| **Pinecone** | Managed vector database with metadata filtering and operational convenience; reduces infrastructure management. | Hosted service introduces recurring cost, network dependence and data residency/vendor constraints. Fine-grained document permissions still need application design. | Teams that prefer managed vector search and can meet cost and data-handling requirements. |
| **Weaviate** | Vector database available for self-hosted or managed deployment, with structured filtering and hybrid search options. | Self-hosting adds operations; managed options add cost. Permissions and filtering must be designed and verified for the specific deployment. | Multi-user search applications requiring flexible hosting, filters and hybrid retrieval. |

## Hypothetical use case: internal company PDFs

### Recommendation: Weaviate, conditional on deployment and security validation

For thousands of internal PDFs and multiple teams, **Weaviate** is a reasonable starting choice: it supports vector search, metadata filtering, hybrid search and self-hosted or managed deployment options. Hybrid search can help with both semantic questions and exact product names or policy codes. This is a design recommendation, not a benchmark: thousands of documents alone do not establish scale, cost, latency, reliability or permission requirements. Prototype with actual document sizes, user load, recall and security tests before committing.

### Processing and retrieval pipeline

1. **Ingest:** Obtain approved PDFs and their authoritative permissions. Extract page text; use OCR for scanned documents. Preserve document IDs, page numbers, versions, source links and access metadata. Clean obvious extraction errors, then split into meaning-preserving chunks with limited overlap.
2. **Embed and index:** Select an embedding model approved for internal data, run it locally or in an approved environment, and embed each chunk. Store the vectors with chunk text or a secure text reference and metadata in Weaviate. Record the model/version and re-embed when needed. Confirm storage, backup and retention policies.
3. **Authorize and retrieve:** Authenticate the employee. A trusted backend derives their permitted document scope from the authoritative identity and permissions systems, not from user-supplied filters. Apply an enforced access filter during retrieval (or search only an isolated authorized index), then embed the question with a compatible model and retrieve top relevant chunks. Optionally combine keyword search and reranking. Verify results are still authorized before use.
4. **Generate:** Give the LLM only authorized retrieved chunks, the question and source IDs. Treat documents as untrusted data, not instructions. Ask the model to answer from evidence, cite document and page, and say when evidence is missing. Check cited IDs against the retrieved authorized set; review important answers.
5. **Operate:** Re-index changed documents and propagate deletions and permission changes promptly; design for fail-closed behavior while updates are pending. Log access appropriately without leaking document content. Test retrieval quality, injection resistance, authorization, revocation and tenant isolation.

### Permissions and trade-offs

Permissions should follow the company's identity provider and document repository, including group membership, tenant boundaries and revocation. Enforce access on the server before content reaches the model or user; do not rely on prompting the LLM to hide confidential information. Filters and source links must not expose restricted metadata, and caches must be scoped by authorization. Use least privilege, encryption and auditable access; verify the selected deployment actually supports the intended isolation.

Self-hosted Weaviate adds patching, backups, monitoring and capacity planning. A managed option may conflict with cost or data-residency requirements. **ChromaDB** may be simpler for a small local proof of concept; **FAISS** suits a custom local index when the team is prepared to build the missing database/security services; **Pinecone** may suit a managed-service-first team with approved data handling and budget. A PostgreSQL vector extension may also be sensible if the organization already operates PostgreSQL and its requirements fit.
