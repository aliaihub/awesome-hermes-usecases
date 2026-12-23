# Hermes on a Raspberry Pi

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#hosting--model-providers) · **Hosting & Model Providers**

| At a glance | Details |
| --- | --- |
| **Outcome** | A low-power, always-on Hermes host that can also build and flash microcontroller projects. |
| **Requires** | 64-bit Raspberry Pi; Raspberry Pi OS Lite 64-bit; cloud model provider; Telegram bot. |
| **Available** | Case study |
| **Validation** | First-person build reviewed; not reproduced on a Raspberry Pi. |
<!-- catalog-summary:end -->

**Class:** Independent deployment · **Confidence:** Medium-High · **Demo status:** First-person build

## Pain Point

An agent that runs scheduled jobs must stay on. A main computer sleeps, and a rented server cannot reach a board plugged in at home.

## What It Does

The IQ Workshop installed Hermes on a Raspberry Pi 3 Model B Plus with 1 GB of RAM and controls it from Telegram. Inference runs on a cloud model, so the Pi only runs the agent and its tools.

As a first job, the author gave it an embedded-development repository and asked for an ESP32 program that blinks an LED countdown. Early uploads failed; the agent retried and completed the upload.

## Setup

1. Flash Raspberry Pi OS Lite (64-bit) with Wi-Fi and SSH enabled. The author used a USB drive instead of an SD card.
2. Connect over SSH and install Hermes:

   ```bash
   curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash
   hermes setup
   ```

3. Choose a cloud model provider. The author used OpenAI Codex.
4. Create a Telegram bot and restrict it to your account.
5. Keep it running after logout or reboot:

   ```bash
   hermes gateway install
   ```

## Prompts

The author's exact prompt is not published. Reworded from the task described:

```text
Using the embedded workbench repository, write an ESP32 sketch in PlatformIO
layout that blinks the LED to count down from five to one, pauses for five
seconds, and repeats. Build it, upload it to the connected board, and report
the result.
```

## Skills Needed

- Hermes gateway with Telegram
- Terminal tool
- Optional: PlatformIO and a USB-connected board

## Notes

- This is not offline AI. Prompts go to the cloud model provider.
- Hermes supports 64-bit ARM Linux. A 1 GB Pi worked here, but voice dictation was slow; a newer board leaves more room.
- If setup is interrupted, run `hermes setup` again.
- The author first edited the wrong `SOUL.md`, so the agent kept forgetting its identity. Edit the one in the active Hermes home, normally `~/.hermes/SOUL.md`.
- The article title says "full control". Use a Pi that holds nothing you cannot lose, and separate it from sensitive devices.

## Sources

- First-person build: <https://www.theiqworkshop.com/2026/08/10/i-gave-an-ai-agent-full-control-of-my-oldest-raspberry-pi/>
- Platform support: <https://hermesagent.com/docs/getting-started/platform-support>
- Hermes Agent: <https://github.com/NousResearch/hermes-agent>
