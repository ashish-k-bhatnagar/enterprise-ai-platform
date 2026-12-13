"""Answers open questions with RAG over the document store."""
from app.gateway.llm_gateway import LLMGateway
from app.rag.retrieval import Retriever


class ResearchAgent:
    def __init__(self) -> None:
        self.llm = LLMGateway()
        self.retriever = Retriever()

    def run(self, question: str, user=None) -> dict:
        docs = self.retriever.search(question, k=5)
        context = "\n\n".join(d["text"] for d in docs)
        prompt = f"Answer using only the context. Cite sources.\n\nContext:\n{context}\n\nQuestion: {question}"
        return {"answer": self.llm.complete(prompt, task="research"), "sources": [d["source"] for d in docs]}
