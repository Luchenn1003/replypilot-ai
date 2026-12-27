"""API tests for ReplyPilot AI.

Run with:  pip install -r requirements-dev.txt && pytest
"""
import pytest
from fastapi.testclient import TestClient

from app.main import _safe_equals, app, rate_limiter

PROXY_SECRET = "test-proxy-secret"
APP_KEY = "test-app-key"

ENDPOINTS = [
    "/api/v1/classify",
    "/api/v1/draft-reply",
    "/api/v1/rewrite",
    "/api/v1/extract-lead",
    "/api/v1/summarize",
    "/api/v1/detect-language",
]


@pytest.fixture(autouse=True)
def _env(monkeypatch):
    monkeypatch.setenv("RAPIDAPI_PROXY_SECRET", PROXY_SECRET)
    monkeypatch.setenv("APP_API_KEY", APP_KEY)
    rate_limiter.requests.clear()
    yield
    rate_limiter.requests.clear()


@pytest.fixture()
def client():
    return TestClient(app)


def _rapid_headers(user: str = "tester"):
    return {
        "X-RapidAPI-Proxy-Secret": PROXY_SECRET,
        "X-RapidAPI-User": user,
        "Content-Type": "application/json",
    }


def test_health_is_public(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "healthy"


def test_root_is_public(client):
    res = client.get("/")
    assert res.status_code == 200
    assert "version" in res.json()


@pytest.mark.parametrize("path", ENDPOINTS)
def test_rapidapi_proxy_secret_is_accepted(client, path):
    res = client.post(path, json={"message": "Hello, I have a question about pricing."}, headers=_rapid_headers())
    assert res.status_code == 200
    body = res.json()
    assert body["success"] is True
    assert isinstance(body["data"], dict) and body["data"]


@pytest.mark.parametrize("path", ENDPOINTS)
def test_direct_app_key_is_accepted(client, path):
    res = client.post(path, json={"message": "Hello"}, headers={"X-API-Key": APP_KEY})
    assert res.status_code == 200


def test_missing_credentials_returns_401(client):
    res = client.post("/api/v1/classify", json={"message": "Hello"})
    assert res.status_code == 401


def test_wrong_proxy_secret_returns_401(client):
    res = client.post(
        "/api/v1/classify",
        json={"message": "Hello"},
        headers={"X-RapidAPI-Proxy-Secret": "wrong", "X-RapidAPI-User": "tester"},
    )
    assert res.status_code == 401


def test_wrong_direct_key_returns_401(client):
    res = client.post(
        "/api/v1/classify",
        json={"message": "Hello"},
        headers={"X-API-Key": "wrong"},
    )
    assert res.status_code == 401


def test_safe_equals_tolerates_non_ascii():
    assert _safe_equals("cl\u00e9-invalide", "cle-invalide") is False
    assert _safe_equals("cl\u00e9", "cl\u00e9") is True


def test_rapidapi_key_header_alone_is_not_trusted(client):
    # The gateway key is validated by RapidAPI, not by the upstream service.
    res = client.post(
        "/api/v1/classify",
        json={"message": "Hello"},
        headers={"X-RapidAPI-Key": "some-gateway-key"},
    )
    assert res.status_code == 401


def test_fails_closed_when_auth_is_not_configured(client, monkeypatch):
    monkeypatch.delenv("RAPIDAPI_PROXY_SECRET", raising=False)
    monkeypatch.delenv("APP_API_KEY", raising=False)
    res = client.post("/api/v1/classify", json={"message": "Hello"})
    assert res.status_code == 503


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"message": ""},
        {"message": "x" * 5001},
        {"message": "hello", "unexpected": True},
        {"message": 123},
    ],
)
def test_invalid_payloads_return_422(client, payload):
    res = client.post("/api/v1/classify", json=payload, headers=_rapid_headers())
    assert res.status_code == 422


def test_max_length_message_is_accepted(client):
    res = client.post("/api/v1/classify", json={"message": "x" * 5000}, headers=_rapid_headers())
    assert res.status_code == 200


def test_draft_reply_shape(client):
    res = client.post("/api/v1/draft-reply", json={"message": "Where is my order?"}, headers=_rapid_headers())
    data = res.json()["data"]
    assert set(data) >= {"reply", "tokens_used", "cost_estimate"}


def test_rate_limit_returns_429_after_quota(client):
    headers = _rapid_headers(user="rate-limited-user")
    for _ in range(rate_limiter.max_requests):
        res = client.post("/api/v1/classify", json={"message": "hi"}, headers=headers)
        assert res.status_code == 200
    blocked = client.post("/api/v1/classify", json={"message": "hi"}, headers=headers)
    assert blocked.status_code == 429
    assert blocked.headers.get("retry-after") == str(rate_limiter.window)


def test_rate_limit_is_per_rapidapi_user(client):
    for _ in range(rate_limiter.max_requests):
        client.post("/api/v1/classify", json={"message": "hi"}, headers=_rapid_headers(user="user-a"))
    other = client.post("/api/v1/classify", json={"message": "hi"}, headers=_rapid_headers(user="user-b"))
    assert other.status_code == 200


def test_health_is_exempt_from_rate_limit(client):
    for _ in range(rate_limiter.max_requests + 5):
        res = client.get("/health")
        assert res.status_code == 200
