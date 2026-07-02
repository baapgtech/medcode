"""
vector_retriever.py

Vector Retriever for Medical Coding RAG

Responsibilities:
------------------
1. Embed ICD/CPT guideline text
2. Store embeddings in FAISS index
3. Retrieve similar chunks
4. Support Hybrid GraphRAG
"""

from typing import List, Dict, Any

import numpy as np
import faiss

from models.embeddings import EmbeddingModel


class VectorRetriever:

    def __init__(self):

        self.embedder = EmbeddingModel()

        self.dimension = self.embedder.dimension

        self.index = faiss.IndexFlatL2(self.dimension)

        self.text_chunks = []

    # -----------------------------------------------------

    def add_documents(self, documents: List[str]):

        """
        Add guideline documents into vector store
        """

        embeddings = []

        for doc in documents:

            vec = self.embedder.embed(doc)

            embeddings.append(vec)

            self.text_chunks.append(doc)

        embeddings = np.array(embeddings).astype("float32")

        self.index.add(embeddings)

    # -----------------------------------------------------

    def retrieve(
        self,
        query: str,
        top_k: int = 5
    ) -> List[Dict[str, Any]]:

        """
        Retrieve top-k similar guideline chunks
        """

        query_vec = self.embedder.embed(query)

        query_vec = np.array([query_vec]).astype("float32")

        distances, indices = self.index.search(
            query_vec,
            top_k
        )

        results = []

        for i, idx in enumerate(indices[0]):

            if idx < len(self.text_chunks):

                results.append({

                    "text": self.text_chunks[idx],

                    "score": float(distances[0][i])

                })

        return results

    # -----------------------------------------------------

    def clear(self):

        self.index = faiss.IndexFlatL2(self.dimension)

        self.text_chunks = []

    # -----------------------------------------------------

    def size(self):

        return len(self.text_chunks)


# =========================================================
# Example Usage
# =========================================================

if __name__ == "__main__":

    retriever = VectorRetriever()

    sample_docs = [

        "ICD-10 code I21.9 is used for Acute Myocardial Infarction.",

        "CPT 92928 refers to PCI with stent placement.",

        "Hypertension is coded as I10 in ICD-10-CM.",

        "Troponin elevation indicates myocardial injury."

    ]

    retriever.add_documents(sample_docs)

    query = "heart attack coding and PCI procedure"

    results = retriever.retrieve(query)

    print("=" * 60)
    print("VECTOR RETRIEVAL RESULTS")
    print("=" * 60)

    for r in results:

        print("\nTEXT:", r["text"])
        print("SCORE:", r["score"])