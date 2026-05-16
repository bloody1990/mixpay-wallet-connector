import json
import os
from typing import Any, Optional

import redis

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")


class Cache:
    def __init__(self) -> None:
        self._client = redis.from_url(REDIS_URL, decode_responses=True)

    def get_json(self, key: str) -> Optional[Any]:
        raw = self._client.get(key)
        return json.loads(raw) if raw else None

    def set_json(self, key: str, value: Any, ttl_seconds: int = 300) -> None:
        self._client.setex(key, ttl_seconds, json.dumps(value))

    def delete(self, key: str) -> None:
        self._client.delete(key)


cache = Cache()
