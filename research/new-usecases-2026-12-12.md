# Catalog additions — December 12, 2026

Seven entries selected from a GitHub and web sweep for Hermes Agent projects, compared with the 82 entries at base commit `697314f`. These additions bring the catalog to 89. "New" means missing from this collection, not a claim that the underlying project was first released this month.

The sweep covered GitHub repository searches (`hermes-agent`, `hermes agent plugin`, `hermes-agent skill`, `hermes-agent mcp`, and related terms, 10★ minimum) and web searches for independent write-ups. Candidates were kept only when the README names Hermes Agent as the integration target and gives concrete install steps.

| Entry | Primary evidence | Evidence boundaries |
| --- | --- | --- |
| [Cited Markdown memory (GBrain)](../usecases/gbrain-cited-markdown-memory.md) | `garrytan/gbrain` README and its Hermes MCP registration guide (`docs/mcp/HERMES.md`) | Multi-agent memory project, not Hermes-specific. Benchmark wins and losses are the project's own evals. |
| [Lossless context engine (LCM-X)](../usecases/lcm-x-lossless-context.md) | `electricsheephq/lcm-x` README; official Hermes marketplace listing | v0.24.0 renamed the plugin (`hermes-lcm-x` / `lcm-x`), a breaking change for older installs. Benchmark placements are contributor-run. |
| [OpenTelemetry run tracing](../usecases/hermes-otel-tracing.md) | `briancaffey/hermes-otel` README and docs site; official Hermes marketplace listing | Default `content_capture: full` exports full prompts and responses to configured backends. |
| [Structured web data (Apify)](../usecases/apify-structured-web-data.md) | Apify-maintained `apify/apify-hermes-agent-plugin` README; PyPI package; official Hermes marketplace listing | Actor runs bill against the user's Apify plan. Scraping legality depends on the site and data. |
| [Parallel coding lanes (oh-my-hermes)](../usecases/oh-my-hermes-parallel-lanes.md) | `rlaope/oh-my-hermes` README and installation guide; project site | Unofficial layer. Per-lane model cost depends on the user's chains. |
| [iPhone and Apple Watch client (Conduit)](../usecases/conduit-iphone-watch-client.md) | `kaishi00/hermes-conduit` README, notifier plugin repo, App Store listing, project site | Community app. Push notifications use a relay; phone-data features are opt-in. |
| [One post → eight platforms (PostKitty)](../usecases/postkitty-cross-platform-posts.md) | `mertkayacs/postkitty` README; PyPI package; official Hermes marketplace listing | Produces files only; never posts, uploads, or schedules. |

## Backlog additions

Two real Hermes projects were drafted but held back because the only evidence found was the GitHub repo itself (plus, for Hermux, an X demo), which scores red on the source verifier:

- **Hermux** (`omarqaterge/hermes-mobile-app`): Hermes running in Termux on Android with Shizuku-based app control.
- **Meal Manager** (`sergiparpal/meal-manager`): fridge-aware dinner planning plugin.

Both are listed in [`unverified.md`](unverified.md) with what would promote them.

Other candidates seen but not added this round, for a later pass: `kaishi00/hermes-conduit-desktop`, `p697/clawket`, `ateymoori/pomelu`, `robertlmann02/nextcloud-talk-hermes-bridge` (overlaps the existing Nextcloud entry), `anpicasso/hermes-plugin-chrome-profiles`, `stepanov1975/hermes-local-knowledge`, `inkbox-ai/hermes-agent-plugin`, `omnim-ai/factonio`, and `aiconnai/agentshield`.

## Verification scope

All seven entries passed `scripts/verify-usecase.py --check all --ci` with a 100/100 green result; the reports are committed next to each page. The verifier now skips loopback URLs (`localhost`, `127.0.0.1`, `0.0.0.0`, `[::1]`), which previously counted config-example endpoints such as an OTLP collector address as dead sources.

`scripts/render-catalog.py --check` and `git diff --check` passed. The `tests/` suite fails identically on the unmodified base in this Windows environment (it shells out to `bash -n`), so it was not used as a signal here.

These checks establish source availability and catalog consistency. No plugins, apps, scrapers, or memory engines were installed or run for this documentation update.
