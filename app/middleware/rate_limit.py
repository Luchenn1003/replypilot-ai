"""Rate limiting middleware (in-memory, per client)."""
import time
from collections import defaultdict
from typing import Callable

from fastapi.responses import JSONResponse
from starlette.requests import Request
from starlette.responses import Response

# Paths that should never count against a client's quota.
EXEMPT_PATHS = {"/health", "/", "/docs", "/redoc", "/openapi.json"}


class RateLimiter:
    """Fixed-window request counter keyed by RapidAPI user, falling back to IP."""

    def __init__(self, max_requests: int = 100, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window = window_seconds
        self.requests = defaultdict(list)
        self._last_sweep = time.time()

    def _client_key(self, request: Request) -> str:
        # RapidAPI forwards the subscriber identity; use it so consumers behind
        # the shared RapidAPI egress IPs do not throttle each other.
        rapid_user = request.headers.get("x-rapidapi-user")
        if rapid_user:
            return f"rapidapi:{rapid_user}"
        return request.client.host if request.client else "unknown"

    def _sweep(self, now: float, keep_key: str) -> None:
        if now - self._last_sweep < self.window:
            return
        self._last_sweep = now
        stale = [
            key
            for key, hits in list(self.requests.items())
            if key != keep_key and (not hits or now - hits[-1] >= self.window)
        ]
        for key in stale:
            self.requests.pop(key, None)

    async def middleware(self, request: Request, call_next: Callable) -> Response:
        if request.url.path in EXEMPT_PATHS:
            return await call_next(request)

        now = time.time()
        key = self._client_key(request)
        bucket = [t for t in self.requests.get(key, []) if now - t < self.window]

        if len(bucket) >= self.max_requests:
            self.requests[key] = bucket
            return JSONResponse(
                status_code=429,
                content={"detail": "Rate limit exceeded. Please retry shortly."},
                headers={"Retry-After": str(self.window)},
            )

        bucket.append(now)
        self.requests[key] = bucket
        self._sweep(now, keep_key=key)
        return await call_next(request)
