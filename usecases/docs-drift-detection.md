# Docs-Drift Detection

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#coding--engineering) · **Coding & Engineering**

| At a glance | Details |
| --- | --- |
| **Outcome** | A weekly report of merged code changes whose documentation was not updated. |
| **Requires** | Authenticated GitHub CLI with repository read access; messaging channel for delivery. |
| **Available** | Guide |
| **Validation** | Official blueprint reviewed; scheduled job not run. |
<!-- catalog-summary:end -->

**Class:** First-party demo · **Confidence:** High · **Demo status:** Official blueprint

## Pain Point

Code changes land without the matching documentation. Nobody notices until a user follows instructions that no longer work.

## What It Does

Each week Hermes lists recently merged pull requests, checks which touched documented areas, and reports those that did not update the matching page. It stays silent when everything is in sync.

It reports gaps only. It does not edit documentation or open pull requests.

## Setup

1. Authenticate the GitHub CLI with read access to the repository.
2. Write down which code paths map to which documentation pages.
3. Install the gateway so scheduled jobs run:

   ```bash
   gh auth status
   hermes gateway install
   ```

4. Create the job below and trigger it once to check the mapping.

## Prompts

Adapted from the official blueprint, with placeholders for your repository and paths:

```bash
hermes cron create "0 9 * * 1" \
  "Scan YOUR_ORG/YOUR_REPO for documentation drift.

1. Run: gh pr list --repo YOUR_ORG/YOUR_REPO --state merged --json number,title,files,mergedAt --limit 30
2. Filter to PRs merged in the last 7 days
3. For each merged PR, check if it modified:
   - API routes (src/api/) - may need docs/api.md
   - Config options (src/config/) - may need docs/configuration.md
4. Check if the matching docs page was updated in the same PR

Report any gaps where code changed but docs did not. If everything is in sync, respond with [SILENT]." \
  --name "Docs drift detection" \
  --deliver telegram
```

## Skills Needed

- Terminal tool and GitHub CLI
- Hermes cron
- A messaging gateway

## Notes

- Raise `--limit` if you merge more than 30 pull requests a week; otherwise some are never checked.
- A page updated in a separate pull request will be reported as a gap.
- Internal refactors cause false alarms. Tighten the path list instead of ignoring reports.
- For full code review, see [Scheduled PR review](github-pr-review-cron.md).

## Sources

- Official automation blueprints, "Docs Drift Detection": <https://hermesagent.com/docs/guides/automation-blueprints>
- Hermes cron documentation: <https://hermesagent.com/docs/user-guide/features/cron>
- Hermes Agent: <https://github.com/NousResearch/hermes-agent>
