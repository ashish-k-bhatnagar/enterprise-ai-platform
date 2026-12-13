"""Tracks token spend and blocks calls over the daily budget."""
import os
import threading


class BudgetManager:
    def __init__(self, daily_tokens: int | None = None) -> None:
        self.limit = daily_tokens or int(os.getenv("DAILY_TOKEN_BUDGET", "1000000"))
        self.used = 0
        self._lock = threading.Lock()

    def check(self, tokens: int) -> None:
        if self.used + tokens > self.limit:
            raise RuntimeError("Daily token budget exceeded")

    def record(self, tokens: int) -> None:
        with self._lock:
            self.used += tokens
