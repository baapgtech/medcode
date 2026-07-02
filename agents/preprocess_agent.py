"""
preprocess_agent.py

Medical Coding GraphRAG (Improved)

Fixes:
- safer input validation
- robust chunking
- better debugging metadata
- safer overlap logic
"""

import re
from typing import Dict, Any, List

from config.settings import settings


class PreprocessAgent:

    def __init__(
        self,
        chunk_size=settings.CHUNK_SIZE,
        chunk_overlap=settings.CHUNK_OVERLAP
    ):

        self.chunk_size = chunk_size
        self.chunk_overlap = min(chunk_overlap, chunk_size - 1)

    # =====================================================
    # CLEAN TEXT
    # =====================================================

    def clean_text(self, text: str) -> str:

        if not text:
            return ""

        text = text.replace("\r\n", "\n").replace("\r", "\n")

        text = re.sub(r"[ \t]+", " ", text)

        text = re.sub(r"\n{2,}", "\n\n", text)

        return text.strip()

    # =====================================================
    # CHUNKING
    # =====================================================

    def split_chunks(self, text: str) -> List[str]:

        if not text:
            return []

        chunks = []
        start = 0
        step = max(1, self.chunk_size - self.chunk_overlap)

        while start < len(text):

            end = start + self.chunk_size
            chunk = text[start:end].strip()

            if chunk:
                chunks.append(chunk)

            start += step

        return chunks

    # =====================================================
    # MAIN NODE
    # =====================================================

    def __call__(self, state: Dict[str, Any]) -> Dict[str, Any]:

        document = state.get("raw_document", "")

        if not document or not document.strip():
            raise ValueError(
                "raw_document is missing or empty in GraphState."
            )

        cleaned_document = self.clean_text(document)
        chunks = self.split_chunks(cleaned_document)

        # -----------------------------
        # Update state
        # -----------------------------
        state["cleaned_document"] = cleaned_document
        state["chunks"] = chunks

        # -----------------------------
        # Debug metadata (VERY USEFUL)
        # -----------------------------
        state["preprocess_stats"] = {
            "raw_length": len(document),
            "cleaned_length": len(cleaned_document),
            "chunk_count": len(chunks)
        }

        state["current_agent"] = "preprocess"
        state["completed_agents"] = state.get("completed_agents", []) + ["preprocess"]

        # -----------------------------
        # Logging
        # -----------------------------
        print()
        print("=" * 60)
        print("Preprocess Agent")
        print("=" * 60)

        print("Raw Characters    :", len(document))
        print("Clean Characters  :", len(cleaned_document))
        print("Chunks            :", len(chunks))

        return state


preprocess_agent = PreprocessAgent()