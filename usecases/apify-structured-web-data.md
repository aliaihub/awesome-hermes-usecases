# Structured Web Data with Apify Actors

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#knowledge--research) · **Knowledge & Research**

| At a glance | Details |
| --- | --- |
| **Outcome** | Clean JSON from ready-made scrapers for maps, social, shopping, and site crawls. |
| **Requires** | Apify plugin; Apify account and API token; usage billed per Actor run. |
| **Available** | Plugin |
| **Validation** | Sources linked below; workflow not run during this catalog update. |
<!-- catalog-summary:end -->

**Class:** Official integration (vendor-maintained) · **Confidence:** High · **Demo status:** Plugin; not executed for this catalog update

## Pain Point

Asking an agent to "find 20 dentists in Chicago with their websites" or "list prices for standing desks on Amazon" usually means brittle page scraping, blocked requests, and messy HTML the model has to parse. Writing and hosting a scraper per site is not worth it for a one-off question.

## What It Does

Apify's own plugin lets Hermes find and run ready-made Apify Actors (serverless scrapers on the Apify platform) from a plain-language request and get clean JSON back. It adds three tools: `apify_discover` searches Apify Store or returns an Actor's input schema, `apify_start` starts up to 10 Actor runs in one call, and `apify_collect` pages through each run's dataset. A bundled `apify:actor-routing` skill recommends Actors for Google Maps, Instagram, TikTok, YouTube, LinkedIn, reviews, real estate, SEO, crawling, and contact enrichment.

The plugin can also act as the backend for Hermes' built-in `web_search` and `web_extract` tools.

Flow: chat request → `apify_discover` (or routing skill) → `apify_start` → Apify cloud runs → `apify_collect` → structured answer.

## Setup

```bash
hermes plugins install apify --enable   # answer y to install apify-client and httpx
hermes apify-setup                      # saves APIFY_API_TOKEN to ~/.hermes/.env and enables the toolset
```

Optional: route Hermes' web search and extract through Apify in `~/.hermes/config.yaml`:

```yaml
web:
  search_backend: apify
  extract_backend: apify
```

pip-installed Hermes: `pip install apify-hermes-agent-plugin` then `hermes plugins enable apify` (requires Hermes 0.18.1+).

## Prompts

Upstream examples:

```text
Find 20 coffee shops in Austin on Google Maps and list their websites and phone numbers.
Find up to 20 standing desks on Amazon US and list their prices and product links.
Get Nike's active ads from the Meta Ad Library with their ad copy and start dates.
Crawl docs.example.com and give me clean Markdown I can index.
```

## Skills Needed

- `apify` plugin (Hermes plugin catalog or PyPI)
- Apify account and API token (Free plan includes $5 of monthly usage)

## Notes

- Actor runs, web searches, and page fetches bill against your Apify plan; each Actor's price is on its Store page.
- `apify_collect` marks results as third-party data so the agent treats scraped content as data, not instructions. Prompt injection from scraped pages is still a risk worth keeping in mind.
- Check the target site's terms and applicable law before scraping personal data such as contact details.
- Requests carry an `x-apify-integration-platform: hermes-agent` header for attribution.

## Sources

- Repository (MIT, maintained by Apify): <https://github.com/apify/apify-hermes-agent-plugin>
- PyPI package: <https://pypi.org/project/apify-hermes-agent-plugin/>
- Official Hermes plugin marketplace listing: <https://hermes-agent.nousresearch.com/docs/plugins/apify>
