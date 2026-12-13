"""In-memory vector search (swap for pgvector / Vertex AI Vector Search in production)."""
from functools import lru_cache

import numpy as np

from app.rag.reranker import Reranker


@lru_cache(maxsize=1)
def _model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer("all-MiniLM-L6-v2")


class Retriever:
    _chunks: list[dict] = []  # shared store for the demo

    def add(self, text: str, source: str) -> None:
        vec = _model().encode(text, normalize_embeddings=True)
        Retriever._chunks.append({"text": text, "source": source, "vec": vec})

    def search(self, query: str, k: int = 5) -> list[dict]:
        if not Retriever._chunks:
            return []
        q = _model().encode(query, normalize_embeddings=True)
        scored = sorted(Retriever._chunks, key=lambda c: float(np.dot(q, c["vec"])), reverse=True)[: k * 3]
        return Reranker().rerank(query, scored)[:k]
