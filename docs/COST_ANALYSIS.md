# Cost Analysis

> All figures are estimates/assumptions, not invoices. Verify actual charges in Railway and RapidAPI dashboards.

## Current run-rate (Gemini free tier)

| Item | Cost today | Notes |
|---|---|---|
| RapidAPI subscription | $0 | Provider account; payout method configured via PayPal |
| Railway hosting | Usage-based; trial credit active (dashboard showed "$4.97 left / 28 days" on 2026-12-27) | One production FastAPI service (`diligent-prosperity`, single replica, EU West); the duplicate project `agile-rebirth` is scheduled for deletion. Railway Hobby is commonly $5/month including usage credit; confirm current plan pricing |
| LLM provider | $0 | Google AI Studio free-tier key, model `gemini-flash-lite-latest`, no billing enabled on the Google Cloud project. Free tier has per-minute and per-day request quotas; exceeding them returns provider 429/503, which the API surfaces as `503` with `Retry-After: 5` |
| Domain/SSL | $0 | RapidAPI gateway domain + Railway-provided HTTPS |
| Payment fees | Only when paid subscriptions exist | RapidAPI handles billing and pays out; platform fee applies to paid plans (historically 20%; verify current terms) |

## Cost controls now in code
- `AI_MONTHLY_BUDGET_USD` (default $1.00): estimated spend circuit breaker per process; requests over cap return `503` before any provider call.
- `AI_ENABLED=false`: kill switch returning `503` without removing the key.
- `GEMINI_TIMEOUT_SECONDS` (default 25) and one retry only on transient errors (429/5xx/network).
- `GEMINI_INPUT_COST_PER_1M` / `GEMINI_OUTPUT_COST_PER_1M` default to 0 because the key is on the free tier. If Google billing is enabled later, set current paid rates so the budget cap becomes an effective dollar limit.
- Input capped at 5,000 characters; output token caps per endpoint (120-700 tokens); Pydantic output validation.

## Estimated cost per request if a paid LLM tier is enabled

Assumptions (illustrative, small-model class):
- Input: ~300 tokens per request (system prompt + message + wrapper), output: ~150 tokens.
- Sample price: $0.15 per 1M input tokens, $0.60 per 1M output tokens (small multimodal-class pricing; verify current vendor prices).

| Component | Calculation | Cost per request |
|---|---|---|
| Input tokens | 300 x $0.15/1,000,000 | $0.000045 |
| Output tokens | 150 x $0.60/1,000,000 | $0.000090 |
| **Total LLM** | | **~$0.000135** |

With a larger model (e.g. $2.50/1M input, $10/1M output), the same request costs ~$0.00075 + $0.0015 = ~$0.00225, i.e. roughly 16x more. Vendor and model choice therefore matters more than volume at small scale.

## Monthly model cost by plan (at ~$0.000135/request)

| Plan | Price | Requests | Model cost if fully used | Gross before RapidAPI fee | After illustrative 20% RapidAPI fee |
|---|---|---|---|---|---|
| BASIC | $0 | 100 | $0.014 | -$0.014 | -$0.014 |
| PRO | $19 | 500 | $0.068 | $18.93 | $15.13 |
| ULTRA | $49 | 2,000 | $0.27 | $48.73 | $39.13 |
| MEGA | $99 | 10,000 | $1.35 | $97.65 | $78.45 |

Even at 10x the assumed model price, MEGA's model cost is ~$13.50, leaving healthy margin; fixed Railway cost (~$5-10/month) is covered by a single PRO or ULTRA subscriber.

## Further cost controls (future)
- Cache identical requests for a short TTL to avoid paying twice for retries.
- Alerting when the budget cap is hit; the breaker is per process and resets on deploy.
- Re-run the evaluation set before changing models; keep the smallest model that passes.
- Monitor Railway usage after launch (egress/requests included in the RapidAPI plans provision bandwidth quotas).

## Bandwidth
Responses are small JSON documents (well under 2 KB). The free plan carries a 10,240 MB/month bandwidth allowance; 10,000 MEGA requests at ~1 KB would use ~10 MB, far below the allowance.
