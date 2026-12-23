# Catalog additions — December 22, 2026

Fourteen entries, compared with the 98 entries at base commit `7ad462f`. They bring the catalog to 112. "New" means missing from this collection.

Candidates came from the 440 stories on the [official user stories page](https://hermesagent.com/docs/user-stories), Hermes' optional skills and guides, and web searches. X-only and crypto candidates were excluded.

| Entry | Category | Evidence and limits |
| --- | --- | --- |
| [Mushroom grow-tent controller](../usecases/mycodo-mushroom-grow-tent.md) | Home & Devices | README, cron examples, and pitfall notes reviewed at the May 24, 2026 commit; skill and hardware not run. |
| [Push-to-talk desk gadget](../usecases/hermes-gadget-desk-device.md) | Home & Devices | Plugin docs and a first-person build reviewed; firmware and hardware not run. |
| [Company-knowledge Slack assistant](../usecases/slack-company-knowledge-assistant.md) | Business & Administration | First-person setup guide reviewed; the company documents are private and the deployment was not reproduced. |
| [Solo IT support desk](../usecases/solo-it-support-desk.md) | Business & Administration | Based on the excerpt Nous publishes on its official user stories page; the original Reddit thread was not opened for this catalog. Workflow not run. |
| [Outbound calls and texts (Twilio)](../usecases/telephony-outbound-calls-sms.md) | Interfaces & Integrations | Official skill source and a first-person walkthrough reviewed; no calls or texts were placed. |
| [Data-broker removal](../usecases/data-broker-removal-unbroker.md) | Personal Productivity | Official skill source reviewed; no broker requests were submitted. |
| [Docs-drift detection](../usecases/docs-drift-detection.md) | Coding & Engineering | Official blueprint reviewed; scheduled job not run. |
| [Supply-chain forensics](../usecases/oss-supply-chain-forensics.md) | Infrastructure & Security | Official skill source reviewed; no investigation was run. |
| [Raspberry Pi host](../usecases/raspberry-pi-host.md) | Hosting & Model Providers | First-person build reviewed; not reproduced on a Raspberry Pi. |
| [Live field-service checks](../usecases/field-service-live-qc.md) | Business & Administration | Based on the excerpt Nous publishes on its official user stories page; the original Reddit thread was not opened for this catalog. Workflow not run. |
| [Company data questions in Slack](../usecases/slack-company-data-questions.md) | Business & Administration | A brief first-person report and a separate OneQuery tutorial reviewed; queries not run. |
| [Local email gatekeeper](../usecases/local-email-gatekeeper.md) | Infrastructure & Security | Based on the excerpt Nous publishes on its official user stories page; the original Reddit thread was not opened for this catalog. Workflow not run. |
| [Recipes to grocery cart](../usecases/mealie-kroger-grocery-cart.md) | Personal Productivity | Based on the excerpt Nous publishes on its official user stories page; the original Reddit thread was not opened for this catalog. Workflow not run. |
| [Family budget bot (WhatsApp)](../usecases/whatsapp-family-budget-bot.md) | Personal Productivity | First-person architecture write-up reviewed; no code repository is linked and the workflow was not run. |

## Open checks

- **Four Reddit threads were not opened:** solo IT desk, field-service checks, email gatekeeper, and grocery cart. Those pages use only what Nous excerpts, say so in their Validation row, and mark adapted setup and prompts. Read the threads and add the authors' real details.

## Source verification

The first CI run on pull request #36 passed 13 of 14 pages. `setasoma/mycodo-hermes-skill` had 23 stars and `Adolanium/hermes-gadget-sdk` had 646, both above the 10-star threshold.

The company data questions page scored 100/100 but failed because Hacker News answers HEAD requests with 405. The checker now retries those with GET. Other client errors, including a 404 after the retry, still fail.

## Correction

The April triage treated agent profiles as OpenClaw vocabulary. Hermes documents profiles, so that reasoning is withdrawn and the three affected submissions are reopened.

No plugins, devices, calls, broker requests, or scheduled jobs were run for this update.
