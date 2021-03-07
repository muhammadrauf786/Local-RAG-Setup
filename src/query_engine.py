"""
Day 012 - Local RAG Setup
src/query_engine.py

CLI Entry point.
"""

import sys
from pathlib import Path

from .document_loader import load_and_chunk_directory
from .vector_store import LocalVectorStore

def main():
    if len(sys.argv) < 3:
        print("Usage: python -m src <data_directory> <query>")
        print("Example: python -m src ./my_docs \"What is the main topic?\"")
        sys.exit(1)
        
    data_dir = Path(sys.argv[1])
    query = sys.argv[2]
    
    if not data_dir.exists() or not data_dir.is_dir():
        print(f"Error: Directory not found - {data_dir}")
        sys.exit(1)
        
    print(f"📂 Loading documents from {data_dir}...")
    chunks = load_and_chunk_directory(data_dir)
    
    if not chunks:
        print("❌ No text could be extracted from the directory.")
        sys.exit(1)
        
    print(f"✅ Created {len(chunks)} text chunks.")
    
    # Initialize offline vector store
    store = LocalVectorStore()
    
    # Add documents to index
    store.add_chunks(chunks)
    
    print(f"\n🔍 Searching for: '{query}'")
    results = store.search(query, top_k=3)
    
    if not results:
        print("No matches found.")
    else:
        print("\n=== TOP RESULTS ===\n")
        for i, (text, dist) in enumerate(results, 1):
            print(f"--- Result {i} (Distance: {dist:.4f}) ---")
            print(text.strip())
            print()

if __name__ == "__main__":
    main()
