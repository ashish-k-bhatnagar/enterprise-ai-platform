"""Cross-encoder reranking of retrieved chunks."""
from functools import lru_cache


@lru_cache(maxsize=1)
def _cross_encoder():
    from sentence_transformers import CrossEncoder
    return CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


class Reranker:
    def rerank(self, query: str, docs: list[dict]) -> list[dict]:
        if not docs:
            return docs
        scores = _cross_encoder().predict([(query, d["text"]) for d in docs])
        return [d for _, d in sorted(zip(scores, docs), key=lambda x: x[0], reverse=True)]
