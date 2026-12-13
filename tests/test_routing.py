from app.agents.orchestrator import Orchestrator


def test_routes():
    assert Orchestrator.classify({"question": "How many clients?"})["route"] == "sql"
    assert Orchestrator.classify({"question": "Compare Q1 and Q2"})["route"] == "analysis"
