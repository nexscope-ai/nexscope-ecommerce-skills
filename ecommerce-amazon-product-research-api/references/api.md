# API contract for `ecommerce.amazon-product-research-api`

## Scope

Route Amazon product-selection work across market, keyword, competitor, trend, review, and profitability capabilities.

`references/api.json` is the machine-readable source of truth. The runtime accepts an operation identifier plus one JSON object. Gateway-backed operations forward only to the configured Nexscope host.

All research-tool gateway paths are absolute paths relative to the `NEXSCOPE_PROXY_BASE` origin and begin with `/api/v1/tools/research/`. Do not call the legacy short provider paths directly.

## Operations

### `aba_query`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST /api/v1/tools/research/aba/intelligentQuery`
- Package script: `scripts/aba_query.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `amazon_alexa_search`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST /api/v1/tools/research/amazon/alexaSearch`
- Package script: `scripts/amazon_alexa_search.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `amazon_opportunity_report`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST /api/v1/tools/research/amazon/opportunity/reportByKeyword`
- Package script: `scripts/amazon_opportunity_report.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `amazon_opportunity_screener`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST /api/v1/tools/research/amazon/opportunity/searchByMetrics`
- Package script: `scripts/amazon_opportunity_screener.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `amazon_product_detail`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST /api/v1/tools/research/amazon/product/detail`
- Package script: `scripts/amazon_product_detail.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `amazon_reviews`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST /api/v1/tools/research/amazon/reviews/list`
- Package script: `scripts/amazon_reviews.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `amazon_search`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST /api/v1/tools/research/amazon/search`
- Package script: `scripts/amazon_search.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `amazon_search_by_image`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST /api/v1/tools/research/amazon/searchByImage`
- Package script: `scripts/amazon_search_by_image.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `niche_get_niche_info`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST niche_get_niche_info.py (API_PATH)`
- Package script: `scripts/niche_get_niche_info.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `niche_get_niche_info_by_keyword`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST niche_get_niche_info_by_keyword.py (API_PATH)`
- Package script: `scripts/niche_get_niche_info_by_keyword.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `niche_get_niche_review`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST niche_get_niche_review.py (API_PATH)`
- Package script: `scripts/niche_get_niche_review.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `niche_page_asins_by_asin`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST niche_page_asins_by_asin.py (API_PATH)`
- Package script: `scripts/niche_page_asins_by_asin.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `niche_product_discovery`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST niche_product_discovery.py (API_PATH)`
- Package script: `scripts/niche_product_discovery.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `estimates_keyword_by_asin`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST estimates_keyword_by_asin.py (API_PATH)`
- Package script: `scripts/estimates_keyword_by_asin.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `estimates_keyword_by_keyword`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST estimates_keyword_by_keyword.py (API_PATH)`
- Package script: `scripts/estimates_keyword_by_keyword.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `estimates_keyword_history`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST estimates_keyword_history.py (API_PATH)`
- Package script: `scripts/estimates_keyword_history.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `estimates_keyword_sov`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST estimates_keyword_sov.py (API_PATH)`
- Package script: `scripts/estimates_keyword_sov.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `estimates_product_database`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST estimates_product_database.py (API_PATH)`
- Package script: `scripts/estimates_product_database.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `estimates_sales_estimates`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST estimates_sales_estimates.py (API_PATH)`
- Package script: `scripts/estimates_sales_estimates.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `history_product_detail`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST history_product_detail.py (API_PATH)`
- Package script: `scripts/history_product_detail.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `history_product_history`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST history_product_history.py (API_PATH)`
- Package script: `scripts/history_product_history.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `history_product_search`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST history_product_search.py (API_PATH)`
- Package script: `scripts/history_product_search.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `onboarding`

- Execution mode: `local-script`
- Callable: `true`
- Mutation: `false`
- Gateway path: `none`
- Upstream semantic path: `scripts/onboarding.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `research_competitor_lookup`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST research_competitor_lookup.py (API_PATH)`
- Package script: `scripts/research_competitor_lookup.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `research_market_research`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST research_market_research.py (API_PATH)`
- Package script: `scripts/research_market_research.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `research_market_statistics`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST research_market_statistics.py (API_PATH)`
- Package script: `scripts/research_market_statistics.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `research_product_search`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST research_product_search.py (API_PATH)`
- Package script: `scripts/research_product_search.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `research_traffic_keyword`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST research_traffic_keyword.py (API_PATH)`
- Package script: `scripts/research_traffic_keyword.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `sif_asin_keywords`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST /api/v1/tools/research/sif/asinKeywords`
- Package script: `scripts/sif_asin_keywords.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `sif_asin_summary`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST /api/v1/tools/research/sif/asinSummary`
- Package script: `scripts/sif_asin_summary.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `sif_keyword_overview`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST /api/v1/tools/research/sif/keywordOverview`
- Package script: `scripts/sif_keyword_overview.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `sif_keyword_traffic`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST /api/v1/tools/research/sif/keywordSummary`
- Package script: `scripts/sif_keyword_traffic.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `market_product_detail`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST market_product_detail.py (API_PATH)`
- Package script: `scripts/market_product_detail.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `market_product_search`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `false`
- Method and gateway path: `POST market_product_search.py (API_PATH)`
- Package script: `scripts/market_product_search.py`
- Required inputs: `none cataloged`
- Optional inputs: `cliArgs`
### `upload_image`

