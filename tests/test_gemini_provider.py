"""Tests for the Gemini provider and provider error mapping."""
import json

import httpx
import pytest
from fastapi.testclient import TestClient

import app.main as main_module
from app.main import _build_provider, app, rate_limiter
from app.providers.base import AIProviderError
from app.providers.gemini import GeminiProvider
from app.providers.mock import MockAIProvider

PROXY_SECRET = "test-proxy-secret"


@pytest.fixture(autouse=True)
def _env(monkeypatch):
    monkeypatch.setenv("RAPIDAPI_PROXY_SECRET", PROXY_SECRET)
    monkeypatch.setenv("APP_API_KEY", "test-app-key")
    rate_limiter.requests.clear()
    yield
    rate_limiter.requests.clear()


def _gemini_response(text: str, status: int = 200, prompt_tokens: int = 40, output_tokens: int = 20):
    if status != 200:
        return httpx.Response(status, json={"error": {"message": "nope"}})
    return httpx.Response(
        status,
        json={
            "candidates": [{"content": {"parts": [{"text": text}]}, "finishReason": "STOP"}],
            "usageMetadata": {
                "promptTokenCount": prompt_tokens,
                "candidatesTokenCount": output_tokens,
                "totalTokenCount": prompt_tokens + output_tokens,
            },
        },
    )


def _provider(handler, **kwargs):
    return GeminiProvider(
        api_key="test-gemini-key",
        model="gemini-flash-lite-latest",
        retry_delay=0.0,
        transport=httpx.MockTransport(handler),
        **kwargs,
    )


def test_classify_calls_gemini_with_schema_and_instruction():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        seen["key"] = request.headers.get("x-goog-api-key")
        seen["body"] = json.loads(request.content)
        return _gemini_response(
            json.dumps(
                {
                    "category": "Sales",
                    "subcategory": "Pricing",
                    "confidence": 0.97,
                    "tone": "Friendly",
                }
            )
        )

    provider = _provider(handler)
    result = __import__("asyncio").run(provider.classify_enquiry("How much for 20 seats?"))

    assert result == {
        "category": "Sales",
        "subcategory": "Pricing",
        "confidence": 0.97,
        "tone": "Friendly",
    }
    assert seen["url"].endswith("/models/gemini-flash-lite-latest:generateContent")
    assert seen["key"] == "test-gemini-key"
    assert seen["body"]["generationConfig"]["responseMimeType"] == "application/json"
    assert seen["body"]["generationConfig"]["responseSchema"]["required"]
    assert "<message>" in seen["body"]["contents"][0]["parts"][0]["text"]
    assert "How much for 20 seats?" in seen["body"]["contents"][0]["parts"][0]["text"]


def test_draft_reply_reports_tokens_and_cost():
    def handler(request):
        return _gemini_response(json.dumps({"reply": "Thanks for reaching out!"}), prompt_tokens=50, output_tokens=10)

    provider = _provider(handler, input_cost_per_1m=1.0, output_cost_per_1m=2.0)
    import asyncio

    result = asyncio.run(provider.draft_reply("Hello?"))
    assert result["reply"] == "Thanks for reaching out!"
    assert result["tokens_used"] == 60
    assert result["cost_estimate"] == pytest.approx(70 / 1_000_000)


def test_retries_once_on_503_then_succeeds():
    calls = {"n": 0}

    def handler(request):
        calls["n"] += 1
        if calls["n"] == 1:
            return _gemini_response("", status=503)
        return _gemini_response(json.dumps({"language": "English", "confidence": 0.99, "iso_code": "en"}))

    provider = _provider(handler)
    import asyncio

    result = asyncio.run(provider.detect_language("Hello there"))
    assert result == {"language": "English", "confidence": 0.99, "iso_code": "en"}
    assert calls["n"] == 2


def test_persistent_503_raises_retryable_provider_error():
    def handler(request):
        return _gemini_response("", status=503)

    provider = _provider(handler)
    import asyncio

    with pytest.raises(AIProviderError) as exc:
        asyncio.run(provider.summarize("Customer is upset about a late delivery."))
    assert exc.value.status_code == 503
    assert exc.value.retry_after == 5


