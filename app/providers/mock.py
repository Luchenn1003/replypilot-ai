"""Mock AI Provider for offline development/testing"""
from .base import AIProvider

class MockAIProvider(AIProvider):
    name = "mock"

    async def classify_enquiry(self, message: str) -> dict:
        return {
            "category": "General Inquiry",
            "confidence": 0.95,
            "subcategory": "Product Information",
            "tone": "Friendly"
        }

    async def draft_reply(self, message: str) -> dict:
        return {
            "reply": "Thank you for your message! We'll get back to you shortly.",
            "tokens_used": 15,
            "cost_estimate": 0.001
        }

    async def rewrite(self, message: str) -> dict:
        return {
            "rewritten": "We would like to express our gratitude for your inquiry.",
            "improvements": ["Professional tone", "Concise phrasing"],
            "original_length": len(message),
            "revised_length": 68
        }

    async def extract_lead(self, message: str) -> dict:
        return {
            "name": "John Doe",
            "email": "john.doe@example.com",
            "phone": "+1 555-123-4567",
            "company": "Acme Corp",
            "interest_level": "High"
        }

    async def summarize(self, message: str) -> dict:
        return {
            "summary": "Customer has inquiries about product features and pricing.",
            "key_points": ["Product questions", "Pricing inquiry"],
            "sentiment": "Neutral"
        }

    async def detect_language(self, message: str) -> dict:
        return {
            "language": "English",
            "confidence": 0.99,
            "iso_code": "en"
        }