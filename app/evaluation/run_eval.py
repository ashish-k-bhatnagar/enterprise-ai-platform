"""Runs the golden dataset and prints scores. Usage: python -m app.evaluation.run_eval [--routing-only]"""
import json
import sys
from pathlib import Path

from app.agents.orchestrator import Orchestrator
from app.evaluation.evaluators import keyword_recall, route_accuracy

DATASET = Path(__file__).with_name("golden_dataset.jsonl")


def main(routing_only: bool = False) -> None:
    rows = [json.loads(line) for line in DATASET.read_text().splitlines() if line.strip()]
    route_scores, kw_scores = [], []
    for row in rows:
        route = Orchestrator.classify({"question": row["question"]})["route"]
        route_scores.append(route_accuracy(route, row["expected_route"]))
        if not routing_only:
            answer = Orchestrator().run(row["question"])["answer"]
            kw_scores.append(keyword_recall(answer, row["expected_keywords"]))
    print(f"Routing accuracy: {sum(route_scores) / len(rows):.0%}")
    if kw_scores:
        print(f"Keyword recall:   {sum(kw_scores) / len(kw_scores):.0%}")


if __name__ == "__main__":
    main(routing_only="--routing-only" in sys.argv)
