# Local RAG Setup

Ask questions about your own documents — fully offline, no data leaves your machine.

## What it does

- Implements Retrieval-Augmented Generation (RAG) completely locally, so you can query your personal documents (PDFs, TXT) without sending sensitive data to external APIs
- Uses a small local embedding model and a lightweight local vector store

## Features

- **Document ingestion:** Reads a local directory of `.txt` and `.pdf` files
- **Text chunking:** Splits large documents into overlapping chunks to preserve context
- **Local embeddings:** A HuggingFace SentenceTransformer model (e.g. `all-MiniLM-L6-v2`) generates embeddings on your machine
- **Vector search:** Stores and queries embeddings with a lightweight local database (ChromaDB or FAISS)

## Tech Stack

- Python 3.9+
- `sys.argv` for command-line arguments
- `sentence-transformers`, `faiss-cpu` (or `chromadb`), `PyMuPDF` (for PDFs)

## Usage

1. Install dependencies: `pip install -r requirements.txt`
2. Point the setup at a folder of your documents — they are ingested, chunked, and embedded locally
3. Ask questions from the terminal and get answers grounded in your own files

## License

MIT — see the LICENSE file.
