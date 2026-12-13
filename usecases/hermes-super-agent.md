# Hermes Super Agent

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#orchestration--agent-memory) · **Orchestration & Agent Memory**

| At a glance | Details |
| --- | --- |
| **Outcome** | Responsive chat turns, briefed background subagents, repeat-loop guards, and verified task delivery. |
| **Requires** | Hermes Agent with plugin hooks and subagent delegation; super-agent plugin; SQLite (Python stdlib). |
| **Available** | Plugin |
| **Validation** | Tested live by author on Hermes Agent v1.0.x (Weixin gateway) with super-agent v0.2.6: verified turn-budget enforcement, delegate_task brief injection, repeat-loop detection, and SQLite ledger handoff across background subagents. |
<!-- catalog-summary:end -->

**Class:** Ecosystem integration
**Confidence:** High
**Demo status:** Runnable

## Pain Point

When using Hermes Agent over a messaging gateway, long-running tasks often stall the main chat:

- The main agent starts a slow build or debugging session inline and leaves the user waiting without replies.
- Subagents spawn without conversation history, `USER.md`, or `MEMORY.md`, so they miss constraints or repeat prior mistakes.
- Concurrent subagents can overwrite the same file, or spin indefinitely on a failing command.
- Finished background jobs can go unreported if a new user message arrives first, and context is lost across restarts.

## What It Does

Hermes Super Agent (`super-agent`) runs as pure Python lifecycle hooks and `tool_execution` middleware inside the Hermes process — with zero extra LLM calls and zero external daemon processes:

- **Responsive chat turns:** Enforces a main-agent turn budget (60s reminder, 120s edit/exec pause, 30s foreground command yield to background) while excluding time spent waiting on context compression or user approvals.
- **Briefed subagents:** Checks `delegate_task` briefs (returning short briefs under 120 chars or conflicting file edits once per turn) and attaches the last 6 user messages, `USER.md`, `MEMORY.md`, active sibling subagents, recent unfinished tasks, and structured reporting rules.
- **Repeat-loop guard & decision escalation:** Tracks normalized tool-call signatures across a subagent's run (warn at 3 repeats, stop at 5) and supports structured `needs_decision` escalation instead of guessing or working around refused commands.
- **Verified delivery & SQLite ledger:** Persists task state, modified files, and transcript paths in a local SQLite ledger (`ledger.db`), reminds the main agent about unreported results, and uses a positive platform allowlist (`governed_platforms`, default `["weixin"]`).

## Setup

Install and enable the plugin from GitHub:

```bash
hermes plugins install JerryLiu369/hermes-super-agent/super-agent
hermes plugins enable super-agent
```

Add the recommended settings to `~/.hermes/config.yaml` and restart the Hermes gateway:

```yaml
delegation:
  gateway_mode: background
  max_iterations: 90
compression:
  in_place: true
plugins:
  entries:
    super-agent:
      allow_gateway_injection: true
```

## Prompts

Delegate long-running work from a messaging chat while keeping the main thread responsive:

```text
Run the full test suite in the background and summarize any failing tests once finished. Meanwhile, keep this chat open for follow-up questions.
```

Check or steer active background workers from the main chat:

```text
List running subagents and steer the active worker to leave config/prod.yaml untouched.
```

## Skills Needed

- Hermes Agent (Python 3.10+) with plugin hook support and `delegate_task`
- `super-agent` plugin (`JerryLiu369/hermes-super-agent/super-agent`)
- Messaging gateway (for example `weixin`, or other platforms added to `governed_platforms`)

## Notes

- **Positive allowlist:** Governance only applies to platforms listed in `governed_platforms` (default `["weixin"]`); CLI, desktop, and cron runs are untouched unless explicitly added.
- **Zero extra model calls:** All turn timers, briefing injection, loop detection, and ledger updates run deterministically in Python using stdlib `sqlite3`.
- **License:** MIT.

## Sources

- Hermes Super Agent repository: <https://github.com/JerryLiu369/hermes-super-agent>
- Hermes Marketplace listing: <https://hermes-agent.nousresearch.com/marketplace/super-agent>
