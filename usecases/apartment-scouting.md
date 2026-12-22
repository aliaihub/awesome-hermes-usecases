# Apartment scouting with a daily Hermes job

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#personal-productivity) · **Personal Productivity**

| At a glance | Details |
| --- | --- |
| **Outcome** | A daily Hermes job that turns rental alerts into a scored short list for human review. |
| **Requires** | Hermes Agent; Himalaya email skill; dedicated inbox for rental alerts; Maps and browser tools; cron; custom apartment-scout skill. |
| **Available** | Case study |
| **Validation** | Primary source is a first-person write-up with setup, prompts, rubric, and a video walkthrough; the author's inbox and filters are private and the workflow was not independently re-run for this catalog. |
<!-- catalog-summary:end -->

**Class:** Independent deployment · **Confidence:** Medium-High · **Demo status:** Case study

## Pain Point

Apartment hunting burns time in a predictable way: scrolling several sites, reopening the same listings, and spending ten minutes on a place before noticing a bad commute, missing outdoor space, or an outdated interior. Saved searches help with discovery, but they do not say which apartments are worth attention.

## What It Does

Hermes turns rental alerts into a daily short list, while the human keeps the decision about what to tour.

```text
Saved searches on rental sites
            ↓
Alerts arrive in the agent's inbox
            ↓
Himalaya reads the messages
            ↓
Hermes verifies and scores each listing
            ↓
A daily cron job sends the short list
            ↓
The human decides what deserves a tour
```

The workflow separates discovery, filtering, and judgment:

- Zillow and Trulia saved-search alerts supply new inventory.
- A dedicated inbox gives the agent a clean input stream.
- [Himalaya](https://github.com/pimalaya/himalaya) lets Hermes read the alert emails.
- A custom `apartment-scout` skill holds the filters, scoring rubric, freshness and duplicate rules, and report format.
- Maps and browser tools check commute, listing status, and photos.
- A [Hermes cron](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron) job runs it every morning.
- The human chooses who to contact and what to tour.

## Setup

1. Create saved searches on Zillow and Trulia with immediate alerts, and have them delivered to a dedicated agent-facing Gmail inbox rather than a personal inbox.
2. Install the Himalaya and Maps skills, and let Hermes handle the routine setup. The author stops when authentication requires a human.
3. Create the `apartment-scout` [skill](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills) with the target areas and commute anchor, budget and hard constraints, bedrooms/bathrooms/property type, parking/laundry/pets/outdoor space, the weighted rubric, freshness and duplicate rules, the report format, and a boundary against contacting anyone without approval.
4. Schedule a daily Hermes cron job at 8:00 that reads alerts from the previous 24 hours and sends only unseen, strong candidates.

The published weighted rubric:

| Factor | Weight |
|---|---:|
| Location and commute | 25 |
| Interior quality and brightness | 20 |
| Property type and layout | 15 |
| Price and value | 15 |
| Outdoor space | 10 |
| School fit | 10 |
| Hidden-concern risk | 5 |

Hard constraints (absolute budget ceiling or a required feature) can reject a listing immediately; everything else contributes to the score. Fit is kept separate from confidence: a 92/100 fit can still carry medium confidence when a page was blocked or school information is unclear.

## Prompts

The skill contract included a per-listing sequence and output boundary:

```markdown
For each unseen listing:
- Extract the address, rent, beds, baths, square footage, and URL.
- Deduplicate by normalized address.
- Verify that the listing still appears active.
- Estimate the commute.
- Inspect available photos.
- Score the listing against my rubric.
- Report missing or uncertain information separately.

Return only strong new candidates, ordered by score.
Include the facts, fit score, confidence, reasons it fits, concerns,
source URL, and recommended next action.

Do not contact landlords, submit applications, or schedule tours.
```

The cron prompt was kept deliberately thin, with scheduling in cron and judgment in the skill:

```text
Every morning at 8:00, read apartment alerts from the previous 24 hours.
Use the apartment-scout, Himalaya, and Maps skills. Process only unseen
listings and send me one report with the strongest candidates.

Do not contact anyone or schedule anything.
```

## Skills Needed

- Hermes Agent with persistent sessions and skills
- Himalaya email skill and a dedicated inbox
- Maps and browser tools
- Hermes cron
- Custom `apartment-scout` skill holding the rubric and output contract

## Notes

- The same pattern generalizes: `Collect → Normalize → Enrich → Score → Filter → Deliver → Decide`.
- The agent does not contact landlords, submit applications, or schedule tours; those remain human steps.
- The inbox, saved searches, filters, and scoring weights are the author's private configuration. There is no packaged repository to install.
- Change the skill when you see a repeated failure mode (for example, an older kitchen weighting too heavily or bad commutes slipping through).

## Sources

- Primary source — first-person write-up with architecture, rubric, prompts, and results: <https://notesfromtheloop.com/blog/hermes-workflow-apartment-scouting/>
- Video walkthrough: <https://www.youtube.com/watch?v=tp7cCsQkD7k>
- Hermes Agent: <https://github.com/NousResearch/hermes-agent>
- Hermes cron documentation: <https://hermes-agent.nousresearch.com/docs/user-guide/features/cron>
- Hermes skills documentation: <https://hermes-agent.nousresearch.com/docs/user-guide/features/skills>
- Himalaya email CLI: <https://github.com/pimalaya/himalaya>
