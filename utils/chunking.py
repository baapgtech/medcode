"""
chunking.py

Text chunking utility for clinical documents
"""

from typing import List


class TextChunker:

    def __init__(self, chunk_size: int = 500, overlap: int = 50):

        self.chunk_size = chunk_size
        self.overlap = overlap

    # -----------------------------------------------------

    def chunk_text(self, text: str) -> List[str]:

        words = text.split()

        chunks = []

        start = 0

        while start < len(words):

            end = start + self.chunk_size

            chunk = words[start:end]

            chunks.append(" ".join(chunk))

            start = end - self.overlap

        return chunks


text_chunker = TextChunker()