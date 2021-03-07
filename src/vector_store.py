"""
Day 012 - Local RAG Setup
src/vector_store.py

Manages FAISS index and local HuggingFace sentence transformer embeddings.
"""

import os
import faiss
import numpy as np
from typing import List, Tuple
from sentence_transformers import SentenceTransformer

class LocalVectorStore:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        print(f"Loading local embedding model ({model_name})... This may take a moment.")
        # This will download the model on first run and cache it offline for future runs
        self.model = SentenceTransformer(model_name)
        self.dimension = self.model.get_sentence_embedding_dimension()
        self.index = faiss.IndexFlatL2(self.dimension)
        self.chunks = []
        
    def add_chunks(self, chunks: List[str], batch_size: int = 32):
        """Encodes chunks in batches to prevent OOM errors, then adds to FAISS."""
        if not chunks:
            return
            
        print(f"Encoding {len(chunks)} chunks in batches of {batch_size}...")
        for i in range(0, len(chunks), batch_size):
            batch = chunks[i:i + batch_size]
            embeddings = self.model.encode(batch, convert_to_numpy=True)
            self.index.add(embeddings)
            self.chunks.extend(batch)
            
    def search(self, query: str, top_k: int = 3) -> List[Tuple[str, float]]:
        """Queries the FAISS index and returns top_k matching chunks with their distances."""
        if self.index.ntotal == 0:
            return []
            
        query_embedding = self.model.encode([query], convert_to_numpy=True)
        distances, indices = self.index.search(query_embedding, top_k)
        
        results = []
        for i, idx in enumerate(indices[0]):
            if idx < len(self.chunks) and idx != -1:
                results.append((self.chunks[idx], float(distances[0][i])))
                
        return results
