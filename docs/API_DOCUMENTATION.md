# ReplyPilot AI - API Documentation

Base URL (RapidAPI gateway): `https://replypilot-ai.p.rapidapi.com`

All business endpoints are `POST` with `Content-Type: application/json`.

> **Current provider:** `GeminiProvider` (`gemini-flash-lite-latest`, Google AI Studio free tier) — live since commit `4c71f15` (2026-12-27). Output is real LLM-generated JSON validated against each endpoint's schema. If the server has no `GEMINI_API_KEY` or `AI_PROVIDER=mock`, it falls back to `MockAIProvider` (fixed sample data). Examples below come from the mock provider for illustration; live values vary with the input.

## Authentication

### Through RapidAPI (recommended for customers)

```
X-RapidAPI-Key: <your RapidAPI key>
X-RapidAPI-Host: replypilot-ai.p.rapidapi.com
Content-Type: application/json
```

RapidAPI validates the key against your plan quota, then adds the API-specific `X-RapidAPI-Proxy-Secret` header before calling the upstream service. The upstream does not read `X-RapidAPI-Key`.

### Direct (owner/testing only)

```
X-API-Key: <APP_API_KEY>
Content-Type: application/json
```

## Request body

| Field | Type | Required | Rules |
|---|---|---|---|
| `message` | string | yes | 1 to 5000 characters |

Unknown fields are rejected (`extra="forbid"`).

## Endpoints

### 1. Classify Enquiry - `POST /api/v1/classify`

```json
// request
{ "message": "Hi, I'd like to know your pricing for 20 seats." }
// response
{ "success": true, "data": { "category": "General Inquiry", "subcategory": "Product Information", "confidence": 0.95, "tone": "Friendly" } }
```

### 2. Draft Reply - `POST /api/v1/draft-reply`

```json
{ "success": true, "data": { "reply": "Thank you for your message! We'll get back to you shortly.", "tokens_used": 15, "cost_estimate": 0.001 } }
```

### 3. Rewrite Text - `POST /api/v1/rewrite`

Rewrites text for clarity and professionalism.

```json
{ "success": true, "data": { "rewritten": "We would like to express our gratitude for your inquiry.", "improvements": ["Professional tone", "Concise phrasing"], "original_length": 38, "revised_length": 68 } }
```

### 4. Extract Lead - `POST /api/v1/extract-lead`

```json
{ "success": true, "data": { "name": "John Doe", "email": "john.doe@example.com", "phone": "+1 555-123-4567", "company": "Acme Corp", "interest_level": "High" } }
```

### 5. Summarize Conversation - `POST /api/v1/summarize`

```json
{ "success": true, "data": { "summary": "Customer has inquiries about product features and pricing.", "key_points": ["Product questions", "Pricing inquiry"], "sentiment": "Neutral" } }
```

### 6. Detect Language - `POST /api/v1/detect-language`

```json
{ "success": true, "data": { "language": "English", "confidence": 0.99, "iso_code": "en" } }
```

Live provider notes: `extract-lead` returns empty strings for fields not present in the message and never invents contact data; `draft-reply` is instructed not to invent prices, discounts, policies or commitments and to defer to a team follow-up when specifics are missing; `rewrite` reports the real `original_length` and `revised_length` (characters); `detect-language` returns the language name, a confidence 0-1 and a lowercase ISO code. With `MockAIProvider`, `extract-lead` always returns the sample lead shown above and `detect-language` always returns English.

## Utility endpoints (no auth)

| Method | Path | Response |
|---|---|---|
| GET | `/health` | `{ "status": "healthy", "service": "ReplyPilot AI", "provider": "gemini" }` (provider is `mock` when no key is configured) |
| GET | `/` | `{ "message": "ReplyPilot AI API", "version": "1.0.0", "docs": "/docs" }` |
| GET | `/docs` | Interactive Swagger UI |
| GET | `/openapi.json` | OpenAPI schema |

## Error responses

| Status | When | Body |
|---|---|---|
| 401 | Missing or invalid `X-API-Key` / `X-RapidAPI-Proxy-Secret` | `{ "detail": "Invalid or missing API credentials. ..." }` |
| 422 | Validation error (missing, empty, too long, wrong type, extra fields) | FastAPI validation detail array |
| 429 | More than 120 requests in 60 seconds for the same client | `{ "detail": "Rate limit exceeded. Please retry shortly." }` + `Retry-After: 60` |
| 503 | Server has neither `RAPIDAPI_PROXY_SECRET` nor `APP_API_KEY` configured | `{ "detail": "API authentication is not configured on the server." }` |
| 503 | AI provider temporarily unavailable (quota/transient errors after one retry), disabled (`AI_ENABLED=false`) or monthly budget reached | `{ "detail": "AI provider is temporarily unavailable. Please retry shortly." }` (or budget/disabled detail) with `Retry-After: 5` where applicable |
| 502 | AI provider rejected the request (bad key, non-retryable error) or returned output that failed schema validation | `{ "detail": "AI provider failed to process the request." }` or `{ "detail": "AI provider returned an invalid response." }` |
| 403 | Returned by RapidAPI itself when the caller's key is not subscribed to the API | RapidAPI error message |

## Rate limiting

- 120 requests per 60-second window per client.
- Behind RapidAPI the client is identified by `X-RapidAPI-User` (so consumers sharing RapidAPI egress IPs do not throttle each other); otherwise by client IP.
- `/health`, `/`, `/docs`, `/redoc`, `/openapi.json` are exempt.
- The limiter is in-memory; it resets on restart and is per replica (one replica today).

## Calling through RapidAPI (Node.js)

```js
const res = await fetch("https://replypilot-ai.p.rapidapi.com/api/v1/classify", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": process.env.RAPIDAPI_KEY,
    "X-RapidAPI-Host": "replypilot-ai.p.rapidapi.com"
  },
  body: JSON.stringify({ message: "Where is my order #4821?" })
});
console.log(await res.json());
```

## Plans

| Plan | Price | Requests / month |
|---|---|---|
| BASIC | Free | 100 |
| PRO | $19 | 500 |
| ULTRA | $49 | 2,000 |
| MEGA | $99 | 10,000 |

## RapidAPI console definitions

Each of the six endpoints on RapidAPI has a request body example (a realistic message) and a generated JSON schema with a `message` string property. `Summarize Conversation` keeps an extra description and `required: ["message"]` in its stored schema.
