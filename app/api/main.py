"""FastAPI entry point for the Enterprise AI Platform."""
from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel

from app.agents.orchestrator import Orchestrator
from app.security.authorization import User, get_current_user

app = FastAPI(title="Enterprise AI Platform", version="0.1.0")
orchestrator = Orchestrator()


class QueryRequest(BaseModel):
    question: str
    session_id: str = "default"


class QueryResponse(BaseModel):
    answer: str
    route: str
    sources: list[str] = []


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/query", response_model=QueryResponse)
def query(req: QueryRequest, user: User = Depends(get_current_user)) -> QueryResponse:
    try:
        result = orchestrator.run(req.question, session_id=req.session_id, user=user)
    except PermissionError as exc:
        raise HTTPException(status_code=403, detail=str(exc)) from exc
    return QueryResponse(**result)
