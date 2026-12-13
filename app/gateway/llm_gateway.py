"""Single entry point for every LLM call: routing, budgets, fallback."""
import os

from app.gateway.budget_manager import BudgetManager
from app.gateway.model_router import ModelRouter


class LLMGateway:
    def __init__(self) -> None:
        self.router = ModelRouter()
        self.budget = BudgetManager()

    def _client(self, model: str):
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(model=model, google_api_key=os.getenv("GOOGLE_API_KEY"))

    def complete(self, prompt: str, task: str = "default") -> str:
        est_tokens = len(prompt) // 4
        self.budget.check(est_tokens)
        last_error = None
        for model in self.router.candidates(task):
            try:
                resp = self._client(model).invoke(prompt)
                self.budget.record(est_tokens + len(resp.content) // 4)
                return resp.content
            except Exception as exc:  # fall back to the next model
                last_error = exc
        raise RuntimeError(f"All models failed: {last_error}")
