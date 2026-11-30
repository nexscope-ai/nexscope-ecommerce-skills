# Trademark Text Detection API

| Operation | Nexscope REST path |
|---|---|
| `detect` | `POST /ai/trademarkTextDetect` |
| `field-reference` | `POST /ai/trademarkTextSchema` |

`detect` requires `productTitle` (up to 5000 characters), `productText` (up to 50000), or both. Pass the supplied text without surrounding whitespace. Use `regions` to limit jurisdictions. The script maps `EU` to `EM`, normalizes case and permits at most 20 distinct two-letter codes. An omitted or empty list is unrestricted. `mode` accepts `smart` or `fast`. Fast uses full risk rules. `riskMode` also accepts `balanced` and `strict` in smart mode. The schema lists optional limits and boolean flags.

For field reference, use `python scripts/trademark_text.py field-reference` to preview an empty payload. Detection results and field metadata sit under `data.data.data`. Check `data.data.code=OK`, then use coverage, candidates, supporting evidence and truncation flags when interpreting a result.

Each operation in `api.json` includes its request schema, response schema, sample request, and illustrative response. These examples describe the contract and never confirm a live result.

## Authentication and errors

Read `NEXSCOPE_API_KEY` and `NEXSCOPE_PROXY_BASE` from the environment. The default base is `https://api.nexscope.ai`. Invoke the Nexscope REST API with a Bearer API key. Keep credentials out of request files, commands and artifacts. Invoking the Skill consumes credits.

Preview with the package script first. Append `--execute` only for an approved request. Each invocation sends one request. If a call times out or returns a malformed response, reconcile the outcome before sending it again.

HTTP 401 means Nexscope authentication failed. HTTP 402 means insufficient credits. HTTP 429 requires honoring `Retry-After` when supplied. Outer numeric `code: 0` indicates platform success; use the operation's data checks before reporting a result. Outer `cost` is elapsed time. The full response and available billing headers are retained in the result artifact with credentials removed.
