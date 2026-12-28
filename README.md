# Local RAG Setup: Private Document Retrieval, Honest Limits

A compact Python sketch: read text and PDF files from one folder, cut 500-character chunks with 50 overlap, embed them in batches of 32 with a local SentenceTransformer model, store vectors in an in-memory FAISS index, and print the three nearest chunks for one terminal query. Documents stay local after the embedding model is downloaded. Read the limits before trusting it with real research.

Write-up with honest limits: https://muhammadrauf.com/local-rag-setup-private-documents-python/

## Honest scope

- Credit: local embeddings after model download, batched encoding, folder and empty-corpus checks, one bad PDF does not lose the whole corpus, verified.
- Retrieval only: no generation model, no generated answer, no citations, verified by reading every module. It prints three raw chunks with distances.
- The printed package run command cannot start it, verified: there is no main module in the package. Use the module command below. Only the second argument is the query, extra unquoted words are ignored.
- Top level only: subfolders ignored, Markdown and other formats silently skipped, scanned PDFs contribute nothing without OCR, failed files are printed but never summarised, verified in stubbed execution.
- Provenance is discarded: chunks carry no filename, path, page, heading or position, so a result cannot be located in its source.
- Chunking is fixed characters: words and sentences split, verified. Overlap at or above chunk size hangs, zero or negative chunk size hangs, negative overlap leaves gaps, all verified with timed runs.
- Not fully offline on first run: the embedding model downloads from Hugging Face, no local-files-only flag, no pinned revision, no cache documentation.
- The index vanishes: in-memory FAISS only, no save, load, update or delete, every question reloads the model and re-embeds every document.
- Batch size zero crashes and negative batch size silently indexes nothing, both verified. Duplicate chunks are stored twice, verified.
- Search always returns up to three chunks, even for irrelevant or empty queries, verified. No relevance threshold, reranking, hybrid search or deduplication.
- Licence was empty, README promised answers and full offline use that the code does not deliver.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Local-RAG-Setup.git
cd Local-RAG-Setup
pip install -r requirements.txt
python -m src.query_engine ./my_docs "What is the main topic?"
```

First run downloads the embedding model and needs network access. Test on invented documents first.

## Testing

Checked 28 December 2026. All four Python files compile. Stubbed execution verified chunk arithmetic, word splitting, overlap tails, top-level-only loading, bad PDF skip, invalid-byte replacement, byte-order mark survival, parameter hangs, irrelevant and empty query results, batch failures and duplicate additions. Printed package command failure verified. Existing test suite not run, pytest, PyMuPDF, FAISS and sentence-transformers not installed, the one committed test only checks chunk arithmetic. No model downloaded, no private documents touched.

## Build order

1. Fix run command and argument parsing, repeated questions in one session.
2. Persist index and chunk metadata, incremental updates and deletions.
3. Provenance on every chunk and every result.
4. Validate chunk, overlap, batch and top-k parameters.
5. Structure-aware chunking, subfolders, more formats, OCR warning, file count summary.
6. Pinned model, local-only mode, cache documentation.
7. Relevance threshold, no-match path, retrieval evaluation.
8. Generation only with citations and refusal on weak evidence.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
