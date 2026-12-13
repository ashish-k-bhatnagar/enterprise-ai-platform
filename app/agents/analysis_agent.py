"""Reasons over retrieved facts to compare, explain or summarise trends."""
from app.gateway.llm_gateway import LLMGateway
from app.graphrag.graph_retriever import GraphRetriever


class AnalysisAgent:
    def __init__(self) -> None:
        self.llm = LLMGateway()
        self.graph = GraphRetriever()

    def run(self, question: str, user=None) -> dict:
        facts = self.graph.search(question)
        prompt = f"Analyse step by step using these facts:\n{facts}\n\nQuestion: {question}"
        return {"answer": self.llm.complete(prompt, task="analysis"), "sources": ["knowledge-graph"]}
