"""ReplyPilot AI - FastAPI Application

AI Business Communication and Enquiry Intelligence API.
Exposed on RapidAPI via the Railway upstream URL.
"""
from fastapi import FastAPI, Depends, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from typing import Optional

from .middleware.rate_limit import RateLimiter
from .providers.mock import MockAIProvider
from .providers.base import AIProvider

app = FastAPI(
    title="ReplyPilot AI",
    version="1.0.0",
    description=(
        "AI Business Communication and Enquiry Intelligence API. "
        "Classify, reply, rewrite, extract leads, summarize conversations and detect language."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Single shared rate limiter instance (120 requests / 60 seconds per client)
rate_limiter = RateLimiter(max_requests=120, window_seconds=60)


@app.middleware("http")
async def rate_limit_middleware(request, call_next):
    return await rate_limiter.middleware(request, call_next)


# AI Provider (swap to OpenAIProvider once an OpenAI key is configured)
ai_provider: AIProvider = MockAIProvider()


class MessageRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    message: str = Field(min_length=1, max_length=5000, description="The message or text to process")


class MessageResponse(BaseModel):
    success: bool
    data: dict


def require_api_key(
    x_rapidapi_key: Optional[str] = Header(None, alias="X-RapidAPI-Key"),
    x_api_key: Optional[str] = Header(None, alias="X-API-Key"),
) -> str:
    """Accept either the RapidAPI gateway key or a direct X-API-Key header."""
    key = x_rapidapi_key or x_api_key
    if not key:
        raise HTTPException(
            status_code=401,
            detail="API key required. Subscribe on RapidAPI to receive your X-RapidAPI-Key.",
        )
    return key


@app.post("/api/v1/classify", summary="Classify Enquiry")
async def classify_enquiry(req: MessageRequest, key: str = Depends(require_api_key)):
    """Classify a customer enquiry: category, subcategory, confidence and tone."""
    result = await ai_provider.classify_enquiry(req.message)
    return MessageResponse(success=True, data=result)


@app.post("/api/v1/draft-reply", summary="Draft Reply")
async def draft_reply(req: MessageRequest, key: str = Depends(require_api_key)):
    """Generate a professional reply draft for a customer enquiry."""
    result = await ai_provider.draft_reply(req.message)
    return MessageResponse(success=True, data=result)


@app.post("/api/v1/rewrite", summary="Rewrite Text")
async def rewrite_text(req: MessageRequest, key: str = Depends(require_api_key)):
    """Rewrite text to improve clarity, tone and professionalism."""
    result = await ai_provider.rewrite(req.message)
    return MessageResponse(success=True, data=result)


@app.post("/api/v1/extract-lead", summary="Extract Lead")
async def extract_lead(req: MessageRequest, key: str = Depends(require_api_key)):
    """Extract lead details from a message."""
    result = await ai_provider.extract_lead(req.message)
    return MessageResponse(success=True, data=result)


@app.post("/api/v1/summarize", summary="Summarize Conversation")
async def summarize_conversation(req: MessageRequest, key: str = Depends(require_api_key)):
    """Summarize a customer conversation."""
    result = await ai_provider.summarize(req.message)
    return MessageResponse(success=True, data=result)


@app.post("/api/v1/detect-language", summary="Detect Language")
async def detect_language(req: MessageRequest, key: str = Depends(require_api_key)):
    """Detect the language of a message."""
    result = await ai_provider.detect_language(req.message)
    return MessageResponse(success=True, data=result)


@app.get("/health", summary="Health Check")
async def health_check():
    return {"status": "healthy", "service": "ReplyPilot AI"}


@app.get("/")
async def root():
    return {"message": "ReplyPilot AI API", "version": "1.0.0", "docs": "/docs"}
