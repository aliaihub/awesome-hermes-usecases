# GBrain: Cited Markdown Memory over MCP

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#orchestration--agent-memory) · **Orchestration & Agent Memory**

| At a glance | Details |
| --- | --- |
| **Outcome** | Cited answers from a typed graph over your Markdown notes, shared with other agents over MCP. |
| **Requires** | GBrain CLI (Bun or release binary); Hermes MCP client; optional Postgres + pgvector. |
| **Available** | Project |
| **Validation** | Sources linked below; workflow not run during this catalog update. |
<!-- catalog-summary:end -->

**Class:** Ecosystem integration · **Confidence:** Medium-High · **Demo status:** Docs + runbook; not executed for this catalog update

## Pain Point

Agent memory usually lives in one tool's private store. A decision recorded in Hermes is invisible to the coding agent you use next, the memory cannot be read or diffed as ordinary files, and answers built from it rarely say which note they came from.

## What It Does

GBrain indexes a folder of plain Markdown notes. `[[wikilinks]]` and frontmatter become typed graph edges, and the index lives in local PGLite (keyword search plus the typed graph, no API keys) or Postgres with pgvector for hybrid search. Hermes connects to it as a local stdio MCP server, so the same brain can also be shared with Claude Code, Codex, Cursor, or ChatGPT.

Flow: Markdown folder → `gbrain import` / sync → PGLite or Postgres index → `gbrain serve` (stdio MCP) → Hermes memory verbs (`recall`, `remember`, `entity`, …) → cited answers that name the source pages and flag gaps.

## Setup

Self-hosted, keyless default (macOS or Linux, Bun 1.4.4+). GBrain is **not** on npm; the `gbrain` npm package is unrelated.

```bash
bun install -g github:garrytan/gbrain#stable
gbrain --version

# Index your notes without embeddings, then check retrieval
gbrain import <path-to-markdown-folder> --no-embed
gbrain search "pricing"

# Register with Hermes (runs `hermes mcp add`, verifies with `hermes mcp test gbrain`,
# and adds a brain-first block to $HERMES_HOME/SOUL.md)
gbrain setup hermes
```

Registering by hand, per the upstream Hermes guide:

```bash
printf 'Y\n' | hermes mcp add gbrain --env GBRAIN_HOME=$HOME --connect-timeout 60 \
  --command $(which gbrain) --args serve --surface starter --advertise verbs
hermes mcp list
hermes mcp test gbrain
```

Start a new Hermes session after registering.

## Prompts

Upstream verification flow:

```text
Remember that the Q3 launch moved to October 12.
```

Then, in a **new** session:

```text
When is the Q3 launch?
```

Upstream illustrative query over a linked people/company/meeting brain:

```text
What do I need to know before my meeting with Alice tomorrow?
```

## Skills Needed

- GBrain CLI (Bun install or the checksummed release binary)
- Hermes MCP client (`hermes mcp add`)
- Optional: Postgres + pgvector and an embedding key for hybrid search; hosted gbrain.io for an always-on brain

## Notes

- `gbrain setup hermes` exists because Hermes refuses an agent's own edits to `config.yaml`; let setup (or a human) do the registration.
- Upstream gotchas for the by-hand route: `--args` must be the last option, pipe `Y` in non-interactive shells, and `hermes mcp add` exits 0 even when the handshake fails, so verify with `hermes mcp test`.
- The README publishes both wins and losses from its own eval suite (for example, whole-conversation paste beats it on window-sized chats). Skip it when your notes fit cheaply in one prompt.
- Telemetry is opt-in. Project status is `0.x` with a `#stable` channel.

## Sources

- Repository (MIT): <https://github.com/garrytan/gbrain>
- Hermes MCP registration guide: <https://github.com/garrytan/gbrain/blob/master/docs/mcp/HERMES.md>
- Hosted service and project site: <https://gbrain.io/>
