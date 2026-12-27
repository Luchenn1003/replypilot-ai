"""AI Provider Abstract Base Class"""
from abc import ABC, abstractmethod

class AIProvider(ABC):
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
