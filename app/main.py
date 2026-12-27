"""ReplyPilot AI - FastAPI Application

AI Business Communication and Enquiry Intelligence API.
Exposed on RapidAPI via the Railway upstream URL.
"""
import os
import secrets
from typing import Optional

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field

from .middleware.rate_limit import RateLimiter
from .providers.base import AIProvider
from .providers.mock import MockAIProvider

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
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Single shared rate limiter instance (120 requests / 60 seconds per client).
rate_limiter = RateLimiter(max_requests=120, window_seconds=60)


@app.middleware("http")
async def rate_limit_middleware(request, call_next):
    return await rate_limiter.middleware(request, call_next)


# AI provider. The mock provider returns deterministic sample data and is the
# default until the owner approves an LLM budget/API key and a real provider
# implementation is wired in.
ai_provider: AIProvider = MockAIProvider()


class MessageRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    message: str = Field(
        min_length=1,
        max_length=5000,
        description="The customer message or text to process (1-5000 characters).",
    )


class MessageResponse(BaseModel):
    success: bool
    data: dict


def _env(name: str) -> str:
    return os.environ.get(name, "").strip()


def _safe_equals(provided: str, expected: str) -> bool:
    """Constant-time string comparison that tolerates non-ASCII headers."""
    return secrets.compare_digest(provided.encode("utf-8"), expected.encode("utf-8"))


def require_api_key(
    x_rapidapi_proxy_secret: Optional[str] = Header(None, alias="X-RapidAPI-Proxy-Secret"),
    x_api_key: Optional[str] = Header(None, alias="X-API-Key"),
) -> str:
    """Authorize a request.

    * Calls proxied by RapidAPI carry the per-API `X-RapidAPI-Proxy-Secret`
      header. RapidAPI validates the subscriber's `X-RapidAPI-Key` at the
      gateway and adds the proxy secret on the way to this upstream.
    * Direct calls to the Railway URL must send `X-API-Key` matching the
      `APP_API_KEY` environment variable (intended for owner testing only).
    """
    proxy_secret = _env("RAPIDAPI_PROXY_SECRET")
    app_key = _env("APP_API_KEY")

    if proxy_secret and x_rapidapi_proxy_secret and _safe_equals(
        x_rapidapi_proxy_secret, proxy_secret
    ):
        return "rapidapi"
    if app_key and x_api_key and _safe_equals(x_api_key, app_key):
        return "direct"

    if not proxy_secret and not app_key:
        # Fail closed rather than leaving the API open when misconfigured.
        raise HTTPException(
            status_code=503,
            detail="API authentication is not configured on the server.",
        )
    raise HTTPException(
        status_code=401,
        detail=(
            "Invalid or missing API credentials. Subscribe on RapidAPI and send "
            "X-RapidAPI-Key, or send a valid X-API-Key for direct access."
        ),
    )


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


@app.get("/", summary="API Root")
async def root():
    return {"message": "ReplyPilot AI API", "version": "1.0.0", "docs": "/docs"}
