# Conduit for Desktop: Hermes in a Tray App

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#interfaces--integrations) · **Interfaces & Integrations**

| At a glance | Details |
| --- | --- |
| **Outcome** | Hermes chats, approvals, and a shared agent browser in a Mac, Windows, or Linux tray app. |
| **Requires** | Hermes dashboard reachable over HTTPS or Tailscale; Conduit desktop app; notifier plugin. |
| **Available** | Project |
| **Validation** | Sources linked below; workflow not run during this catalog update. |
<!-- catalog-summary:end -->

**Class:** Ecosystem integration · **Confidence:** Medium-High · **Demo status:** Docs + runbook; not executed for this catalog update

## Pain Point

Reaching a self-hosted Hermes from a desktop usually means a terminal, a browser tab on the dashboard, or a chat app. None of them keeps running quietly in the background to surface approvals and finished replies, and none gives the agent a browser you can watch and share.

## What It Does

Conduit for desktop is a Mac, Windows, and Linux client from the makers of the [Conduit iPhone app](conduit-iphone-watch-client.md). It talks to the same Hermes dashboard and the same notifier plugin. It shows chats, bots, group chats, and a "Needs you" list of approvals and questions; keeps running in the tray or menu bar so approvals and replies arrive as notifications; supports Quick Ask from anywhere, voice calls, pop-out chat windows, and several Hermes hosts side by side.

Two features go beyond chat:

- **Shared browser.** A side-panel browser that you and the bot both use. The bot reads and operates the page with Hermes' browser tools while you watch; your own input always wins, it never types into password or card fields, and Conduit holds any press that buys, sends, or deletes until you allow it.
- **Control from Hermes** (opt-in, Windows and Mac). Lets bots you pick see and operate this computer through the plugin's `conduit_user_computer` tool, with a per-chat prompt and an on-screen Stop bar.

Live Pages (small apps the bot publishes and keeps updating) show in replies and in their own section.

## Setup

1. Download the build for your platform from the latest GitHub release (macOS 13+, Windows 10/11 x64 and Arm, Linux x64 and Arm64 AppImage). The Mac build is signed and notarized.
2. On the Hermes host, install the companion plugin:

   ```bash
   hermes plugins install kaishi00/hermes-conduit-notifier --enable
   ```

3. Add your Hermes dashboard in Conduit, over HTTPS or a private tunnel such as Tailscale.

## Prompts

Use it as you would any Hermes chat. Desktop-specific shapes from the README:

- With a page open in the shared browser, ask "what does this mean?"; the message carries the page and your selection.
- Ask the bot to publish a Live Page, such as a tracker or a checklist, with the plugin's `conduit_page_publish` tool.

## Skills Needed

- A running Hermes dashboard reachable from the computer
- `hermes-conduit-notifier` plugin (minimum plugin versions apply to some features)

## Notes

- Community app, not affiliated with Nous Research.
- Computer control downloads trycua's cua-driver and is off until you turn it on. Grant it only to bots and hosts you trust.
- Settings let you choose what the shared browser asks before (buying, sending, and deleting; every press; or nothing). Keep at least the default.

## Sources

- Repository (MIT): <https://github.com/kaishi00/hermes-conduit-desktop>
- Notifier plugin: <https://github.com/kaishi00/hermes-conduit-notifier>
- Project site: <https://hermesconduit.app/>
