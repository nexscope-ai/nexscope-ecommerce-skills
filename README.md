[![E-commerce Skills Banner](./banner.png)](https://www.nexscope.ai/?co-from=githubNS&utm_source=github&utm_medium=referral&utm_campaign=nexscope-ecommerce-skills&utm_content=readme_banner)

<div align="center">

<a href="https://www.nexscope.ai/?co-from=githubNS&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=nexscope-ecommerce-skills&amp;utm_content=official_website_button"><img src="./.github/visit-nexscope.svg" width="232" height="48" alt="Visit Nexscope.ai"></a>

# E-commerce Skills by Nexscope

**157 portable skills for ecommerce research, marketplace intelligence, product discovery, keyword analysis, trend research, sourcing, patent and trademark screening, multimodal tasks, and GEO workflows.**

[![Skills](https://img.shields.io/badge/skills-157-2563eb)](#all-157-skills)
[![skills.sh](https://skills.sh/b/nexscope-ai/nexscope-ecommerce-skills)](#quick-start)
[![License: Proprietary](https://img.shields.io/badge/license-proprietary-lightgrey)](#license)

For Amazon, TikTok Shop, Ozon, 1688, Shopify, Temu, Walmart, Shopee, Etsy, eBay, and more.

</div>

---

## Quick Start

### 1. Clone the collection

```bash
git clone https://github.com/nexscope-ai/nexscope-ecommerce-skills.git
cd nexscope-ecommerce-skills
```

### Updating existing installations

Use the directory and Skill name shown in the catalog for a new installation. Existing local copies can keep running. In a full checkout, former Python entry points forward to the current scripts. If you copy only one folder, use the current directory with its bundled scripts and references. The forwarding files alone are not complete Skills.

### 2. Install the skills you need

Preview every available skill with the Skills CLI:

```bash
npx skills add nexscope-ai/nexscope-ecommerce-skills --list
```

Install one skill:

```bash
npx skills add nexscope-ai/nexscope-ecommerce-skills --skill ecommerce-amazon-search
```

Each top-level `ecommerce-*` directory is an individual skill package. You can also copy a complete directory into the skills location used by your assistant. Keep its `SKILL.md`, scripts, references, assets, and manifest files together.

Example:

```bash
cp -R ecommerce-amazon-search <your-agent-skills-directory>/
```

You can also install the whole collection if your agent supports loading multiple skill directories from one repository. See the [external skills setup guide](https://www.nexscope.ai/help/skills-external-access?co-from=githubNS) for agent-specific instructions.

> **Naming update:** Earlier clones used dotted names such as `ecommerce.amazon-search`. Current Agent Skills-compatible names use hyphens, such as `ecommerce-amazon-search`. Replace old dotted directories instead of keeping both copies.

### 3. Configure API access

Most API-backed skills require these environment variables:

```bash
export NEXSCOPE_PROXY_BASE=https://api.nexscope.ai/
export NEXSCOPE_API_KEY=<your_api_key>
```

Get or manage an API key on the [Nexscope API Keys page](https://www.nexscope.ai/seller/api-access?co-from=githubNS). API calls may consume credits; check the selected skill's `SKILL.md` before running additional queries or retries.

### 4. Ask naturally

Examples:

> "Search Amazon US for wireless earbuds and show the current organic and sponsored results."

> "Find TikTok Shop beauty products with strong 30-day sales and at least a 10% commission rate."

> "Show Ozon products for this seller and summarize their pricing and sales metrics."

> "Search 1688 for visually similar suppliers using this product image."

> "Check this product image for similar design patents."

> "Score this product page for SEO and GEO readiness."

> "Evaluate whether AI search engines mention and recommend this product."

---

## Collection at a Glance

| Category | Skills |
|---|---:|
| Amazon Intelligence | 56 |
| TikTok Shop Intelligence | 23 |
| Ozon Intelligence | 13 |
| Patent, Trademark & Compliance | 26 |
| Public Social Research | 1 |
| 1688 Sourcing | 5 |
| Other Marketplaces & Storefronts | 23 |
| Web, Trends, Multimodal & GEO | 10 |
| **Total** | **157** |

---

## All 157 Skills

### Amazon Intelligence (56)

| Skill | What it does |
|---|---|
| [`amazon-store-aplus-content`](./ecommerce-amazon-store-aplus-content/) | Find and manage A+ content, media, ASIN associations, and submissions. |
| [`amazon-store-auth`](./ecommerce-amazon-store-auth/) | Generate a consent link and manage owned Seller Central connections. |
| [`amazon-store-catalog`](./ecommerce-amazon-store-catalog/) | Search the Amazon catalog and retrieve item information by ASIN. |
| [`amazon-store-customer-feedback`](./ecommerce-amazon-store-customer-feedback/) | Inspect review topics, review trends, and return insights. |
| [`amazon-store-external-fulfillment`](./ecommerce-amazon-store-external-fulfillment/) | Work with external fulfillment orders, shipments, returns, and inventory. |
| [`amazon-store-fba`](./ecommerce-amazon-store-fba/) | Review FBA inventory, eligibility, and supported legacy inbound operations. |
| [`amazon-store-feeds`](./ecommerce-amazon-store-feeds/) | Prepare, submit, and inspect Amazon feeds and their document records. |
| [`amazon-store-fulfillment-inbound`](./ecommerce-amazon-store-fulfillment-inbound/) | Plan and track FBA inbound shipments, packing, and transportation. |
| [`amazon-store-fulfillment-outbound`](./ecommerce-amazon-store-fulfillment-outbound/) | Review and manage outbound fulfillment orders, options, and invoice headers. |
| [`amazon-store-listings`](./ecommerce-amazon-store-listings/) | Inspect and manage listings and retrieve product type definitions. |
| [`amazon-store-orders`](./ecommerce-amazon-store-orders/) | Retrieve and manage supported Seller Central order operations. |
| [`amazon-store-pricing`](./ecommerce-amazon-store-pricing/) | Inspect pricing, competitive summaries, offers, and batch offer information. |
| [`amazon-store-report`](./ecommerce-amazon-store-report/) | Create and retrieve Amazon report metadata and document references. |
| [`amazon-store-uploads`](./ecommerce-amazon-store-uploads/) | Preview and confirm backend-managed Amazon resource uploads. |
| [`amazon-ads-sp-insights-report`](./ecommerce-amazon-ads-sp-insights-report/) | Create, poll, and download Sponsored Products audience and search-term impression-share reports using an authorized Amazon Ads connection. |
| [`amazon-ads-api-access`](./ecommerce-amazon-ads-api-access/) | Authorize Amazon Ads accounts and inspect connection and profile metadata. |
| [`amazon-ads-reporting-api`](./ecommerce-amazon-ads-reporting-api/) | Create, poll, resume, download, and save Amazon Ads v3 reports. |
| [`amazon-advertising-api`](./ecommerce-amazon-advertising-api/) | Authorize Amazon Ads accounts, manage SP, SB, and SD entities, and retrieve reports. |
| [`amazon-ads-manager`](./ecommerce-amazon-ads-manager/) | Read and mutate SP, SB, and SD campaigns, ad groups, ads, targeting, and budget rules. |
| [`amazon-alexa-search`](./ecommerce-amazon-alexa-search/) | Search Amazon Alexa shopping results. |
| [`amazon-asin-keywords`](./ecommerce-amazon-asin-keywords/) | Retrieve keywords associated with an Amazon ASIN. |
| [`amazon-asin-traffic-summary`](./ecommerce-amazon-asin-traffic-summary/) | Retrieve an Amazon ASIN traffic summary. |
| [`amazon-broad-product-search`](./ecommerce-amazon-broad-product-search/) | Search broadly for Amazon products. |
| [`amazon-category-lookup`](./ecommerce-amazon-category-lookup/) | Browse Amazon category nodes by parent identifier or search category metadata by name. |
| [`amazon-competitor-lookup`](./ecommerce-amazon-competitor-lookup/) | Look up competing Amazon products. |
| [`amazon-keyword-expansion`](./ecommerce-amazon-keyword-expansion/) | Expand an Amazon keyword. |
| [`amazon-keyword-intelligence`](./ecommerce-amazon-keyword-intelligence/) | Query Amazon keyword intelligence data. |
| [`amazon-keyword-overview`](./ecommerce-amazon-keyword-overview/) | Retrieve an overview for an Amazon keyword. |
| [`amazon-keyword-search-history`](./ecommerce-amazon-keyword-search-history/) | Retrieve historical Amazon keyword search volume. |
| [`amazon-keyword-share-of-voice`](./ecommerce-amazon-keyword-share-of-voice/) | Retrieve Amazon keyword share of voice. |
| [`amazon-keyword-summary`](./ecommerce-amazon-keyword-summary/) | Retrieve a summary for an Amazon keyword. |
| [`amazon-market-product-detail`](./ecommerce-amazon-market-product-detail/) | Retrieve Amazon marketplace product details. |
| [`amazon-market-product-search`](./ecommerce-amazon-market-product-search/) | Search for products in the Amazon marketplace. |
| [`amazon-market-research`](./ecommerce-amazon-market-research/) | Research an Amazon market. |
| [`amazon-market-statistics`](./ecommerce-amazon-market-statistics/) | Analyze Amazon market statistics. |
| [`amazon-niche-info`](./ecommerce-amazon-niche-info/) | Retrieve Amazon niche information. |
| [`amazon-niche-info-by-asin`](./ecommerce-amazon-niche-info-by-asin/) | Retrieve Amazon niche information by ASIN. |
| [`amazon-niche-info-by-keyword`](./ecommerce-amazon-niche-info-by-keyword/) | Retrieve Amazon niche information by keyword. |
| [`amazon-niche-reviews-by-keyword`](./ecommerce-amazon-niche-reviews-by-keyword/) | Retrieve Amazon niche reviews by keyword. |
| [`amazon-opportunity-report-by-keyword`](./ecommerce-amazon-opportunity-report-by-keyword/) | Retrieve Amazon opportunity reports by keyword. |
| [`amazon-opportunity-search-by-metrics`](./ecommerce-amazon-opportunity-search-by-metrics/) | Search Amazon opportunities by metrics. |
| [`amazon-policy-feed`](./ecommerce-amazon-policy-feed/) | Retrieve marketplace policy updates and full article details. |
| [`amazon-product-database`](./ecommerce-amazon-product-database/) | Query the Amazon product database. |
| [`amazon-product-database-search`](./ecommerce-amazon-product-database-search/) | Search the Amazon product database. |
| [`amazon-product-detail`](./ecommerce-amazon-product-detail/) | Retrieve Amazon product details. |
| [`amazon-product-discovery`](./ecommerce-amazon-product-discovery/) | Discover Amazon products. |
| [`amazon-product-history`](./ecommerce-amazon-product-history/) | Retrieve Amazon product history and product details. |
| [`amazon-product-price-series`](./ecommerce-amazon-product-price-series/) | Retrieve Amazon product price and metric series. |
| [`amazon-product-research-api`](./ecommerce-amazon-product-research-api/) | Route Amazon product research across market, keyword, competitor, trend, review, and profitability capabilities. |
| [`amazon-related-asins`](./ecommerce-amazon-related-asins/) | Retrieve Amazon ASINs related to an ASIN. |
| [`amazon-reviews-list`](./ecommerce-amazon-reviews-list/) | Retrieve Amazon product reviews. |
| [`amazon-sales-estimates`](./ecommerce-amazon-sales-estimates/) | Estimate historical daily sales for an Amazon product. |
| [`amazon-traffic-gap-analyst`](./ecommerce-amazon-traffic-gap-analyst/) | Analyze variant-aware traffic gaps with evidence-linked local HTML reports. |
| [`amazon-search`](./ecommerce-amazon-search/) | Search Amazon products. |
| [`amazon-search-by-image`](./ecommerce-amazon-search-by-image/) | Search for visually similar products on Amazon using an image across eight marketplaces. |
| [`amazon-traffic-keywords`](./ecommerce-amazon-traffic-keywords/) | Research Amazon traffic keywords. |

### TikTok Shop Intelligence (23)

| Skill | What it does |
|---|---|
| [`tiktok-product`](./ecommerce-tiktok-product/) | Search TikTok products and inspect details, trends, creators, videos, and related commerce data. |
| [`tiktok-shop`](./ecommerce-tiktok-shop/) | Search TikTok shops and inspect shop details, rankings, products, creators, and videos. |
| [`tiktok-creator`](./ecommerce-tiktok-creator/) | Search TikTok creators and inspect profiles, rankings, products, videos, and live streams. |
| [`tiktok-live`](./ecommerce-tiktok-live/) | Inspect TikTok live streams, rankings, and related products. |
| [`tiktok-video`](./ecommerce-tiktok-video/) | Search TikTok videos and inspect details, rankings, and related products. |
| [`tiktok-ads`](./ecommerce-tiktok-ads/) | Search TikTok ads and creatives and inspect details and related products. |
| [`tiktok-batch-product-detail`](./ecommerce-tiktok-batch-product-detail/) | Retrieve batch TikTok product details. |
| [`tiktok-creator-analytics`](./ecommerce-tiktok-creator-analytics/) | Retrieve TikTok creator rankings and creator-level analytics. |
| [`tiktok-creator-search-api`](./ecommerce-tiktok-creator-search-api/) | Search TikTok ecommerce creator rankings by market and date range. |
| [`tiktok-livestream-analytics`](./ecommerce-tiktok-livestream-analytics/) | Retrieve TikTok livestream rankings and livestream details. |
| [`tiktok-new-product-rank`](./ecommerce-tiktok-new-product-rank/) | Retrieve TikTok new-product rankings. |
| [`tiktok-product-analytics`](./ecommerce-tiktok-product-analytics/) | Retrieve TikTok product rankings and product details. |
| [`tiktok-product-analytics-api`](./ecommerce-tiktok-product-analytics-api/) | Retrieve price, sales, revenue, commission, lifecycle, and shop data for a TikTok product. |
| [`tiktok-product-discovery`](./ecommerce-tiktok-product-discovery/) | Discover TikTok products. |
| [`tiktok-product-search`](./ecommerce-tiktok-product-search/) | Search TikTok products. |
| [`tiktok-seller-detail`](./ecommerce-tiktok-seller-detail/) | Get detailed metrics and attributes for one TikTok Shop seller. |
| [`tiktok-shop-analytics`](./ecommerce-tiktok-shop-analytics/) | Retrieve TikTok shop rankings and shop details. |
| [`tiktok-shop-product-detail`](./ecommerce-tiktok-shop-product-detail/) | Retrieve TikTok Shop product details by product ID or URL. |
| [`tiktok-top-selling-products`](./ecommerce-tiktok-top-selling-products/) | Retrieve TikTok Shop top-selling product rankings. |
| [`tiktok-video-analytics`](./ecommerce-tiktok-video-analytics/) | Retrieve TikTok video rankings and video details. |
| [`tiktok-video-download-url`](./ecommerce-tiktok-video-download-url/) | Retrieve a TikTok video download URL. |
| [`tiktok-video-rank`](./ecommerce-tiktok-video-rank/) | Retrieve ranked TikTok videos by market, date, and ranking metric. |
| [`tiktok-video-search`](./ecommerce-tiktok-video-search/) | Search TikTok videos by market, creator, product, engagement, and publication filters. |

### Ozon Intelligence (13)

| Skill | What it does |
|---|---|
| [`ozon-brand-products`](./ecommerce-ozon-brand-products/) | Retrieve Ozon products for a brand. |
| [`ozon-category-products`](./ecommerce-ozon-category-products/) | Retrieve Ozon products for a category. |
| [`ozon-category-search`](./ecommerce-ozon-category-search/) | Search Ozon category products. |
| [`ozon-keyword-back-search`](./ecommerce-ozon-keyword-back-search/) | Find Ozon keywords associated with product SKUs. |
| [`ozon-keyword-mining`](./ecommerce-ozon-keyword-mining/) | Mine related Ozon search keywords. |
| [`ozon-market-keyword-search`](./ecommerce-ozon-market-keyword-search/) | Search Ozon marketplace keyword metrics. |
| [`ozon-product-detail`](./ecommerce-ozon-product-detail/) | Retrieve Ozon product details for one SKU per call. |
| [`ozon-product-detail-search`](./ecommerce-ozon-product-detail-search/) | Retrieve Ozon product detail history. |
| [`ozon-product-report-search`](./ecommerce-ozon-product-report-search/) | Search Ozon product reports. |
| [`ozon-product-search`](./ecommerce-ozon-product-search/) | Search Ozon products by keyword or product ID. |
| [`ozon-product-trend`](./ecommerce-ozon-product-trend/) | Retrieve daily Ozon product trends. |
| [`ozon-seller-products`](./ecommerce-ozon-seller-products/) | Retrieve Ozon products for a seller. |
| [`ozon-shop-search`](./ecommerce-ozon-shop-search/) | Search Ozon shops and seller metrics. |

### Patent, Trademark & Compliance (26)

| Skill | What it does |
|---|---|
| [`design-similarity-search`](./ecommerce-design-similarity-search/) | Find visually similar design registrations with optional semantic reranking, or retrieve exact registration details. |
| [`google-patent-search`](./ecommerce-google-patent-search/) | Search Google Patents by keyword and filters. |
| [`product-tro-detection`](./ecommerce-product-tro-detection/) | Assess product imagery for IP risk and screen print-on-demand artwork for similar IP and available TRO leads. |
| [`patent-abstract-image-data`](./ecommerce-patent-abstract-image-data/) | Retrieve patent abstract image data. |
| [`patent-cited-by`](./ecommerce-patent-cited-by/) | Retrieve patents that cite a specified patent. |
| [`patent-claims`](./ecommerce-patent-claims/) | Retrieve original patent claims and claim counts. |
| [`patent-claims-translation`](./ecommerce-patent-claims-translation/) | Retrieve translated patent claims. |
| [`patent-core-bibliography`](./ecommerce-patent-core-bibliography/) | Retrieve core patent bibliography data. |
| [`patent-description-data`](./ecommerce-patent-description-data/) | Retrieve original patent description data. |
| [`patent-description-data-translation`](./ecommerce-patent-description-data-translation/) | Retrieve translated patent description data. |
| [`patent-detailed-bibliography`](./ecommerce-patent-detailed-bibliography/) | Retrieve detailed patent bibliography data. |
| [`patent-fulltext-images`](./ecommerce-patent-fulltext-images/) | Retrieve patent full-text image data. |
| [`patent-family-data`](./ecommerce-patent-family-data/) | Retrieve patent family data. |
| [`patent-legal-status-data`](./ecommerce-patent-legal-status-data/) | Retrieve patent legal status data. |
| [`patent-references`](./ecommerce-patent-references/) | Retrieve references cited by a patent. |
| [`patent-search-api`](./ecommerce-patent-search-api/) | Search patents with Analytics query expressions and return matching patent identifiers and publication numbers. |
| [`patent-title-abstract-translation`](./ecommerce-patent-title-abstract-translation/) | Retrieve translated patent titles and abstracts. |
| [`copyright-detection`](./ecommerce-copyright-detection/) | Detect image copyright infringement risks by comparing against a database of registered copyrighted works. |
| [`detection-patent-design`](./ecommerce-detection-patent-design/) | Detect design patent infringement risks by comparing a product image against a global design patent database across more than 25 jurisdictions. |
| [`gun-parts-search`](./ecommerce-gun-parts-search/) | Check product images against a database of policy-violating items using visual similarity. |
| [`trademark-graphic-detection`](./ecommerce-trademark-graphic-detection/) | Detect graphic trademarks in product images by comparing against registered trademark databases across multiple regions. |
| [`text-trademark-detector`](./ecommerce-text-trademark-detector/) | Detect trademark risks in product titles and text. |
| [`trademark-text-detection`](./ecommerce-trademark-text-detection/) | Screen product text by jurisdiction and review the detector field reference. |
| [`utility-patent-detector`](./ecommerce-utility-patent-detector/) | Check products for utility patent similarity. |
| [`patent-image-search`](./ecommerce-patent-image-search/) | Search for visually similar design patents using an image, with country, legal status, and date filters. |
| [`utility-patent-image-search`](./ecommerce-utility-patent-image-search/) | Search for visually similar utility model patents using an image, with country, legal status, and date filters. |

These skills support research and screening workflows. Their results are not legal advice and do not replace review by a qualified intellectual property professional.

### Public Social Research (1)

| Skill | What it does |
|---|---|
| [`public-social-research`](./ecommerce-public-social-research/) | Look up public engagement, account activity, and business reviews across supported platforms. |

### 1688 Sourcing (5)

| Skill | What it does |
|---|---|
| [`1688-procurement`](./ecommerce-1688-procurement/) | Authorize your own 1688 buyer account and manage addresses, SKUs, order previews, confirmed orders, payments, logistics and invoices across 14 operations. |
| [`1688-product-detail`](./ecommerce-1688-product-detail/) | Retrieve 1688 product details by offer ID. |
| [`1688-product-billboard`](./ecommerce-1688-product-billboard/) | Retrieve 1688 bestseller ranking data. |
| [`1688-product-search`](./ecommerce-1688-product-search/) | Search 1688 products with sourcing and sales filters. |
| [`1688-search-by-image`](./ecommerce-1688-search-by-image/) | Search for visually similar products on 1688 using an image. |

### Other Marketplaces & Storefronts (23)

| Skill | What it does |
|---|---|
| [`ebay-search`](./ecommerce-ebay-search/) | Search eBay products and completed listings. The upstream sold-only filter is unavailable; completed listings are not verified sales. |
| [`etsy-category-search`](./ecommerce-etsy-category-search/) | Search Etsy marketplace categories. |
| [`etsy-product-detail`](./ecommerce-etsy-product-detail/) | Retrieve Etsy product details from a listing URL. |
| [`etsy-product-query`](./ecommerce-etsy-product-query/) | Query Etsy product listings and performance data. |
| [`etsy-store-query`](./ecommerce-etsy-store-query/) | Query Etsy stores and performance data. |
| [`mercado-market-intelligence`](./ecommerce-mercado-market-intelligence/) | Research Mercado Libre categories, products, trends, sellers, and reviews. |
| [`mercado-product-selection`](./ecommerce-mercado-product-selection/) | Research Mercado Libre products, catalogs, keywords, categories, trends, sellers, and reviews. |
| [`shopee-product-detail`](./ecommerce-shopee-product-detail/) | Retrieve Shopee product details from a product URL. |
| [`shopee-product-search`](./ecommerce-shopee-product-search/) | Search Shopee product information and metrics. |
| [`shopify-product-query`](./ecommerce-shopify-product-query/) | Query Shopify products with filters. |
| [`shopify-store-query`](./ecommerce-shopify-store-query/) | Query Shopify stores with filters. |
| [`temu-market-research`](./ecommerce-temu-market-research/) | Inspect Temu market trends, category opportunities, and sales distributions. |
| [`temu-product`](./ecommerce-temu-product/) | Search Temu products and inspect product details and recent history. |
| [`temu-search-by-image`](./ecommerce-temu-search-by-image/) | Find visually similar Temu products using the supported temporary image upload workflow. |
| [`temu-shop`](./ecommerce-temu-shop/) | Search Temu shops and inspect shop details and recent performance. |
| [`temu-category-search`](./ecommerce-temu-category-search/) | Search Temu categories. |
| [`temu-product-source-query`](./ecommerce-temu-product-source-query/) | Query Temu products for sourcing research. |
| [`temu-store-source-query`](./ecommerce-temu-store-source-query/) | Query Temu stores for sourcing research. |
| [`walmart-category-market`](./ecommerce-walmart-category-market/) | Analyze Walmart category market data. |
| [`walmart-keyword-research`](./ecommerce-walmart-keyword-research/) | Research Walmart keyword demand and competition. |
| [`walmart-product-analysis`](./ecommerce-walmart-product-analysis/) | Analyze Walmart product performance and details. |
| [`walmart-product-detail`](./ecommerce-walmart-product-detail/) | Retrieve Walmart product details. |
| [`walmart-search`](./ecommerce-walmart-search/) | Search Walmart products. |

### Web, Trends, Multimodal & GEO (10)

| Skill | What it does |
|---|---|
| [`geo-score-check`](./ecommerce-geo-score-check/) | Score an ecommerce URL for SEO and GEO readiness from crawlable evidence. |
| [`google-ai-mode-search`](./ecommerce-google-ai-mode-search/) | Search Google AI Mode results. |
| [`google-trends-by-keywords`](./ecommerce-google-trends-by-keywords/) | Retrieve Google Trends data for keywords. |
| [`google-trends-by-time`](./ecommerce-google-trends-by-time/) | Retrieve Google Trends data by time range. |
| [`multimodal-generate-image`](./ecommerce-multimodal-generate-image/) | Generate and edit images from text prompts and optional reference images. |
| [`multimodal-recognize-image`](./ecommerce-multimodal-recognize-image/) | Analyze images and extract information with multimodal AI recognition. |
| [`product-ai-visibility`](./ecommerce-product-ai-visibility/) | Evaluate product mentions and recommendation positions across AI search engines. |
| [`product-description-generator-api`](./ecommerce-product-description-generator-api/) | Generate ecommerce descriptions and other text asynchronously, and retrieve task results. |
| [`reverse-product-image-search-api`](./ecommerce-reverse-product-image-search-api/) | Find visual or keyword-derived competitors from a product image or URL. |
| [`web-search`](./ecommerce-web-search/) | Search the web for a keyword. |

---

## How Each Skill Works

Start with the selected directory's `SKILL.md`. It defines:

- when the skill should trigger;
- required and optional inputs;
- supported marketplaces, filters, and limits;
- the API endpoint or local workflow;
- safe handling for credits, retries, missing data, and errors;
- the expected output format.

Most API-backed packages also include:

```text
ecommerce-example-skill/
├── SKILL.md
├── manifest.json
├── references/
│   └── api.md
└── scripts/
    └── example_skill.py
```

Do not copy only `SKILL.md` when a package contains scripts, references, assets, configuration, or manifest files.

---

## Usage Notes

- **Evidence first:** Results depend on the data returned for the exact marketplace, keyword, product, seller, date range, and filters used.
- **No automatic extra spend:** Many API-backed skills instruct the agent not to retry with changed parameters or fetch additional pages without approval.
- **Marketplace differences:** Supported countries, domains, languages, currencies, and available fields vary by skill.
- **Image workflows:** Image-search and image-analysis skills may require an accessible image URL or the included upload helper.
- **Readiness is not visibility:** `ecommerce-geo-score-check` evaluates crawlable SEO/GEO readiness. It does not measure live AI mentions.
- **Time-bound AI results:** `ecommerce-product-ai-visibility` evaluates current AI responses; results can change as models and source content change.

---

## Troubleshooting

### Missing credentials

```text
NEXSCOPE_PROXY_BASE and NEXSCOPE_API_KEY are required
```

Set both environment variables in the same shell or runtime that launches the skill.

### Authentication or credit errors

Confirm that the API key is valid and that the account has enough credits for the requested call. Manage access on the [Nexscope API Keys page](https://www.nexscope.ai/seller/api-access?co-from=githubNS).

### Skill not detected

- Copy the complete `ecommerce-*` directory into the correct skills location.
- Keep the folder name unchanged.
- Restart or reload the agent if it discovers skills only at startup.
- Read the agent-specific [setup guide](https://www.nexscope.ai/help/skills-external-access?co-from=githubNS).

### Request or response details

Read the selected skill's `references/api.md` and script usage section. Parameters and supported marketplaces differ between skills.

---

## License

These skills are proprietary software owned by Nexscope. API-backed usage requires valid Nexscope access and may consume credits.

© 2026 Nexscope AI

---

Built by **[Nexscope](https://www.nexscope.ai/?co-from=githubNS)** — an ecommerce data and creative platform for marketplace research, online image and video generation, and developer integrations.
