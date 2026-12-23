# Data-Broker Removal (unbroker)

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#personal-productivity) · **Personal Productivity**

| At a glance | Details |
| --- | --- |
| **Outcome** | Your exposed listings found, removal requests filed, and re-listings checked on a schedule. |
| **Requires** | Official unbroker skill; recorded consent; browser tools; optional email credentials or Browserbase. |
| **Available** | Skill |
| **Validation** | Official skill source reviewed; no broker requests were submitted. |
<!-- catalog-summary:end -->

**Class:** Official integration · **Confidence:** Medium-High · **Demo status:** Official optional skill

## Pain Point

People-search sites publish addresses, phone numbers, and relatives. Each has its own removal process, and listings often return.

## What It Does

The official `unbroker` skill scans broker sites, orders the removals so one request clears related sites where possible, submits them, and tracks each case for re-checking. Work a person must do, such as an ID check or phone call, is collected into one list at the end.

It covers US people-search sites first. It does not remove public court, voter, or property records.

## Setup

```bash
hermes skills install official/security/unbroker
```

Then ask Hermes to start. Underneath, the skill runs these commands from its own directory:

```bash
PDD="python scripts/pdd.py"
$PDD setup --auto
$PDD doctor
$PDD intake --full-name "Your Name" --email you@example.com --city "City" --state "ST" --consent
$PDD next <subject_id>
```

To approve each submission yourself, ask for `autonomy=assisted`. The default, `full`, treats the consent recorded at intake as permission for most opt-outs.

## Prompts

```text
Use the unbroker skill to remove my own information from data brokers.
Use assisted autonomy and confirm each submission with me.
Show me the exposure report before filing anything.
```

## Skills Needed

- `official/security/unbroker`
- Browser and web tools
- Hermes cron for re-scans
- Optional: SMTP/IMAP email access

## Notes

- Use it only for yourself or someone who has agreed. The skill refuses to act without recorded consent; do not record consent that was not given.
- Its working files hold the same personal data you are trying to remove. Protect the Hermes host and its backups.
- By default it files opt-outs even where no listing was confirmed, which shares your identifiers with that broker's official channel.
- California residents can use the state's single deletion request, which the skill surfaces.
- An independent [write-up](https://www.tonyreviewsthings.com/unbroker-hermes-agent-data-removal/) says live submissions were still being field-tested. It describes the tool but does not report its own run.

## Sources

- Official skill documentation: <https://hermesagent.com/docs/user-guide/skills/optional/security/security-unbroker>
- Third-party description: <https://www.tonyreviewsthings.com/unbroker-hermes-agent-data-removal/>
- Hermes Agent: <https://github.com/NousResearch/hermes-agent>
