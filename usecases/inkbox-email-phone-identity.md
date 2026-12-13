# Inkbox: Email, Phone, SMS, and iMessage Identity for Hermes

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#interfaces--integrations) · **Interfaces & Integrations**

| At a glance | Details |
| --- | --- |
| **Outcome** | Your agent's own mailbox and phone number, with inbound messages and calls routed into Hermes sessions. |
| **Requires** | Inkbox plugin and account; running Hermes gateway; OpenAI Realtime for live calls. |
| **Available** | Plugin |
| **Validation** | Sources linked below; workflow not run during this catalog update. |
<!-- catalog-summary:end -->

**Class:** Official integration (vendor-maintained) · **Confidence:** High · **Demo status:** Plugin; not executed for this catalog update

## Pain Point

Hermes' gateway reaches people through chat platforms, but many contacts only use email, text messages, or phone calls. Giving the agent its own address and number usually means wiring several providers, exposing webhooks to the internet, and keeping each in sync.

## What It Does

Inkbox's plugin gives a Hermes agent its own Inkbox identity: a mailbox, a phone number for calls and SMS/MMS, iMessage, and an Inkbox tunnel. It works as a gateway platform adapter, so inbound email, SMS, iMessage, and calls are routed into Hermes sessions without forking Hermes. It supports one-to-one and group SMS and iMessage conversations, realtime phone calls through OpenAI Realtime with post-call actions, and conversation tools. Voice notes arriving over MMS, iMessage, or WhatsApp are transcribed and clearly labeled as transcriptions, with the original attachment kept.

Flow: email / SMS / iMessage / call → Inkbox → tunnel + webhooks → Hermes gateway session → reply on the same channel.

## Setup

```bash
hermes plugins install inkbox-ai/hermes-agent-plugin --enable
hermes inkbox setup     # create an identity through self-signup or use an existing Inkbox API key
hermes inkbox doctor
hermes gateway run      # keep running: opens the tunnel and registers webhooks
```

## Prompts

This is an ingress channel rather than a prompt pattern: people email, text, or call the agent's Inkbox address or number, and each conversation lands in a Hermes session. Instructions for how the agent should handle those messages belong in its normal persona and skills.

## Skills Needed

- Inkbox plugin (Hermes plugin catalog)
- Inkbox account or API key
- A running Hermes gateway
- OpenAI Realtime access for live phone calls

## Notes

- Maintained by Inkbox; check its pricing for numbers, messages, and calls.
- An agent with its own phone number and mailbox can be reached by anyone who has them. Use Hermes' approval settings for actions triggered by inbound messages, and treat message content as untrusted input.
- The README documents an agent self-setup path once a human has assigned an identity and credential; it requires installing through Hermes' plugin manager, not copying files.

## Sources

- Repository: <https://github.com/inkbox-ai/hermes-agent-plugin>
- Official Hermes plugin marketplace listing: <https://hermes-agent.nousresearch.com/docs/plugins/inkbox>
- Inkbox: <https://inkbox.ai>
