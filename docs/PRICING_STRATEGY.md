# Pricing Strategy

## Current plans (live on RapidAPI Studio)

| Plan | Price / month | Included requests | Effective price per 1,000 requests | Positioning |
|---|---|---|---|---|
| BASIC | $0 | 100 | - | Free trial / hobby testing |
| PRO | $19 | 500 | $38.00 | Solo founders, small support teams |
| ULTRA | $49 | 2,000 | $24.50 | Growing support / sales teams |
| MEGA | $99 | 10,000 | $9.90 | High-volume automation |

PRO is marked **Recommended** on the Hub. The original legacy free plan (from RapidAPI's default setup) was cancelled from the owner's RapidAPI account and is no longer shown on the Hub or pricing page.

## Rationale

- **Freemium with a capped free tier.** 100 requests/month is enough to integrate and validate, not enough to run a production support desk. Before this change the free plan carried the default 500,000 request allowance, which would have cannibalized paid tiers.
- **Volume discount as the upgrade driver.** Effective price per 1,000 requests falls from $38 (PRO) to $24.50 (ULTRA) to $9.90 (MEGA), so heavier users are rewarded for upgrading rather than leaving.
- **Price anchoring.** MEGA at $99 sits above ULTRA at $49 and PRO at $19; PRO looks accessible while ULTRA/MEGA capture the value of volume.
- **Marginal cost is near zero today** (Gemini free tier, with a $1/month spend circuit breaker) and still small on paid LLM pricing (see `COST_ANALYSIS.md`), so gross margins stay high at every tier after RapidAPI's platform fee.

## Positioning against alternatives

- **Building on raw LLM APIs:** the buyer pays per token and still writes prompts, schema validation, error handling and hosting. ReplyPilot bundles six ready endpoints for a flat monthly fee.
- **Helpdesk AI suites (Zendesk/Intercom/Freshdesk AI add-ons):** higher price, tied to one helpdesk; ReplyPilot is API-first and channel-agnostic.
- **Other RapidAPI AI wrapper APIs:** often per-call or per-word pricing with inconsistent JSON; ReplyPilot's predictable monthly quota and uniform `{success, data}` envelope is easy to budget.

## Guardrails with the live AI provider

- Live provider: Google Gemini `gemini-flash-lite-latest` on the free tier; README/docs describe it honestly and the Hub Docs tab README needs the same update.
- Paid-tier LLM cost per request is roughly $0.0001-$0.0005 at small-model prices (see `COST_ANALYSIS.md`); even 10,000 MEGA requests should stay well under $5 in model cost.
- Free-tier quota is the main near-term constraint: heavy shared usage can hit Google's per-minute/day limits, surfaced as `503` with `Retry-After`. If paying traffic grows, enable Google billing and set `GEMINI_INPUT_COST_PER_1M`/`GEMINI_OUTPUT_COST_PER_1M` so the monthly budget cap is enforced in dollars.
- If heavy users concentrate on the most verbose endpoint (`draft-reply`), revisit quota or add per-endpoint limits/overage rather than raising headline prices.

## Future levers

1. Add a higher tier (e.g., 50,000 requests) only after MEGA sells consistently.
2. Offer annual pricing (2 months free) once monthly volume justifies it.
3. Consider pay-per-use for low-frequency developers if the free tier converts poorly.

## Open questions for the owner

- Is $19/500 the right entry price, or would $9/250 lower the first paid step? (Keep in mind RapidAPI's minimum price rules and payment fees.)
- Should the free tier stay at 100 requests/month?
