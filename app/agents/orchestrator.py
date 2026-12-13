"""LangGraph supervisor that routes a question to the right specialist agent."""
from typing import Literal, TypedDict

from langgraph.graph import END, StateGraph

from app.agents.analysis_agent import AnalysisAgent
from app.agents.document_agent import DocumentAgent
from app.agents.research_agent import ResearchAgent
from app.agents.sql_agent import SQLAgent
from app.memory.short_term import ShortTermMemory
from app.security.authorization import authorize

Route = Literal["research", "analysis", "sql", "document"]


class AgentState(TypedDict, total=False):
    question: str
    session_id: str
    user: object
    route: Route
    answer: str
    sources: list[str]


class Orchestrator:
    def __init__(self) -> None:
        self.agents = {
            "research": ResearchAgent(),
            "analysis": AnalysisAgent(),
            "sql": SQLAgent(),
            "document": DocumentAgent(),
        }
        self.memory = ShortTermMemory()
        self.graph = self._build_graph()

    @staticmethod
    def classify(state: AgentState) -> AgentState:
        q = state["question"].lower()
        if any(w in q for w in ("how many", "total", "sum", "count", "table", "sql")):
            route: Route = "sql"
        elif any(w in q for w in ("trend", "compare", "analyse", "analyze", "why")):
            route = "analysis"
        elif any(w in q for w in ("document", "policy", "contract", "pdf")):
            route = "document"
        else:
            route = "research"
        return {**state, "route": route}

    def _node(self, name: str):
        def run(state: AgentState) -> AgentState:
            authorize(state.get("user"), name)
            out = self.agents[name].run(state["question"], user=state.get("user"))
            return {**state, **out}
        return run

    def _build_graph(self):
        g = StateGraph(AgentState)
        g.add_node("classify", self.classify)
        for name in self.agents:
            g.add_node(name, self._node(name))
            g.add_edge(name, END)
        g.set_entry_point("classify")
        g.add_conditional_edges("classify", lambda s: s["route"], {n: n for n in self.agents})
        return g.compile()

    def run(self, question: str, session_id: str = "default", user=None) -> dict:
        self.memory.add(session_id, "user", question)
        state = self.graph.invoke({"question": question, "session_id": session_id, "user": user})
        self.memory.add(session_id, "assistant", state.get("answer", ""))
        return {"answer": state.get("answer", ""), "route": state["route"], "sources": state.get("sources", [])}
