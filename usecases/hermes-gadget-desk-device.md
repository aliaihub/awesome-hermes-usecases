# Push-to-Talk Desk Gadget (ESP32)

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#home--devices) · **Home & Devices**

| At a glance | Details |
| --- | --- |
| **Outcome** | A small screen, microphone, and speaker that sends spoken questions to your own Hermes. |
| **Requires** | Hermes Agent 0.21.6 or newer; supported ESP32-S3 board or the desktop simulator; speech-to-text and text-to-speech. |
| **Available** | Plugin |
| **Validation** | Plugin docs and a first-person build reviewed; firmware and hardware not run. |
<!-- catalog-summary:end -->

**Class:** Ecosystem integration · **Confidence:** Medium-High · **Demo status:** Public plugin and simulator

## Pain Point

Asking a home agent a quick question usually means picking up a phone or opening a chat window. Commercial desk assistants avoid that, but use their maker's service instead of your own agent, tools, and memory.

## What It Does

Hermes Gadget is a community plugin and firmware for small ESP32-S3 devices. Hold a button, ask, release, and hear the reply. Each device is its own Hermes chat and can show replies, answer confirmation questions, and expose its LEDs or sensors as agent tools.

Joe Karlsson [describes building one](https://www.joekarlsson.com/blog/esp32-ai-desk-gadget/) on a roughly $40 Waveshare board (about $50 with a case). He uses it mainly for Home Assistant control and checking his homelab.

## Setup

1. On the Hermes host, install the plugin and choose **Hermes Gadget** in gateway setup:

   ```bash
   hermes plugins install https://github.com/Adolanium/hermes-gadget-sdk/tree/main/plugin --enable
   hermes gateway setup
   hermes gadget info
   ```

2. Flash a supported board with the [browser installer](https://adolanium.github.io/hermes-gadget-sdk/installer.html), or use the project's simulator with no hardware.
3. Join the device to Wi-Fi and enter the address shown by `hermes gadget info`.
4. When a code appears on the device, compare it and approve:

   ```bash
   hermes gadget pair
   ```

5. Configure speech with `hermes tools` and `hermes setup`.

## Prompts

There is no special prompt; TALK sends whatever you say. To keep speech processing at home, Karlsson pointed Hermes at two small scripts of his own:

```yaml
stt:
  provider: ha
  providers:
    ha:
      type: command
      command: python3 /opt/voice/ha_stt.py {input_path} {language}
tts:
  provider: ha
  providers:
    ha:
      type: command
      command: python3 /opt/voice/ha_tts.py {text_path} {output_path}
```

His post does not include the two scripts, so replace them with your own speech provider.

## Skills Needed

- Hermes Gadget plugin and gateway
- Speech-to-text and text-to-speech
- Optional: [Home Assistant tools](home-assistant-control.md)

## Notes

- Connections use unencrypted `ws://` on port 8765 unless you configure `tls_cert` and `tls_key`. Keep it on a trusted network or enable TLS.
- Leave `GADGET_ALLOW_ALL_USERS` off; the project describes it as development only.
- Install from the `plugin` directory. Hermes rejects the repository root because it contains a root-level system installer.
- Hardware ports are labelled experimental until verified for an exact revision. Check the project's validation table before buying a board.
- Local speech does not make the whole path local: question text still goes to the model you chose.
- For voice without dedicated hardware, see [Voice assistant workflows](voice-assistant.md).

## Sources

- Marketplace listing: <https://hermesagent.com/marketplace/gadget>
- Plugin, firmware, and simulator: <https://github.com/Adolanium/hermes-gadget-sdk>
- First-person build: <https://www.joekarlsson.com/blog/esp32-ai-desk-gadget/>
- Hermes Agent: <https://github.com/NousResearch/hermes-agent>
