"""AI provider interface and shared provider errors."""
from abc import ABC, abstractmethod
from typing import Optional


class AIProviderError(Exception):
    """Provider failure that maps directly to an API error response."""

    def __init__(
        self,
        detail: str,
        status_code: int = 503,
        retry_after: Optional[int] = None,
    ) -> None:
        super().__init__(detail)
        self.detail = detail
        self.status_code = status_code
        self.retry_after = retry_after


class AIProvider(ABC):
    name = "base"

    @abstractmethod
    async def classify_enquiry(self, message: str) -> dict:
        pass

    @abstractmethod
    async def draft_reply(self, message: str) -> dict:
        pass

    @abstractmethod
    async def rewrite(self, message: str) -> dict:
        pass

    @abstractmethod
    async def extract_lead(self, message: str) -> dict:
        pass

    @abstractmethod
    async def summarize(self, message: str) -> dict:
        pass

    @abstractmethod
    async def detect_language(self, message: str) -> dict:
        pass
