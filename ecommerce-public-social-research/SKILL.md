---
name: ecommerce-public-social-research
version: 1.0.0
category: ecommerce
description: Read public engagement metrics, account details, discussion activity and business reviews across supported platforms.
---

# Public Social Research

Choose one of the 15 public lookup operations in `references/api.json`. Use the required public reference, account identifier, business domain or search query. Apply only filters supported by that operation. Use a new approved request to follow a cursor. Report missing metrics as unknown and an empty source result as unavailable.

Read `references/api.md` and the selected operation in `references/api.json`. Save the request in a UTF-8 JSON file. Run `python scripts/public_social.py OPERATION --params-file request.json` to preview the validated request. Send it with `--execute` only after approval. Read the result artifact printed by the script, then report supported findings and gaps in English.

## Authentication and errors

Read `NEXSCOPE_API_KEY` and `NEXSCOPE_PROXY_BASE` from the environment. The default base is `https://api.nexscope.ai`. Invoke the Nexscope research proxy with a Bearer API key. Keep credentials out of request files, commands and artifacts. Invoking the Skill consumes credits.

Preview with the package script first. Append `--execute` only for an approved request. Each invocation sends one request. If a call times out or returns a malformed response, reconcile the outcome before sending it again.

HTTP 401 means Nexscope authentication failed. HTTP 402 means insufficient credits. HTTP 429 requires honoring `Retry-After` when supplied. Outer numeric `code: 0` indicates platform success; use the operation's data checks before reporting a result. Outer `cost` is elapsed time. The full response and available billing headers are retained in the result artifact with credentials removed.

## API Key request rate

All Nexscope API Keys belonging to the same user share one request-rate allowance for public API execution. The allowance is measured over any rolling 1-second window. Your RPS depends on your account entitlements; do not assume every user has a fixed 1 RPS. A single Skill operation may make multiple public API requests, and each request uses this allowance.

If an execution request returns HTTP 429 with outer code `13012`, the request-rate allowance was exceeded. Honor the returned `Retry-After` before considering another request. Outer code `13013` means the concurrent-request limit was exceeded, not the rate limit; honor its `Retry-After` when supplied. Inspect the response and reconcile state before retrying. Never automatically replay a write operation or a request whose outcome is unclear.
