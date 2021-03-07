# Product Requirements Document (PRD)

**Project Title:** Day 012 - Local RAG Setup
**Category:** Python - AI-Assisted OS & File Automation
**Target Audience:** Researchers, Security-conscious users.

## 1. Executive Summary & Objective
The "Local RAG Setup" is a foundational project to implement Retrieval-Augmented Generation (RAG) completely locally. It allows users to query their personal documents (PDFs, TXT) without sending sensitive data to external APIs, utilizing a small local embedding model (e.g., SentenceTransformers) and a lightweight local vector store (e.g., ChromaDB or FAISS).

## 2. Core Features & Capabilities
- **Document Ingestion:** Reads a specific local directory containing `.txt` and `.pdf` files.
- **Text Chunking:** Splits large documents into overlapping chunks to preserve context.
- **Local Embeddings:** Uses a HuggingFace SentenceTransformer model (e.g., `all-MiniLM-L6-v2`) to generate embeddings locally.
- **Vector Search:** Stores and queries embeddings using a lightweight local database.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Modular architecture separating Ingestion, Embedding, and Querying.
- **Argument Parsing:** `sys.argv`.
- **Dependencies:** `sentence-transformers`, `faiss-cpu` (or `chromadb`), `PyMuPDF` (for PDFs).

### 3.1 Required Directory Structure
```text
Day_012_Local_RAG_Setup/
├── Day_012_Local_RAG_Setup_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── vector_store.py
│   └── query_engine.py
└── tests/
    ├── __init__.py
    └── test_embeddings.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Research/Data Science" style. Explains the difference between external API calls and local embeddings.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Setup repo for Local RAG`.
  - **Commit 2:** Message: `Add PyMuPDF loader and naive chunking`.
  - **Commit 3:** Message: `Integrate local sentence transformers and FAISS`.

## 5. Security & Edge Cases
- **Memory Consumption:** Loading models locally requires significant RAM. Implement batched processing for large documents to prevent OOM (Out Of Memory) errors.
- **Offline Capability:** Ensure the HuggingFace model is downloaded once and cached, so the script can run completely offline thereafter.
