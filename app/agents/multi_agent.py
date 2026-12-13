# app/agents/multi_agent.py

import operator

from typing import Annotated, TypedDict

from langgraph.graph import StateGraph, START, END

from app.gateway.model_router import llm


class MultiAgentState(TypedDict):
    question: str

    research_results: Annotated[list[str], operator.add]
    financial_results: Annotated[list[str], operator.add]
    risk_results: Annotated[list[str], operator.add]

    final_answer: str


def research_agent(state: MultiAgentState):
    response = llm.invoke(
        f"""
        Act as a financial research agent.

        Identify information required to answer:
        {state["question"]}
        """
    )

    return {"research_results": [response.content]}


def financial_agent(state: MultiAgentState):
    response = llm.invoke(
        f"""
        Act as a financial analysis agent.

        Identify relevant financial calculations and
        comparisons for:
        {state["question"]}
        """
    )

    return {"financial_results": [response.content]}


def risk_agent(state: MultiAgentState):
    response = llm.invoke(
        f"""
        Act as a financial risk analysis agent.

        Identify potential financial risk indicators for:
        {state["question"]}
        """
    )

    return {"risk_results": [response.content]}


def synthesis_agent(state: MultiAgentState):

    prompt = f"""
    Combine the results of the following specialist agents.

    Research:
    {state["research_results"]}

    Financial analysis:
    {state["financial_results"]}

    Risk analysis:
    {state["risk_results"]}

    Generate a concise report.
    Separate verified facts from assumptions.
    """

    response = llm.invoke(prompt)

    return {"final_answer": response.content}


workflow = StateGraph(MultiAgentState)

workflow.add_node("research", research_agent)
workflow.add_node("financial", financial_agent)
workflow.add_node("risk", risk_agent)
workflow.add_node("synthesis", synthesis_agent)

workflow.add_edge(START, "research")
workflow.add_edge(START, "financial")
workflow.add_edge(START, "risk")

# Barrier: synthesis begins after all three nodes finish.
workflow.add_edge(["research", "financial", "risk"], "synthesis")

workflow.add_edge("synthesis", END)

multi_agent = workflow.compile()
