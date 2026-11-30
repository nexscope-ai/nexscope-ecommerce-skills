# Public Social Research API

| Operation | Nexscope REST path |
|---|---|
| `facebook-engagement-stats` | `POST /facebook/engagementStats` |
| `instagram-engagement-stats` | `POST /instagram/engagementStats` |
| `pinterest-pin-comments` | `POST /pinterest/pinComments` |
| `pinterest-profile` | `POST /pinterest/profile` |
| `pinterest-engagement-stats` | `POST /pinterest/engagementStats` |
| `reddit-user-profile` | `POST /reddit/userProfile` |
| `reddit-engagement-stats` | `POST /reddit/engagementStats` |
| `reddit-user-activity` | `POST /reddit/userActivity` |
| `threads-engagement-stats` | `POST /threads/engagementStats` |
| `tiktok-engagement-stats` | `POST /tiktok/engagementStats` |
| `trustpilot-business-reviews` | `POST /trustpilot/businessReviews` |
| `trustpilot-business-profile` | `POST /trustpilot/businessProfile` |
| `trustpilot-business-search` | `POST /trustpilot/businessSearch` |
| `x-engagement-stats` | `POST /x/engagementStats` |
| `youtube-engagement-stats` | `POST /youtube/engagementStats` |

The top-level `target` is required. The operation's `options` schema defines allowed filters and continuation fields. Use the documented cursor value without modification. Trustpilot review topics accept up to ten identifiers. Read business content at `data.data`. `data.data: null` is a valid no-data outcome. `data.pointCost` is the provider metering receipt rather than a Nexscope credit total. The response fixtures show no-data format; nonempty live samples remain unverified.

Each operation in `api.json` includes its request schema, response schema, sample request, and illustrative response. These examples describe the contract and never confirm a live result.

## Authentication and errors

Read `NEXSCOPE_API_KEY` and `NEXSCOPE_PROXY_BASE` from the environment. The default base is `https://api.nexscope.ai`. Invoke the Nexscope REST API with a Bearer API key. Keep credentials out of request files, commands and artifacts. Invoking the Skill consumes credits.

Preview with the package script first. Append `--execute` only for an approved request. Each invocation sends one request. If a call times out or returns a malformed response, reconcile the outcome before sending it again.

HTTP 401 means Nexscope authentication failed. HTTP 402 means insufficient credits. HTTP 429 requires honoring `Retry-After` when supplied. Outer numeric `code: 0` indicates platform success; use the operation's data checks before reporting a result. Outer `cost` is elapsed time. The full response and available billing headers are retained in the result artifact with credentials removed.
