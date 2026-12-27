# Cost Analysis

> All figures are estimates/assumptions, not invoices. Verify actual charges in Railway and RapidAPI dashboards.

## Current run-rate (mock provider)

| Item | Cost today | Notes |
|---|---|---|
| RapidAPI subscription | $0 | Provider account; payout method configured via PayPal |
| Railway hosting | Usage-based; trial credit active (dashboard showed "$4.97 left / 28 days" on 2026-12-27) | Two small FastAPI services currently run the same repo in separate projects (`diligent-prosperity` serves production; `agile-rebirth` is a duplicate to remove), single replica each, EU West. Railway Hobby is commonly $5/month including usage credit; confirm current plan pricing |
| LLM provider | $0 | `MockAIProvider` makes no external calls |
| Domain/SSL | $0 | RapidAPI gateway domain + Railway-provided HTTPS |
| Payment fees | Only when paid subscriptions exist | RapidAPI handles billing and pays out; platform fee applies to paid plans (historically 20%; verify current terms) |

## Estimated cost per request once a real LLM is enabled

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

## Cost controls to implement with the real provider
- Per-request max input (already enforced: 5000 chars) and `max_tokens` caps per endpoint.
- Monthly token/spend circuit breaker with alerting.
- Cache identical requests for a short TTL to avoid paying twice for retries.
- Use the smallest model that passes the evaluation set per endpoint.
- Monitor Railway usage after launch (egress/requests included in the RapidAPI plans provision bandwidth quotas).

## Bandwidth
Responses are small JSON documents (well under 2 KB). The free plan carries a 10,240 MB/month bandwidth allowance; 10,000 MEGA requests at ~1 KB would use ~10 MB, far below the allowance.
