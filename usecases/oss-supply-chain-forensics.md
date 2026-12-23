# Open-Source Supply-Chain Forensics

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#infrastructure--security) · **Infrastructure & Security**

| At a glance | Details |
| --- | --- |
| **Outcome** | An evidence-cited report on suspicious commits, deleted activity, or a possible repository compromise. |
| **Requires** | Official oss-forensics skill; Git and GitHub API access; optional Google Cloud BigQuery access. |
| **Available** | Skill |
| **Validation** | Official skill source reviewed; no investigation was run. |
<!-- catalog-summary:end -->

**Class:** Official integration · **Confidence:** Medium-High · **Demo status:** Official optional skill

## Pain Point

When a dependency may be compromised, the evidence is spread across Git history, the GitHub API, and web archives. Force-pushes and deleted pages can hide parts of it.

## What It Does

The official `oss-forensics` skill runs a seven-phase investigation. Sub-agents each work from one source:

1. Local Git history, including dangling commits
2. The GitHub REST API
3. Wayback Machine snapshots
4. GitHub Archive through BigQuery
5. Public lookups on known indicators

It compares the sources for gaps, forms hypotheses, tries to disprove them, and writes a report in which claims must cite an evidence ID.

## Setup

```bash
hermes skills install official/security/oss-forensics
```

For the GitHub Archive step, authenticate Google Cloud. Without it, that step is skipped and noted in the report.

```bash
gcloud auth application-default login
```

Run investigations in an isolated terminal backend, such as Docker, with no production credentials.

## Prompts

```text
Use the oss-forensics skill to investigate OWNER/REPO for a possible
supply-chain compromise between 2026-11-01 and 2026-11-30.
Do static analysis only. Do not run code from the repository.
Label anything unconfirmed as [HYPOTHESIS].
```

## Skills Needed

- `official/security/oss-forensics`
- Terminal, web, file, and delegation tools
- Optional: BigQuery

## Notes

- Never run code from the repository under investigation.
- BigQuery can be expensive. The skill requires a dry-run cost estimate before each query.
- Unsigned commits and force-pushes are common in healthy projects. They are leads, not proof.
- Have a person review the report before naming anyone. A wrong public accusation does real harm.
- No independent account of this skill being used in a real incident was found.
- For testing systems you own, see [Authorized testing with Kali](autonomous-penetration-testing.md).

## Sources

- Official skill documentation: <https://hermesagent.com/docs/user-guide/skills/optional/security/security-oss-forensics>
- Hermes Agent: <https://github.com/NousResearch/hermes-agent>
