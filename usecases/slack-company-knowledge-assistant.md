# Company-Knowledge Slack Assistant

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#business--administration) · **Business & Administration**

| At a glance | Details |
| --- | --- |
| **Outcome** | A private Slack assistant that answers from curated company documents with restricted tools. |
| **Requires** | Linux server; Slack app with Socket Mode; Tailscale; curated Markdown company documents. |
| **Available** | Case study |
| **Validation** | First-person setup guide reviewed; the company documents are private and the deployment was not reproduced. |
<!-- catalog-summary:end -->

**Class:** Independent deployment · **Confidence:** Medium-High · **Demo status:** First-person setup guide

## Pain Point

A general assistant in Slack does not know what the company does or how it works. Pasting every document into the prompt is expensive, and giving the whole workspace a bot with shell access is risky.

## What It Does

Software consultancy Echobind documents taking an empty DigitalOcean server to a working internal Slack assistant. Knowledge is split into two layers:

- **Always loaded:** a condensed company summary in `~/.hermes/knowledge/AGENTS.md`.
- **Read when needed:** detailed Markdown files in the same folder, opened with `read_file` when a question calls for them.

Slack Socket Mode makes an outbound connection, so the server needs no public inbound port.

## Setup

1. Install Hermes on a dedicated server and check it:

   ```bash
   curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash
   hermes setup
   hermes doctor
   ```

2. Install Tailscale, confirm you can log in through it, and only then close other inbound traffic:

   ```bash
   sudo ufw allow in on tailscale0
   sudo ufw allow 41641/udp
   sudo ufw default deny incoming
   sudo ufw default allow outgoing
   sudo ufw enable
   ```

3. Create the Slack app using the [official guide](https://hermesagent.com/docs/user-guide/messaging/slack), then set:

   ```bash
   # ~/.hermes/.env
   SLACK_BOT_TOKEN=xoxb-...
   SLACK_APP_TOKEN=xapp-...
   SLACK_ALLOWED_USERS=U01ABC2DEF3
   ```

4. Add the company summary and detailed files to `~/.hermes/knowledge/`.
5. Limit the tools available from Slack. This is an example, not Echobind's exact list, which appears only as a screenshot:

   ```yaml
   # ~/.hermes/config.yaml
   toolsets: []
   platform_toolsets:
     slack: [file, web]
   ```

6. Run `hermes gateway install`, then test as an allowed and a non-allowed user.

## Prompts

Echobind tested company questions, formatting preferences, and a scheduled reminder, but does not publish a system prompt. An adaptation for the summary file:

```markdown
Answer company questions from the files in this folder.
Open the relevant file before answering, and name it in your reply.
If the files do not cover the question, say so instead of guessing.
```

## Skills Needed

- Slack gateway in Socket Mode
- File tool
- Tailscale and a host firewall

## Notes

- Echobind found that the default global `toolsets: [all]` overrode its Slack restrictions until changed to `[]`. Verify the result on your Hermes version.
- The `file` toolset can write as well as read. Run the service as a dedicated user and make the knowledge folder read-only to it.
- Keep company content out of `~/.hermes/AGENTS.md`, which Echobind says Hermes rewrites.
- Every allowed user can ask about everything in the knowledge folder. Leave out HR, client-confidential, and credential material.
- The guide shows setup and testing, not long-term results.

## Sources

- First-person setup guide: <https://echobind.com/post/hermes-agent-slack-setup-guide>
- Hermes Slack documentation: <https://hermesagent.com/docs/user-guide/messaging/slack>
- Toolset reference: <https://hermesagent.com/docs/reference/toolsets-reference>
- Hermes Agent: <https://github.com/NousResearch/hermes-agent>
