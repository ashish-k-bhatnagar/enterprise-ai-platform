"""Extracts and summarises content from documents (Document AI / plain text)."""
from app.gateway.llm_gateway import LLMGateway
from app.rag.retrieval import Retriever


class DocumentAgent:
    def __init__(self) -> None:
        self.llm = LLMGateway()
        self.retriever = Retriever()

    def run(self, question: str, user=None) -> dict:
        docs = self.retriever.search(question, k=3)
        text = "\n\n".join(d["text"] for d in docs)
        return {"answer": self.llm.complete(f"From these documents, answer: {question}\n\n{text}", task="document"),
                "sources": [d["source"] for d in docs]}
