# Unverified Backlog

This file tracks use cases that have been proposed but don't yet meet the evidence bar defined in [CONTRIBUTING.md](../CONTRIBUTING.md). They live here — not in the main catalog — until we can point to a primary source.

An entry gets promoted to [`/usecases`](../usecases/) once one of the following exists:

- Official Hermes docs, repo, or release notes that cover the pattern.
- An official Nous Research companion repo or blog post.
- A GitHub issue or PR with concrete deployment details.
- A first-person third-party blog post or repo that explicitly shows Hermes in the architecture.

## Current backlog

The entries below are derived from the initial fact-check of candidate sources. Each row names what would need to land for the entry to move into the verified catalog.

| Candidate | Why it's here | What would promote it |
| --- | --- | --- |
| **Telegram universal interface** | Pattern is real, but early sourcing was mostly social posts rather than docs. | Re-source to the official Telegram gateway docs and the team-telegram tutorial. Likely promotable today — see the existing [Team Telegram Assistant](../usecases/team-telegram-assistant.md) entry. |
| **Zouroboros swarm bridge** | Third-party integration, early sourcing was light. | A repo that explicitly shows Hermes bridging, plus a README describing the architecture. Would come in as ecosystem integration, medium confidence. |
| **YantrikDB memory engine plugin** | Possible ecosystem plugin, but the original reference didn't clearly target Hermes. | A plugin repo that names Hermes as the integration target, with install steps that drop into `~/.hermes/plugins/`. |
| **Obsidian LLM wiki** | Interesting pattern, but was sourced from X only in the initial bundle. | Replace with the eBourgess "intent-to-artifacts" blog and official sessions/memory docs. Partially covered already by [Intent-to-Artifacts Workflow](../usecases/intent-to-artifacts.md); a dedicated Obsidian variant needs its own first-person source. |
| **Multi-agent code review pipeline** | Marketing-style summary, not a verified field deployment. | A blog post or repo describing a real multi-agent pipeline built on top of the [PR review tutorials](../usecases/github-pr-review-cron.md), with actual team usage evidence. Until then, the official PR review demos stand on their own. |
| **Daily standup automation / Company Brain Kit** | Primary evidence now exists: [Sanjay Shankar's first-person guide](https://sanjayshankar.me/ai-company-brain-5-step-guide/) and [public Hermes kit](https://github.com/sanjuacodez/company-brain-kit), with standup parsing, JSON storage, reporting skills, and schedules. The repo has 2 stars as checked on 2026-10-08, below the 10-star threshold; it is older than the 48-hour nascent window. | Promote after the repo clears the star gate and its setup is checked against current Hermes skill discovery. The kit ships flat `.skill.md` files; current Hermes discovers skill directories containing `SKILL.md`. See [October research](new-usecases-2026-10-08.md). |
| **Daily business intelligence** | Same as above — a prompt variation on the briefing pattern, not a standalone verified deployment. | Primary evidence of a team using it. |
| **Competitor price monitoring** | Works as a prompt pattern for [Zero-Token Notifications](../usecases/zero-token-notifications.md), but no one has publicly documented running it long-term. | A write-up (blog, issue, repo) showing it deployed. |
| **Other "Community Build" / X-only entries** | Couldn't be cross-checked against docs, companion repos, or first-person write-ups. | Any primary source pointing to the pattern. |
| **Auto-update docs on refactor** | [Docs-drift detection](../usecases/docs-drift-detection.md) now covers finding the gaps. Writing the documentation change and opening a pull request is still unverified. | A first-person write-up or public repo showing Hermes proposing documentation changes for review. |
| **Competitor price monitoring** | Submission cited a fabricated URL; pattern already covered by [Zero-Token Notifications](../usecases/zero-token-notifications.md). | A first-person write-up that extends the zero-token pattern with browser automation, posted publicly. |
| **Daily business intelligence** | Submission cited a fabricated URL; pattern is a Daily Briefing variant. | A first-person write-up of someone running this against Stripe/GA for real, not a re-skinned tutorial. |
| **AI executive team on Discord** | Reopened December 22, 2026: the April rejection wrongly treated profiles as non-Hermes. `wanikua/become-ceo` still needs checking as a real Hermes deployment. | A README in the referenced repo that names Hermes and shows how its profiles, gateway, or skills are configured. |
| **Offline Raspberry Pi / edge inference** | [Raspberry Pi host](../usecases/raspberry-pi-host.md) now covers Hermes on a Pi with a cloud model. Fully local inference on the Pi is still unverified. | A first-person write-up naming the board, local model, and measured performance. |
| **Sim (visual workflow engine) × Hermes** | Sim is a real project but the submission didn't document the Hermes integration path. | A write-up showing Sim's MCP export consumed by Hermes as an MCP server, with config and a concrete use case. |
| **Google Workspace Orchestration** | Public Hermes-compatible repo exists, but `BruceLanLan/hermes-google-workspace` is currently below the catalog's GitHub star threshold. | Promote once the repo clears the 10-star gate, or submit under a PR explicitly labeled `nascent` with current maintainer context. |
| **WhyBuddy (product rehearsal engine)** | Real repo, `xiaojilele-glitch/WhyBuddy`, 349★ — description names a "universal product spec & rehearsal engine" but does not name Hermes in the short description. | A README read confirming Hermes is the substrate (gateway/skills/delegation), then a usecase file. Star gate already cleared. |
| **Aether-desktop-orchestrator (multi-AI desktop automation)** | Real repo, `pnganga813-commits/Aether-desktop-orchestrator`, 74★ — description tags it "Hermes Agent 2026: Multi-AI Desktop Automation Platform" using computer-use. | A README read confirming the Hermes integration path (computer-use skill usage), then a usecase file. Star gate cleared. |
| **Hermux: Hermes on-device on Android** | Real repo, `omarqaterge/hermes-mobile-app`, 177★ as checked on 2026-12-12; README shows Hermes running in Termux with Shizuku-based app control. The only other evidence found was an X demo video, so it scored red (40/100) on the source verifier. | A non-GitHub primary source (first-person write-up, docs page, or an official marketplace/F-Droid listing) that still resolves. Draft notes are in [December research](new-usecases-2026-12-12.md). |
| **Meal Manager (fridge-aware dinner planning)** | Real Hermes plugin, `sergiparpal/meal-manager`, 11★ as checked on 2026-12-12, but not in the official Hermes marketplace and no independent write-up was found; scored red (40/100). | An official marketplace listing or a first-person write-up of using it with Hermes. |

See the triage files for full rationale:
- [`submissions-triage-2026-04.md`](./submissions-triage-2026-04.md) — first batch (20 candidates)
- [`submissions-triage-2026-04-batch2.md`](./submissions-triage-2026-04-batch2.md) — second batch (6 candidates)

## How to promote an entry

If you find primary evidence for anything above, open a PR that:

1. Adds a proper use case file under `/usecases/` following the template in [CONTRIBUTING.md](../CONTRIBUTING.md).
2. Adds a row in the appropriate category table in [README.md](../README.md).
3. Removes the row from this file.

## How to add a new unverified entry

If you want to track a candidate that doesn't yet meet the bar, open a PR that adds a row here with:

- The candidate name
- A one-sentence reason it's here (what's missing)
- The minimum evidence that would promote it

Keeping the backlog visible is part of the point. Things get picked up faster when they're listed somewhere.
