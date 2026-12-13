# Catalog additions — December 12, 2026

Seven entries selected from a GitHub and web sweep for Hermes Agent projects, compared with the 82 entries at base commit `697314f`. A follow-up pass added six more (see below), bringing the catalog to 95. "New" means missing from this collection, not a claim that the underlying project was first released this month.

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


## Verification scope

All seven entries passed `scripts/verify-usecase.py --check all --ci` with a 100/100 green result; the reports are committed next to each page. The verifier now skips loopback URLs (`localhost`, `127.0.0.1`, `0.0.0.0`, `[::1]`), which previously counted config-example endpoints such as an OTLP collector address as dead sources.

`scripts/render-catalog.py --check` and `git diff --check` passed. The `tests/` suite fails identically on the unmodified base in this Windows environment (it shells out to `bash -n`), so it was not used as a signal here.

These checks establish source availability and catalog consistency. No plugins, apps, scrapers, or memory engines were installed or run for this documentation update.

## Follow-up pass: draft notes and leftover candidates

A second pass checked 20 candidates missing from the catalog: entries from local draft notes plus nine leftovers from the first sweep. Six were added:

| Entry | Primary evidence | Evidence boundaries |
| --- | --- | --- |
| [Icarus self-memory and training](../usecases/icarus-self-memory-training.md) | `esaradev/icarus-plugin` README; official Hermes marketplace listing | Fine-tuning sends exported session content to Together AI. |
| [Inkbox email, phone, and iMessage identity](../usecases/inkbox-email-phone-identity.md) | Inkbox-maintained `inkbox-ai/hermes-agent-plugin` README; official marketplace listing | Public reachability means inbound content is untrusted input. |
| [Named Chrome profile switching](../usecases/chrome-profiles-browser-switching.md) | `anpicasso/hermes-plugin-chrome-profiles` README; official marketplace listing | Relies on Hermes browser internals; compatibility range `>=0.23.1,<2.0.0`. |
| [Factonio feature → tested PR](../usecases/factonio-feature-to-tested-pr.md) | `omnim-ai/factonio` README and manual; official marketplace listing | Native Windows unsupported. Independence of Verify depends on using a different model vendor. |
| [Conduit desktop client](../usecases/conduit-desktop-client.md) | `kaishi00/hermes-conduit-desktop` README; project site | Computer control and the shared browser are opt-in and act as the user. |
| [Super Hermes prisms](../usecases/super-hermes-prism-analysis.md) | `Cranot/super-hermes` README; `Cranot/agi-in-md` research repo | No non-GitHub source found, so the verifier scores it yellow (50/100). Performance figures are the author's own AI-judged runs. |

Not added:

- **Need a non-GitHub source:** `FahrenheitResearch/hermes-weather-plugin` (50★, last pushed April), `ateymoori/pomelu`, `robertlmann02/nextcloud-talk-hermes-bridge`, `stepanov1975/hermes-local-knowledge`, and `BruceLanLan/hermes-google-workspace` (already in the backlog). The marketplace's `google-workspace` listing points to a different project, `francoleff/google-workspace-hermes`, which may be the better Google Workspace candidate.
- **Hermes is one of several supported agents:** `p697/clawket`, `unmodeled-tyler/vessel-browser`, `zhangqi444/open-forge`, `aiconnai/agentshield`.
- **Do not qualify:** `JackTheGit/hermesctl` (repository not found), `srinitude/pi-until-done` (no Hermes integration), `smixs/autograph` (generic skills.sh mention only), and two draft entries with no repository link (Skill Factory; a `stephenschoettler` lossless-context plugin, whose pattern LCM-X covers).

All six additions pass `scripts/verify-usecase.py --check all --ci`: five at 100/100 green, Super Hermes at 50/100 yellow. Catalog render check and `git diff --check` pass. Nothing was installed or run.
