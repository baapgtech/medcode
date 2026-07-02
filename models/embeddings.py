"""
embeddings.py

Simple embedding model for POC
(Default: TF-IDF based fallback OR sentence-transformer if available)
"""

import numpy as np

try:
    from sentence_transformers import SentenceTransformer
except Exception:
    SentenceTransformer = None


class EmbeddingModel:

    def __init__(self):

        self.model_name = "all-MiniLM-L6-v2"

        if SentenceTransformer:

            self.model = SentenceTransformer(self.model_name)

            self.dimension = self.model.get_sentence_embedding_dimension()

        else:

            self.model = None

            self.dimension = 384  # fallback assumption

    # -----------------------------------------------------

    def embed(self, text: str):

        if self.model:

            return self.model.encode(text).tolist()

        # fallback deterministic embedding (POC only)
        import hashlib

        h = hashlib.md5(text.encode()).hexdigest()

        vec = []

        for i in range(0, 32, 2):
            vec.append(int(h[i:i+2], 16) / 255)

        # pad to fixed size
        while len(vec) < self.dimension:
            vec.append(0.0)

        return vec[:self.dimension]