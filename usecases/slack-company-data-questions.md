# Company Data Questions in Slack

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#business--administration) · **Business & Administration**

| At a glance | Details |
| --- | --- |
| **Outcome** | Plain-language answers from company data sources for teammates who do not write SQL. |
| **Requires** | Slack gateway; OneQuery and its Hermes skill, or your own read-only connections; data source credentials. |
| **Available** | Guide |
| **Validation** | A brief first-person report and a separate OneQuery tutorial reviewed; queries not run. |
<!-- catalog-summary:end -->

**Class:** Independent deployment · **Confidence:** Medium · **Demo status:** Setup tutorial plus short field report

## Pain Point

Simple questions, such as last month's active users, wait for someone who can write SQL or knows which dashboard to trust.

## What It Does

One Hacker News commenter reports connecting a company Hermes agent to BigQuery, Stripe, and Amplitude so nontechnical teammates can answer their own data questions in Slack. They say it works well, but give no setup details.

A separate tutorial shows one way to build it. OneQuery holds the credentials and runs the queries, and Hermes calls it through a skill. The tutorial connects Supabase and Amplitude.

## Setup

1. Connect Hermes to Slack using the [official guide](https://hermesagent.com/docs/user-guide/messaging/slack) and set `SLACK_ALLOWED_USERS`.
2. Install OneQuery and add data sources in its Integrations tab:

   ```bash
   curl -fsSL https://onequery.dev/install.sh | sh
   onequery onboard
   ```

3. Review the community skill, then install it:

   ```bash
   hermes skills install skills-sh/wordbricks/skills/onequery-cli
   ```

   The tutorial adds `--yes --force`. Leave those off so you can see any scan warning.

4. Connect each source with a read-only account limited to the tables people need.

## Prompts

The tutorial's example:

```text
Report DAU and retention for the exam page over the last 30 days.
```

A useful standing instruction, added here:

```text
With every answer, state the source, date range, metric definition, and the
query you ran. If a metric has more than one definition, ask which one.
```

## Skills Needed

- Slack gateway
- OneQuery skill, or MCP servers for your data sources

## Notes

- Enforce read-only access in the database, not in the prompt.
- Everyone who can message the bot can see what its account can see. Exclude salaries and customer personal data.
- A wrong answer can look convincing. Compare common metrics with a trusted dashboard first.
- Cap BigQuery cost with quotas or a maximum-bytes-billed limit.
- The tutorial does not say whether its author is connected to OneQuery.

## Sources

- First-person report: <https://news.ycombinator.com/item?id=48587502>
- Setup tutorial: <https://dev.to/siisee11/analysis-internal-data-safely-with-hermes-agent-and-onequery-18fg>
- Hermes Slack documentation: <https://hermesagent.com/docs/user-guide/messaging/slack>
- Hermes Agent: <https://github.com/NousResearch/hermes-agent>
