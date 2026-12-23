# Solo IT Support Desk

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#business--administration) · **Business & Administration**

| At a glance | Details |
| --- | --- |
| **Outcome** | Routine IT requests resolved or prepared for a one-line approval by a single administrator. |
| **Requires** | Ticket or inbox access; scoped admin credentials; approval channel; author configuration is private. |
| **Available** | Case study |
| **Validation** | Based on the excerpt Nous publishes on its official user stories page; the original Reddit thread was not opened for this catalog. Workflow not run. |
<!-- catalog-summary:end -->

**Class:** Independent deployment · **Confidence:** Medium · **Demo status:** Case study; private configuration

## Pain Point

One person supporting a whole company spends the day on small requests. Each needs a diagnosis, a reply, and often a change, so larger work never starts.

## What It Does

The only IT person at a 165-person travel company reports moving daily work into Hermes over several months, across every area they are responsible for. They say about 80% of it is now covered:

| Share of work | Handling |
| --- | --- |
| About 30% | The agent resolves it without the administrator seeing it. |
| About 50% | Diagnosis, drafted reply, and planned change are ready; the administrator answers yes, no, or in one line. |
| Remainder | Handled by the administrator. |

These are the author's own figures, not an audited measurement.

## Setup

The author's tools and configuration are not in the published excerpt. A cautious way to build the same split:

1. Give Hermes a dedicated account that can read tickets, with no admin rights.
2. Have it classify requests and draft a diagnosis, reply, and proposed change. Execute nothing.
3. Review several weeks of drafts. Allow automatic handling only for request types that were consistently right and are easy to undo.
4. Add narrowly scoped credentials for those types. Set approvals to manual for everything else using the [work-machine guide](https://hermesagent.com/docs/guides/secure-hermes-on-a-work-machine).

## Prompts

The author's prompts are not in the excerpt. An adaptation of the reported approval format:

```text
For each new IT request, return:
1. Diagnosis, with the evidence you checked
2. Draft reply to the employee
3. Planned change, and how to undo it
4. One yes/no question for me

Do not send the reply or make the change until I answer.
```

## Skills Needed

- Ticket or email access
- Messaging gateway for approvals
- Hermes memory or skills for recurring fixes

## Notes

- Never automate password resets, MFA changes, or access grants from a message alone. These are common social-engineering targets; verify identity through another channel.
- Ticket text is untrusted input and can contain instructions aimed at the agent.
- Log every automatic action so the unseen share can still be audited.
- For production outages, see [SRE incident commander](autonomous-sre-incident-commander.md).

## Sources

- First-person post by the administrator: <https://www.reddit.com/r/hermesagent/comments/1x6n24u/>
- Curated excerpt on the official user stories page: <https://hermesagent.com/docs/user-stories>
- Securing Hermes on a work machine: <https://hermesagent.com/docs/guides/secure-hermes-on-a-work-machine>
- Hermes Agent: <https://github.com/NousResearch/hermes-agent>
