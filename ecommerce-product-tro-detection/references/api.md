# Product infringement and TRO risk API

`POST check_api_flash.py (API_PATH)`

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `mainProductImage` | string | Yes | Public URL or image data URI; maximum 1000 characters. |
| `referenceImages` | string[] | No | Up to 3 similar-product images. |
| `otherProductImages` | string[] | No | Up to 5 additional product images. |
| `ipImages` | string[] | No | Up to 3 IP evidence images. |
| `referenceText` | string | No | Maximum 1000 characters. |
| `description` | string | No | Prefer a concise product title; maximum 1000 characters. |
| `ipKeywords` | string[] | No | Up to 20 keywords. |
| `language` | string | No | `zh` or `en`; default `zh`. |

For a local image, run `scripts/upload_image.py` first and pass the resulting public URL as `mainProductImage`.

The response includes `status`, `checkId`, `total`, overall `riskLevel`, `results`, `nonResults`, and rendering `columns`. Result entries may include `ipType`, `text`, `ipOwner`, `regNo`, `riskLevel`, `riskScore`, `riskDescription`, `ipAssetUrls`, TRO plaintiff/case fields, and an assessment `report`. Optional fields are omitted when unavailable; do not assume they are present.

```bash
python scripts/check_api_flash.py '{"mainProductImage":"https://example.com/product.jpg","language":"zh"}'
```

Allow at least 120 seconds. Require outer platform `code: 0`, then inspect the business `status` for task completion. Prefer the upstream `X-Cost-Token` header when available; the outer Nexscope wrapper may not expose it.

## Nexscope response envelope

These research endpoints return a platform object with numeric `code`, nullable `msg`, and business `data`. Only outer `code: 0` means success; `200`, string codes, missing codes, and HTTP 200 alone do not. A nonzero code is a platform error: show `msg` and do not interpret the payload as a successful result.

`msg` preserves the upstream message when available; Chinese messages are translated to English by Nexscope. A successful response without a message has `msg: null`. Do not infer success or retry behavior from the message text. On both success and failure, the direct fields `code`, `errcode`, `errorCode`, `msg`, `errmsg`, `message`, and `errorMsg` are removed from public `data`. Read the message only from outer `msg`; deeper business fields are preserved, including nested `code` and `status`.

Business field tables and abbreviated business examples below describe `data`, unless explicitly labeled as a complete platform response. For example, a business `products` field is at HTTP `data.products`, and a business `data` array is at HTTP `data.data`. The research endpoints already had this outer envelope; no additional wrapper is added.

```json
{"code":0,"msg":null,"data":{}}
```

Metadata includes string `ts` (epoch milliseconds), string `cost` (elapsed milliseconds, not credits), `time`, and nullable `traceId`. Handle network/HTTP failures before the platform code; gateway failures may not be platform JSON. Keep the existing billing-header guidance separate from elapsed time.

## API Key request rate and retries

All API Keys of one Nexscope user share the public API execution request-rate allowance, measured in any rolling 1-second window. The allowed RPS depends on that user's entitlements; it is not a universal 1 RPS. One Skill operation may issue multiple public API requests, each of which uses the allowance.

HTTP 429 with Nexscope outer code `13012` means request-rate exhaustion: honor the response's `Retry-After`. Outer code `13013` means concurrent-request exhaustion, not rate exhaustion; honor `Retry-After` when supplied. Check the HTTP status and outer JSON code separately. Do not automatically replay writes or requests with uncertain outcomes; first reconcile the operation's state.

## Print-on-demand image search

| Operation | Nexscope REST path |
|---|---|
| `pod-image-detection` | `POST /ai/podImageTroDetect` |

Send `mainProductImage` as a public HTTP(S) URL, raw Base64, or a JPEG, PNG, WEBP or GIF Base64 data URI (maximum 10 MiB decoded). Optional `description` accepts up to 1000 characters, and `language` accepts `en` or `zh` (default `zh`). The package sends user-supplied image input without switching to Flash.

After outer numeric `code: 0`, check `data.status=completed`, `data.resultStatus=success`, `data.checkMode=lite` and a `data.results` array. A successful empty list provides no candidate leads. Report optional case details only when present. Use `normalizedScore` as a 0–1 relevance score. Preserve returned registration numbers as strings.

Find the exact schema and a successful zero-candidate format sample under `pod-image-detection` in `api.json`. The sample is illustrative.

## Authentication and errors

Read `NEXSCOPE_API_KEY` and `NEXSCOPE_PROXY_BASE` from the environment. The default base is `https://api.nexscope.ai`. Invoke the Nexscope REST API with a Bearer API key. Keep credentials out of request files, commands and artifacts. Invoking the Skill consumes credits.

Preview with the package script first. Append `--execute` only for an approved request. Each invocation sends one request. If a call times out or returns a malformed response, reconcile the outcome before sending it again.

HTTP 401 means Nexscope authentication failed. HTTP 402 means insufficient credits. HTTP 429 requires honoring `Retry-After` when supplied. Outer numeric `code: 0` indicates platform success; use the operation's data checks before reporting a result. Outer `cost` is elapsed time. The full response and available billing headers are retained in the result artifact with credentials removed.

## Gateway configuration

The bundled client selects its route under `/api/v1/tools/research/`. Set `NEXSCOPE_PROXY_BASE` to the gateway origin and `NEXSCOPE_API_KEY` to your key. Run the examples from the Skill directory.
