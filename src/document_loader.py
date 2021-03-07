"""
Day 012 - Local RAG Setup
src/document_loader.py

Handles loading PDFs and TXT files, and chunking them into overlapping pieces.
"""

from pathlib import Path
from typing import List
import fitz  # PyMuPDF

def load_document(file_path: Path) -> str:
    """Reads a file and returns its raw text."""
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
        
    ext = file_path.suffix.lower()
    
    if ext == ".txt":
        return file_path.read_text(encoding="utf-8", errors="replace")
    elif ext == ".pdf":
        doc = fitz.open(str(file_path))
        text = ""
        for page in doc:
            text += page.get_text() + "\n"
        return text
    else:
        raise ValueError(f"Unsupported file extension: {ext}")

def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    """
    Splits text into chunks of `chunk_size` characters with `overlap` characters.
    Naive chunking for demonstration.
    """
    if not text:
        return []
        
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
        
    return chunks

def load_and_chunk_directory(dir_path: Path, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    """Loads all supported files in a directory and chunks them."""
    all_chunks = []
    for file_path in dir_path.glob("*"):
        if file_path.is_file() and file_path.suffix.lower() in [".txt", ".pdf"]:
            try:
                text = load_document(file_path)
                chunks = chunk_text(text, chunk_size, overlap)
                all_chunks.extend(chunks)
            except Exception as e:
                print(f"Failed to process {file_path.name}: {e}")
    return all_chunks