- Execution mode: `gateway-script`
- Callable: `true`
- Mutation: `true`
- Gateway workflow: `POST /api/skill-asset/presign` -> `PUT <presigned HTTPS URL>` -> `POST /api/skill-asset/confirm`
- Upstream semantic path: `scripts/upload_image.py`
- Required inputs: `localImagePath`
- Presign payload: `fileName`, `contentType`, `fileSize`
- Confirm payload: `ossKey`, `expectedSize`, `expectedSha256`
- Output: confirmed `publicUrl` as `url`, plus `assetId`, `name`, `size`, and `ext`
- Security: send `NEXSCOPE_API_KEY` only to the two gateway endpoints. Do not send it to the presigned upload host, do not follow upload redirects, and do not derive the public URL from the presigned URL.

## Nexscope response envelope

These research endpoints return a platform object with numeric `code`, nullable `msg`, and business `data`. Only outer `code: 0` means success; `200`, string codes, missing codes, and HTTP 200 alone do not. A nonzero code is a platform error: show `msg` and do not interpret the payload as a successful result.

`msg` preserves the upstream message when available; Chinese messages are translated to English by Nexscope. A successful response without a message has `msg: null`. Do not infer success or retry behavior from the message text. On both success and failure, the direct fields `code`, `errcode`, `errorCode`, `msg`, `errmsg`, `message`, and `errorMsg` are removed from public `data`. Read the message only from outer `msg`; deeper business fields are preserved, including nested `code` and `status`.

Business field tables and abbreviated business examples below describe `data`, unless explicitly labeled as a complete platform response. For example, a business `products` field is at HTTP `data.products`, and a business `data` array is at HTTP `data.data`. The research endpoints already had this outer envelope; no additional wrapper is added.

```json
{"code":0,"msg":null,"data":{}}
```

Metadata includes string `ts` (epoch milliseconds), string `cost` (elapsed milliseconds, not credits), `time`, and nullable `traceId`. Handle network/HTTP failures before the platform code; gateway failures may not be platform JSON. Keep the existing billing-header guidance separate from elapsed time.

## Response and errors

Package scripts validate their arguments and write only the requested local artifact. Agent-guided operations report missing evidence instead of fabricating gateway responses.

## Example

```bash
python scripts/aba_query.py --help
# Run the selected local script with its documented arguments.

python scripts/upload_image.py --confirm --confirm-mutation /path/to/product.png
# The final URL comes from the confirm response.
```

Unavailable operations describe a missing approved connector and must not be rerouted to a direct provider host.

## API Key request rate and retries

All API Keys of one Nexscope user share the public API execution request-rate allowance, measured in any rolling 1-second window. The allowed RPS depends on that user's entitlements; it is not a universal 1 RPS. One Skill operation may issue multiple public API requests, each of which uses the allowance.

HTTP 429 with Nexscope outer code `13012` means request-rate exhaustion: honor the response's `Retry-After`. Outer code `13013` means concurrent-request exhaustion, not rate exhaustion; honor `Retry-After` when supplied. Check the HTTP status and outer JSON code separately. Do not automatically replay writes or requests with uncertain outcomes; first reconcile the operation's state.
