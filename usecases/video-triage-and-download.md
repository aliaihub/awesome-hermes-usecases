# Video Triage and Repeat-Safe Downloads on a VPS

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#content--marketing) · **Content & Marketing**

| At a glance | Details |
| --- | --- |
| **Outcome** | VPS-safe video lookups, upfront credit quotes, and repeat-safe MP4 or audio downloads. |
| **Requires** | suprsonic-video catalog plugin; SUPRSONIC_API_KEY (25 free starter credits). |
| **Available** | Plugin |
| **Validation** | Sources linked below; workflow not run during this catalog redesign. |
<!-- catalog-summary:end -->

**Class:** Ecosystem integration · **Confidence:** High · **Demo status:** Official Hermes catalog plugin + runnable verification script

## Pain Point

Self-hosted Hermes Agent instances on cloud VMs and VPS hosts regularly hit YouTube's "Sign in to confirm you're not a bot" refusal when running `yt-dlp` or direct caption scripts locally. Operators who inspect channels or playlists and download only selected videos also need a predictable credit ceiling before spending and a way to re-run a channel later without re-downloading files they already saved.

## What It Does

The `suprsonic-video` community plugin (merged in the official [NousResearch/hermes-agent plugin catalog](https://github.com/NousResearch/hermes-agent/blob/main/plugin-catalog/suprsonic-video.yaml), PR #176939) connects Hermes to Suprsonic's hosted Streamable HTTP MCP server (`https://suprsonic.ai/v1/mcp/video`) with eight tools and a bundled workflow skill:

- **Inspect first (`mcp__suprsonic__video_info`, 1 credit):** List a channel, playlist, or account (`max_videos`) or read a video's formats and captions (YouTube and TikTok) to filter candidates before downloading files.
- **Price upfront (`mcp__suprsonic__estimate_cost`, 0 credits):** Quote a single step or a mixed lookup-plus-download workflow against your live credit balance before spending. A list preview in `mcp__suprsonic__video_download` (`urls` without `max_credits`) also costs 0 credits.
- **Download safely (`mcp__suprsonic__video_download`, 3 credits MP4 / 2 credits MP3 or M4A):** Fetch individual files, clips, capped in-chat batches (`max_credits` + `list_id`/`offset` resume), or pass `review_in_browser: true` to open Suprsonic's private collection importer, which skips previously delivered URLs on returning runs and finishes after chat closes.
- **Watch, transcribe, and caption (`mcp__suprsonic__video_watch`, `transcribe`, `subtitle`, `ad_breakdown`, `file_link`):** Inspect frames + transcript, generate speaker transcripts or SRT/VTT, or upload a local file.

New Suprsonic accounts start with 25 free credits on email confirmation (enough for 10 lookups + 5 MP4 downloads), failed calls cost 0 credits, and optional prepaid credit packs start at $9 for 500 credits (valid 12 months, no subscription).

## Setup

Install and enable the plugin from the official Hermes Agent catalog:

```bash
hermes plugins install suprsonic-video
hermes plugins enable suprsonic-video
```

Create a Suprsonic API key at `https://suprsonic.ai/get-api-key?starter=video&utm_source=hermes&utm_medium=awesome-hermes-usecases` and add it to your active profile `.env` (usually `~/.hermes/.env`):

```bash
SUPRSONIC_API_KEY=omk_your_key
```

Start a new Hermes session (or run `/reload-mcp`). Without `SUPRSONIC_API_KEY`, Hermes does not start the `suprsonic` MCP server and no tools are added.

To verify a clean setup from the terminal (zero third-party dependencies):

```bash
git clone https://github.com/founden-bot/suprsonic-video-mcp.git
python3 suprsonic-video-mcp/examples/hermes_workflow_check.py
```

## Prompts

Inspect a channel, quote exact credits, and wait for approval before downloading:

```text
Use Suprsonic to list the latest 10 videos from <channel-url>, pick the 5 matching my topic, estimate the total credits for those 10 lookups plus 5 MP4 downloads, and wait for my confirmation before fetching any file.
```

Prepare a repeat-safe collection import for an ongoing playlist or channel:

```text
Prepare a Suprsonic collection review (review_in_browser=true, MP4 720p) for <playlist-url> so I can skip videos I already downloaded and start only the new files.
```

## Skills Needed

- `suprsonic-video` plugin (`NousResearch/hermes-agent` official plugin catalog, includes the `suprsonic-video` `SKILL.md` and Streamable HTTP MCP connection; no local `yt-dlp` or FFmpeg required)
- `SUPRSONIC_API_KEY` set in `~/.hermes/.env`

## Sources

- [NousResearch/hermes-agent plugin catalog entry (suprsonic-video.yaml)](https://github.com/NousResearch/hermes-agent/blob/main/plugin-catalog/suprsonic-video.yaml)
- [NousResearch/hermes-agent PR #176939 (catalog admission)](https://github.com/NousResearch/hermes-agent/pull/176939)
- [Suprsonic Hermes Agent integration playbook](https://suprsonic.ai/integrations/hermes-agent)
