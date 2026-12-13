# Switching Hermes Between Named Chrome Profiles

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#interfaces--integrations) · **Interfaces & Integrations**

| At a glance | Details |
| --- | --- |
| **Outcome** | One command to point every Hermes browser tool at a different logged-in Chromium profile. |
| **Requires** | hermes-plugin-chrome-profiles; Chrome, Chromium, Brave, or Edge; Hermes 0.23.1+. |
| **Available** | Plugin |
| **Validation** | Sources linked below; workflow not run during this catalog update. |
<!-- catalog-summary:end -->

**Class:** Ecosystem integration · **Confidence:** Medium · **Demo status:** Plugin; not executed for this catalog update

## Pain Point

Browser tasks often need a specific identity: the work account for an internal dashboard, the university login for a library portal, a clean headless profile for scraping. Hermes' browser tools talk to one browser at a time, and pointing them at a different logged-in browser means reconfiguring CDP by hand.

## What It Does

This plugin defines named Chromium-family profiles (Chrome, Chromium, Brave, Brave Origin, Edge) in Hermes' `config.yaml` and lets the agent switch between them with one tool, `browser_profile`, or the `/browser-profile` slash command. A switch publishes that profile's CDP endpoint as the live override, which sits at the top of Hermes' browser backend precedence. That redirects every browser surface at once: `browser_exec`, the built-in `browser_navigate` / `browser_click` / `browser_snapshot` / `browser_vision` tools, and `browser_vault_fill`. It launches local profiles on demand and checks reachability for remote ones, and flushes stale sessions so the next call uses the new endpoint.

## Setup

```bash
hermes plugins install anpicasso/hermes-plugin-chrome-profiles
```

Then add profiles to your Hermes profile's `config.yaml`:

```yaml
plugins:
  entries:
    chrome-profiles:
      settings:
        launch_timeout: 20
        profiles:
          work:
            port: 9250
          uni:
            port: 9251
            browser: edge
            headless: false
          scraper:
            port: 9252
            headless: true
          box:
            host: 192.168.1.100   # any host => remote, never launched
            port: 9222
```

Edits are picked up on the next call without a restart. Compatible with Hermes `>=0.23.1,<2.0.0`.

## Prompts

```text
/browser-profile          # list profiles
/browser-profile work     # switch
/browser-profile off      # release
```

Or ask in plain language to use a named profile for a task; the agent calls `browser_profile`.

## Skills Needed

- `hermes-plugin-chrome-profiles`
- A Chromium-family browser (Firefox and Camofox have no CDP surface and are not supported)

## Notes

- Pointing `data_dir` at your everyday browser's default profile is refused: Chromium 136+ rejects remote debugging there. To browse as your real logged-in self, use Hermes' built-in `browser.use_real_profile: true`, which works on a copy.
- A profile carries real cookies and sessions. Anything the agent does in it acts as you on those sites, so keep approvals on for sends, purchases, and deletions.
- Leave `browser.cdp_url` unset so a stale value does not look like a connected browser when no profile is active.

## Sources

- Repository: <https://github.com/anpicasso/hermes-plugin-chrome-profiles>
- Official Hermes plugin marketplace listing: <https://hermes-agent.nousresearch.com/docs/plugins/hermes-plugin-chrome-profiles>
