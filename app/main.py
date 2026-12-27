"""ReplyPilot AI - FastAPI Application

AI Business Communication and Enquiry Intelligence API.
Exposed on RapidAPI via the Railway upstream URL.
"""
import os
import secrets
from typing import Optional

from fastapi import Depends, FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

from .middleware.rate_limit import RateLimiter
from .providers.base import AIProvider, AIProviderError
from .providers.gemini import GeminiProvider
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


def _env(name: str) -> str:
    return os.environ.get(name, "").strip()


def _env_float(name: str, default: float) -> float:
    raw = _env(name)
    if not raw:
        return default
    try:
        return float(raw)
    except ValueError:
        return default


def _build_provider() -> AIProvider:
    """Choose the AI provider from environment variables.

    * `AI_PROVIDER=mock` forces deterministic sample data.
    * `AI_PROVIDER=gemini`, or a non-empty `GEMINI_API_KEY`, uses Gemini.
    * Otherwise the mock provider is used so local dev/tests need no key.
    """
    choice = _env("AI_PROVIDER").lower()
    if choice == "mock":
        return MockAIProvider()
    gemini_key = _env("GEMINI_API_KEY")
    if choice in ("", "gemini") and gemini_key:
        return GeminiProvider(
            api_key=gemini_key,
            model=_env("GEMINI_MODEL") or "gemini-flash-lite-latest",
            enabled=_env("AI_ENABLED").lower() not in ("0", "false", "no", "off"),
            timeout=_env_float("GEMINI_TIMEOUT_SECONDS", 25.0),
            monthly_budget_usd=_env_float("AI_MONTHLY_BUDGET_USD", 1.00),
            input_cost_per_1m=_env_float("GEMINI_INPUT_COST_PER_1M", 0.0),
            output_cost_per_1m=_env_float("GEMINI_OUTPUT_COST_PER_1M", 0.0),
        )
    return MockAIProvider()


# AI provider. Gemini is enabled only when GEMINI_API_KEY is configured;
# otherwise the mock provider returns deterministic sample data.
ai_provider: AIProvider = _build_provider()


@app.exception_handler(AIProviderError)
async def ai_provider_error_handler(request: Request, exc: AIProviderError):
    """Expose provider failures as clean JSON errors (never 500 tracebacks)."""
    headers = {}
    if exc.retry_after:
        headers["Retry-After"] = str(exc.retry_after)
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail},
        headers=headers,
    )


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
    return {
        "status": "healthy",
        "service": "ReplyPilot AI",
        "provider": getattr(ai_provider, "name", "unknown"),
    }


@app.get("/", summary="API Root")
async def root():
    return {"message": "ReplyPilot AI API", "version": "1.0.0", "docs": "/docs"}
