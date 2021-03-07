import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from document_loader import chunk_text

def test_chunk_text():
    text = "A" * 100
    chunks = chunk_text(text, chunk_size=30, overlap=10)
    
    # 0-30, 20-50, 40-70, 60-90, 80-110 (100) -> 5 chunks
    assert len(chunks) == 5
    assert len(chunks[0]) == 30
    assert len(chunks[-1]) == 20
