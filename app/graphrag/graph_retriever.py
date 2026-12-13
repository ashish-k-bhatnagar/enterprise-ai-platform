"""Returns facts about entities mentioned in a question (1-hop neighbourhood)."""
from app.graphrag.graph_builder import KnowledgeGraph


class GraphRetriever:
    def search(self, question: str, max_facts: int = 20) -> list[str]:
        q = question.lower()
        facts = []
        for entity, rels in KnowledgeGraph.edges.items():
            if entity in q:
                facts += [f"{entity} {r} {o}" for r, o in rels]
        return facts[:max_facts]