def test_auth_failure_maps_to_502():
    def handler(request):
        return _gemini_response("", status=401)

    provider = _provider(handler)
    import asyncio

    with pytest.raises(AIProviderError) as exc:
        asyncio.run(provider.classify_enquiry("hi"))
    assert exc.value.status_code == 502


def test_malformed_json_maps_to_502():
    def handler(request):
        return _gemini_response("not json at all")

    provider = _provider(handler)
    import asyncio

    with pytest.raises(AIProviderError) as exc:
        asyncio.run(provider.rewrite("please fix this"))
    assert exc.value.status_code == 502


def test_schema_violation_maps_to_502():
    def handler(request):
        return _gemini_response(json.dumps({"category": "Sales", "subcategory": "Pricing", "confidence": 4.2, "tone": "Neutral"}))

    provider = _provider(handler)
    import asyncio

    with pytest.raises(AIProviderError) as exc:
        asyncio.run(provider.classify_enquiry("hi"))
    assert exc.value.status_code == 502


def test_budget_cap_blocks_before_any_http_call():
    calls = {"n": 0}

    def handler(request):
        calls["n"] += 1
        return _gemini_response(json.dumps({"name": "", "email": "", "phone": "", "company": "", "interest_level": "Low"}))

    provider = _provider(handler, monthly_budget_usd=0.000001, input_cost_per_1m=100.0, output_cost_per_1m=100.0)
    import asyncio

    with pytest.raises(AIProviderError) as exc:
        asyncio.run(provider.extract_lead("Just browsing"))
    assert exc.value.status_code == 503
    assert "budget" in exc.value.detail.lower()
    assert calls["n"] == 0


def test_provider_error_is_returned_as_json_with_retry_after(monkeypatch):
    class FailingProvider(MockAIProvider):
        name = "failing"

        async def classify_enquiry(self, message: str) -> dict:
            raise AIProviderError("AI provider is temporarily unavailable. Please retry shortly.", 503, retry_after=5)

    monkeypatch.setattr(main_module, "ai_provider", FailingProvider())
    client = TestClient(app)
    res = client.post(
        "/api/v1/classify",
        json={"message": "hello"},
        headers={"X-RapidAPI-Proxy-Secret": PROXY_SECRET, "X-RapidAPI-User": "u1"},
    )
    assert res.status_code == 503
    assert res.headers.get("retry-after") == "5"
    assert "temporarily unavailable" in res.json()["detail"]


def test_health_reports_active_provider(monkeypatch):
    monkeypatch.setattr(main_module, "ai_provider", MockAIProvider())
    res = TestClient(app).get("/health")
    assert res.status_code == 200
    assert res.json()["provider"] == "mock"


def test_build_provider_defaults_to_mock_without_key(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("AI_PROVIDER", raising=False)
    assert isinstance(_build_provider(), MockAIProvider)


def test_build_provider_uses_gemini_when_key_present(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.delenv("AI_PROVIDER", raising=False)
    monkeypatch.setenv("GEMINI_MODEL", "gemini-flash-lite-latest")
    monkeypatch.setenv("AI_MONTHLY_BUDGET_USD", "2.50")
    provider = _build_provider()
    assert isinstance(provider, GeminiProvider)
    assert provider.model == "gemini-flash-lite-latest"
    assert provider.monthly_budget_usd == 2.5


def test_build_provider_respects_force_mock(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setenv("AI_PROVIDER", "mock")
    assert isinstance(_build_provider(), MockAIProvider)


def test_build_provider_ignores_bad_numbers(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setenv("AI_MONTHLY_BUDGET_USD", "not-a-number")
    monkeypatch.setenv("GEMINI_TIMEOUT_SECONDS", "abc")
    provider = _build_provider()
    assert isinstance(provider, GeminiProvider)
    assert provider.monthly_budget_usd == 1.0
    assert provider.timeout == 25.0
