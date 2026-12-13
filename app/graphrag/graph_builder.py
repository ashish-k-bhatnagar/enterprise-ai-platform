"""Builds a simple entity-relation graph from (subject, relation, object) triples."""
from collections import defaultdict


class KnowledgeGraph:
    edges: dict[str, list[tuple[str, str]]] = defaultdict(list)

    @classmethod
    def add_triple(cls, subject: str, relation: str, obj: str) -> None:
        cls.edges[subject.lower()].append((relation, obj))
        cls.edges[obj.lower()].append((f"inverse:{relation}", subject))


def build_from_triples(triples: list[tuple[str, str, str]]) -> int:
    for s, r, o in triples:
        KnowledgeGraph.add_triple(s, r, o)
    return len(triples)
