# PostKitty: One Post, Every Platform

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#content--marketing) · **Content & Marketing**

| At a glance | Details |
| --- | --- |
| **Outcome** | Per-platform text, face-aware crops, vertical clips, and upload checks from one draft. |
| **Requires** | postkitty plugin; Hermes 0.22.7+; ffmpeg for video. |
| **Available** | Plugin |
| **Validation** | Sources linked below; workflow not run during this catalog update. |
<!-- catalog-summary:end -->

**Class:** Ecosystem integration · **Confidence:** Medium · **Demo status:** Plugin; not executed for this catalog update

## Pain Point

Publishing one announcement across X, LinkedIn, Instagram, TikTok, and YouTube Shorts means rewriting the text to each length limit, recropping photos without cutting people out, reframing landscape video to vertical, burning in captions clear of each app's buttons, and then discovering at upload time that a file breaks a platform limit.

## What It Does

PostKitty is a Hermes plugin that turns one input (a text draft, a photo, or a landscape video) into a folder of upload-ready files for eight platforms. The model writes the words: per-platform rewrites, posting advice, and alt text. Everything else is local code: face-aware photo cropping with location and camera metadata stripped, vertical video that follows the speaker (split screen or cut-to-speaker for two people), subtitle burn-in from `.srt` / `.vtt`, and a pass/fail check of any file against a platform's upload limits.

Flow: draft / photo / video → Hermes → PostKitty tools (OpenCV, ffmpeg, rewrite) → per-platform files and a check report. Nothing is posted for you.

## Setup

```sh
hermes plugins install postkitty
```

Answer yes to installing the Python packages and enabling the plugin, then open a new chat. Requirements: Hermes Agent 0.22.7+, Python 3.11+, and ffmpeg with ffprobe for video (the official Hermes installer bundles one on Windows and most Linux systems).

Check what is missing:

```text
/postkitty doctor
```

## Prompts

Upstream examples:

```text
Fix my wording and write this for X, LinkedIn and Threads: [your draft]
Make team.jpg ready for Instagram and Bluesky, and keep everyone in the picture.
Turn talk.mp4 into vertical clips for TikTok, Reels and Shorts.
Burn the subtitles from talk.srt into the TikTok clip.
Will this file upload to TikTok? [path to the file]
```

## Skills Needed

- `postkitty` plugin (OpenCV, NumPy, Pillow, regex, ruamel.yaml)
- ffmpeg + ffprobe for video
- Any Hermes model for the text rewrites

## Notes

- Output is files on disk; you still upload and post yourself, which keeps a human check before anything goes public.
- Media processing runs locally; only the text sent to your configured model leaves the machine.
- Platform limits change; the upload check reflects the limits the plugin ships with.

## Sources

- Repository (MIT): <https://github.com/mertkayacs/postkitty>
- Official Hermes plugin marketplace listing: <https://hermes-agent.nousresearch.com/docs/plugins/postkitty>
- PyPI package: <https://pypi.org/project/postkitty/>
