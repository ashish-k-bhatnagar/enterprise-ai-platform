"""Simple, deterministic evaluators for routing and answer content."""


def route_accuracy(predicted: str, expected: str) -> float:
    return 1.0 if predicted == expected else 0.0


def keyword_recall(answer: str, keywords: list[str]) -> float:
    if not keywords:
        return 1.0
    a = answer.lower()
    return sum(k.lower() in a for k in keywords) / len(keywords)
