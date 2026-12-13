"""Per-session conversation buffer (Redis if REDIS_URL is set, else in-memory)."""
import json
import os
from collections import defaultdict


class ShortTermMemory:
    def __init__(self, max_turns: int = 20) -> None:
        self.max_turns = max_turns
        self._local = defaultdict(list)
        url = os.getenv("REDIS_URL")
        self._redis = None
        if url:
            import redis
            self._redis = redis.from_url(url)

    def add(self, session_id: str, role: str, content: str) -> None:
        msg = {"role": role, "content": content}
        if self._redis:
            key = f"stm:{session_id}"
            self._redis.rpush(key, json.dumps(msg))
            self._redis.ltrim(key, -self.max_turns, -1)
        else:
            self._local[session_id] = (self._local[session_id] + [msg])[-self.max_turns:]

    def get(self, session_id: str) -> list[dict]:
        if self._redis:
            return [json.loads(m) for m in self._redis.lrange(f"stm:{session_id}", 0, -1)]
        return self._local[session_id]
