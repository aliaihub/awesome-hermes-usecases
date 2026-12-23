# Family Budget Bot (WhatsApp)

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#personal-productivity) · **Personal Productivity**

| At a glance | Details |
| --- | --- |
| **Outcome** | Card charges sorted by category, with budget questions answered in a family WhatsApp chat. |
| **Requires** | Android phone with forwarded card SMS alerts; webhook endpoint with TLS; WhatsApp number; custom Python tools. |
| **Available** | Case study |
| **Validation** | First-person architecture write-up reviewed; no code repository is linked and the workflow was not run. |
<!-- catalog-summary:end -->

**Class:** Independent deployment · **Confidence:** Medium-High · **Demo status:** First-person case study; code not linked

## Pain Point

A paper budget is out of date as soon as someone pays by card, and few families all keep a budgeting app current.

## What It Does

Maish Saidel-Keesing replaced a paper budget with a WhatsApp bot running as its own Hermes profile, with its own gateway and phone number.

```text
Card SMS → Android phone (IFTTT) → Caddy with TLS → Hermes webhook on localhost
        → Python parses, removes duplicates, categorizes → SQLite
        → WhatsApp replies and scheduled reports
```

The key rule: **the model interprets messages and guesses merchant categories; Python does all the math.** The model passes tool output on word for word.

The budget profile has nine budget tools over MCP and no shell, file, browser, or memory access. Hermes cron runs a weekly report, a cycle summary, and a nightly backup.

## Setup

The author describes about 1,800 lines of Python and 1,000 lines of tests, but links no repository. To build something similar:

1. Create a separate profile and pair a dedicated number:

   ```bash
   hermes profile create budget
   hermes -p budget whatsapp
   ```

2. Forward only the card issuer's SMS alerts to a signed HTTPS webhook. Limit the path and request size.
3. Parse and store charges in code, with tests for duplicates and refunds.
4. Expose narrow tools over MCP, such as "category total" and "recategorize charge". Remove every other toolset from the profile.
5. Allow only family members' numbers.

## Prompts

The author's prompts are not published. An adaptation of the stated rule:

```text
Use the budget tools for every number. Never calculate, round, or estimate.
Repeat tool results exactly. If a merchant's category is unclear, suggest one
and ask before saving it.
```

## Skills Needed

- Separate Hermes profile with the WhatsApp gateway
- Webhook gateway and Hermes cron
- Custom MCP server for the budget database

## Notes

- The author hit an allowlist that silently dropped messages because it was read only from an environment variable. Test with every family member.
- Hermes tool search hid the MCP tools at first, and webhook deliveries were not visible to the chat session.
- The agent once used an already connected IFTTT server without asking. Give the profile only the connections it needs.
- Make sure the SMS rule cannot forward bank security codes.
- Hermes' built-in WhatsApp bridge is unofficial and carries some risk of account restrictions, so use a dedicated number.

## Sources

- First-person write-up: <https://blog.technodrone.cloud/2026/09/family-budget-whatsapp-bot.html>
- Hermes WhatsApp documentation: <https://hermesagent.com/docs/user-guide/messaging/whatsapp>
- Hermes profiles: <https://hermesagent.com/docs/user-guide/profiles>
- Hermes Agent: <https://github.com/NousResearch/hermes-agent>
