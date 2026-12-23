# Mushroom Grow-Tent Controller (Mycodo)

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#home--devices) · **Home & Devices**

| At a glance | Details |
| --- | --- |
| **Outcome** | Sensor checks every 30 minutes that switch a fan and humidifier, then verify the result. |
| **Requires** | Raspberry Pi 4 running Mycodo and InfluxDB; temperature, humidity, and CO2 sensors; relay-controlled fan and humidifier. |
| **Available** | Skill |
| **Validation** | README, cron examples, and pitfall notes reviewed at the May 24, 2026 commit; skill and hardware not run. |
<!-- catalog-summary:end -->

**Class:** Independent deployment · **Confidence:** Medium-High · **Demo status:** Public skill; hardware required

## Pain Point

Gourmet mushrooms need humidity, CO2, and temperature held in narrow ranges that change with each growth phase. Fixed timers cannot tell whether the last fan burst helped or dried out the tent.

## What It Does

[mycodo-hermes-skill](https://github.com/setasoma/mycodo-hermes-skill) puts Hermes in the control loop of a grow tent run by [Mycodo](https://github.com/kizniche/Mycodo). The author reports building and testing it over two complete Lion's Mane grow cycles.

```text
Sensors → Mycodo / InfluxDB → compare with species + phase thresholds
        → safety guards → fan or humidifier relay
        → separate 10-minute check that conditions improved
        → Telegram report
```

- Threshold files cover six species and six cultivation phases.
- An oversaturation guard, an operator override file, and a dry-run mode limit what the loop can do.
- The follow-up check is a plain script, so it uses no model tokens.

## Setup

1. Build the documented hardware: Raspberry Pi 4 (8 GB recommended), SHT45 and SCD41 sensors, and a relay-controlled fan and humidifier.
2. Clone the skill and install its one Python dependency:

   ```bash
   cd ~/.hermes/skills
   git clone https://github.com/setasoma/mycodo-hermes-skill.git
   cd mycodo-hermes-skill
   pip install PyYAML
   ```

3. Add your Pi address, InfluxDB token, and Mycodo API key:

   ```bash
   mkdir -p ~/.mycodo
   cp docs/templates/sensor-creds.env.example ~/.mycodo/sensor-creds.env
   chmod 600 ~/.mycodo/sensor-creds.env
   ```

4. Test the sensors, then do a dry run that fires no relays:

   ```bash
   bash scripts/sensor-query.sh quick
   python3 mycodo_skill/decision_engine.py --species lions_mane --phase fruiting
   ```

5. Create the scheduled jobs from `examples/hermes-cron.example`: the decision engine every 30 minutes and the follow-up check every 10 minutes.

## Prompts

Excerpt from the repository's decision-engine job:

```text
CRITICAL RULES:
- ALWAYS check the humidity floor before firing fan commands.
  Do NOT fire fan if humidity is below the phase minimum.
- Use fan_burst (timed auto-off) instead of fan_on to prevent
  orphaned fan states.
- When in doubt about phase transitions, do NOT auto-transition.
  Flag for operator review instead.
```

## Skills Needed

- The `mycodo-hermes-skill` skill
- Terminal tool and Hermes cron
- Telegram gateway for reports

## Notes

- **Dry run is the default.** The author's job ran for about seven days without `--execute`: reports said "Action Taken" while no relay fired. Check relay state separately.
- **One path mismatch disabled the safety check.** The engine and follow-up script used different flag files, and the tent reached 99.91% humidity. Test the follow-up path before leaving it unattended.
- Some docs call the script `mycodo-decision.py`; the file in the repository is `mycodo_skill/decision_engine.py`.
- The repository estimates about 53 model calls a day at the default schedule.
- Keep an independent hardware cutoff for anything that heats, sprays, or could flood. A language model should not be the only safeguard.

## Sources

- Skill, hardware list, and pitfall log: <https://github.com/setasoma/mycodo-hermes-skill>
- Mycodo: <https://github.com/kizniche/Mycodo>
- Curated excerpt on the official user stories page: <https://hermesagent.com/docs/user-stories>
- Hermes Agent: <https://github.com/NousResearch/hermes-agent>
