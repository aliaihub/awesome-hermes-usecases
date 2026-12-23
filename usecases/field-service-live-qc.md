# Live Field-Service Quality Checks

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#business--administration) · **Business & Administration**

| At a glance | Details |
| --- | --- |
| **Outcome** | Problem service reports flagged to the manager and technician while the route is still running. |
| **Requires** | Service reports Hermes can read; Telegram for the manager; Slack for technicians; author integration is private. |
| **Available** | Case study |
| **Validation** | Based on the excerpt Nous publishes on its official user stories page; the original Reddit thread was not opened for this catalog. Workflow not run. |
<!-- catalog-summary:end -->

**Class:** Independent deployment · **Confidence:** Medium · **Demo status:** Case study; private integration

## Pain Point

If a bad service report is found that evening, the technician has left and someone must drive back. Found an hour earlier, it is a message.

## What It Does

A route and quality manager at a pool-service company with more than 450 pools, and more than 400 serviced each week, reports using Hermes to watch reports as they arrive. It flags problems while the route is live, messages the manager on Telegram, and messages the technician in Slack when needed.

The author describes this live check as the bigger money saver, but the excerpt gives no figure.

## Setup

The author's report source and rules are not in the excerpt. A generic version:

1. Export or poll new service reports from your field-service software.
2. Use a script to find new reports and test fixed rules, such as missing photos or readings out of range.
3. Call the model only for reports that need judgment, following the [zero-token pattern](zero-token-notifications.md).
4. Send alerts to the manager only at first. Add technician messages once false alarms are rare.

## Prompts

The author's prompt is not in the excerpt. An adaptation:

```text
Review only the service reports in the script output.
Flag a report if required photos or readings are missing, a reading is
outside the supplied range, or the notes contradict the readings.
For each flag give: site, technician, what is wrong, and what to do before
leaving the area. If nothing is wrong, respond with [SILENT].
```

## Skills Needed

- Hermes cron with a pre-check script
- Telegram and Slack gateways
- Read access to service reports

## Notes

- Set numeric limits in code. Do not let the model decide what counts as a safe chemical level.
- Tell technicians their reports are checked automatically, and have a person handle any performance concern.
- The same pattern suits HVAC, cleaning, and inspection routes.

## Sources

- First-person post by the route manager: <https://www.reddit.com/r/hermesagent/comments/1u5dtuh/>
- Curated excerpt on the official user stories page: <https://hermesagent.com/docs/user-stories>
- Hermes Agent: <https://github.com/NousResearch/hermes-agent>
