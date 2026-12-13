# Hermes Conduit: iPhone, iPad, and Apple Watch Client

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#interfaces--integrations) · **Interfaces & Integrations**

| At a glance | Details |
| --- | --- |
| **Outcome** | Chat, live voice calls, approvals, and job alerts for your Hermes host on iPhone, iPad, and Watch. |
| **Requires** | Hermes dashboard reachable over HTTPS or Tailscale; Conduit app; notifier plugin. |
| **Available** | Project |
| **Validation** | Sources linked below; workflow not run during this catalog update. |
<!-- catalog-summary:end -->

**Class:** Ecosystem integration · **Confidence:** Medium-High · **Demo status:** Docs + runbook; not executed for this catalog update

## Pain Point

A self-hosted Hermes is easy to reach from a terminal or a chat bot, but awkward from a phone: approvals wait until you are back at a computer, long jobs give no signal when they finish, and there is no way to talk to the agent hands-free while driving or walking.

## What It Does

Conduit is a free native app for iPhone, iPad, and Apple Watch (with CarPlay, widgets, and Live Activities) that signs in to the Hermes dashboard you already run. Your sessions, profiles, bots, tools, Kanban tasks, and scheduled jobs come from that host. Chat streams Markdown, code, Mermaid, tool calls, and delegated-agent progress; you can steer, queue, or stop a running turn and switch provider, model, and reasoning effort mid-conversation.

With the companion **Hermes Conduit Notifier** plugin on the host, it adds push notifications, tool approvals answered from a notification (end-to-end encrypted between host and phone), live voice calls with barge-in (Gemini Live, Qwen Live, GPT-Live, Grok Live, or a local speech server), CallKit calls when a job finishes or Hermes needs you, and opt-in phone context (location, calendar and reminders, Apple Health, Shortcuts, photos) sent only to your own host.

Flow: Hermes dashboard (+ notifier plugin and push relay) → Conduit on phone/Watch/CarPlay → chat, voice, approvals, jobs.

## Setup

1. Install Hermes Conduit from the App Store (or the TestFlight beta) and add your Hermes dashboard URL.
2. On the Hermes host, install the companion plugin:

   ```bash
   hermes plugins install kaishi00/hermes-conduit-notifier --enable
   ```

   Docker installs:

   ```bash
   docker exec -it hermes hermes plugins install kaishi00/hermes-conduit-notifier --enable
   docker restart hermes
   ```

3. Reach the dashboard over HTTPS or a private tunnel such as Tailscale. The end-to-end keys are agreed over the dashboard connection, so a plain-HTTP link on an untrusted network undermines them.

## Prompts

Typical uses from the upstream feature list:

- Start, check, or cancel a Hermes job by voice during a call; results come back into the call.
- Ask a call what is new in your Inbox feeds; it reads unread reports, critical first.
- Touch and hold an approval notification to see the command, then Approve or Reject without opening the app.

## Skills Needed

- A running Hermes dashboard reachable from the phone
- `hermes-conduit-notifier` plugin for notifications, voice, Watch calls, and phone features
- A voice provider account for live calls (or a local speech server)

## Notes

- Community app, not affiliated with Nous Research. A desktop sibling exists for Mac, Windows, and Linux.
- Push notifications go through a small relay because iOS does not allow apps to keep a background connection open.
- Every phone-data feature is off until you enable it, and calendar/reminder changes are confirmed unless you allow adds.
- For a self-hosted iOS engine with HealthKit sensors, see [Hermes iOS Native Engine](hermes-ios-native-engine.md).

## Sources

- Repository (MIT): <https://github.com/kaishi00/hermes-conduit>
- Notifier plugin: <https://github.com/kaishi00/hermes-conduit-notifier>
- App Store listing: <https://apps.apple.com/us/app/hermes-conduit/id6790977764>
- Project site: <https://hermesconduit.app/>
