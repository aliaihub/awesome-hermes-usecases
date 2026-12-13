# LCM-X: Lossless Context Engine

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#orchestration--agent-memory) · **Orchestration & Agent Memory**

| At a glance | Details |
| --- | --- |
| **Outcome** | Bounded prompts with every raw turn kept and recoverable after compaction. |
| **Requires** | hermes-lcm-x plugin; local SQLite; optional embedding and reranking keys. |
| **Available** | Plugin |
| **Validation** | Sources linked below; workflow not run during this catalog update. |
<!-- catalog-summary:end -->

**Class:** Ecosystem integration · **Confidence:** Medium-High · **Demo status:** Plugin; not executed for this catalog update

## Pain Point

Long Hermes sessions hit the context limit and get compacted. The summary keeps the gist but drops exact details: the error string, the number someone quoted, the file path from two hours ago. Once compacted away, the agent cannot get them back.

## What It Does

LCM-X replaces Hermes' one-shot context compression with a SQLite-backed, DAG-based context engine. The live prompt stays bounded, but every raw message is kept in a local `lcm.db`, and summaries form a DAG that points back to their sources. The agent gets `lcm_*` tools to recover exact detail after compaction: `lcm_grep` for the current session, `lcm_recall` for meaning-based search across all conversations, `lcm_expand` to recover source messages behind a summary, `lcm_recent` for time-bounded rollups, `lcm_load_session` for a raw transcript page, and `lcm_status` for health and storage counts.

Flow: Hermes turn → LCM-X context engine (bounded prompt) → raw messages + summary DAG in SQLite → `lcm_*` recall tools when the agent needs exact detail.

## Setup

```bash
hermes plugins install hermes-lcm-x --enable
hermes config set context.engine lcm-x
```

Restart Hermes. The equivalent config:

```yaml
plugins:
  enabled:
    - hermes-lcm-x
context:
  engine: lcm-x
```

Both names matter: `hermes-lcm-x` is the plugin manifest name and `lcm-x` is the runtime context-engine name. The default local setup needs no API key; cloud embeddings and Voyage reranking are optional.

## Prompts

Upstream first check, after sending any message:

```text
Call lcm_status.
```

It reports runtime health, context pressure, configuration, and storage counts for the active session. Recall-style asks then route to the `lcm_*` tools, for example asking what was decided in an earlier session.

## Skills Needed

- `hermes-lcm-x` plugin (Hermes plugin catalog)
- Bundled `hermes-lcm` skill
- Optional: embedding / reranking provider keys

## Notes

- From v0.24.0 the plugin was renamed to `hermes-lcm-x` / `lcm-x`. This is a breaking change for older `hermes-lcm` installs; follow the upstream migration section. `lcm.db`, the `lcm:` config block, `LCM_*` variables, and `lcm_*` tool names are unchanged.
- The catalog install pins a version that can trail the latest GitHub release by a few days.
- "Nothing is lost" has documented exceptions: opt-in sensitive-pattern redaction, ignore patterns, and the operator's `/lcm doctor clean apply` delete content by design.
- Benchmark placements in the README are contributor-run OmniMemEval results; treat them as the project's own evidence.
- Based on the LCM paper (Ehrlich & Blackman, 2026) and inspired by lossless-claw for OpenClaw.

## Sources

- Repository (MIT): <https://github.com/electricsheephq/lcm-x>
- Releases and known issues: <https://github.com/electricsheephq/lcm-x/releases>
- Official Hermes plugin marketplace listing: <https://hermes-agent.nousresearch.com/docs/plugins/hermes-lcm-x>
- Project site: <https://losslesscontext.com/>
