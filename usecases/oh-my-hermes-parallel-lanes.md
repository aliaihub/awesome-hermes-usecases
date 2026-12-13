# oh-my-hermes: Parallel Coding Lanes with Verification

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#coding--engineering) · **Coding & Engineering**

| At a glance | Details |
| --- | --- |
| **Outcome** | A coding goal split into a verified graph of parallel lanes, each on its own model. |
| **Requires** | oh-my-hermes CLI and routing skill; Hermes gateway; model providers per lane. |
| **Available** | Project |
| **Validation** | Sources linked below; workflow not run during this catalog update. |
<!-- catalog-summary:end -->

**Class:** Ecosystem integration · **Confidence:** Medium-High · **Demo status:** Docs + runbook; not executed for this catalog update

## Pain Point

A single agent loop works through a large coding goal one step at a time, on one model, and tends to report work as "done" before anything was tested. Splitting the goal across specialists and models by hand, and checking each piece, is the orchestration work you wanted to avoid.

## What It Does

oh-my-hermes (OMH) is an independent operating layer on top of Hermes Agent. It does not patch or replace Hermes; you keep talking to Hermes, and OMH assigns work to "lanes". `/dag-ulw` turns a goal into a graph of small nodes. Ready nodes run in parallel, each tagged with a work category (`ultrabrain`, `deep`, `visual-engineering`, `quick`, …) that picks its model chain and reasoning effort. Nodes running at the same time never share a write scope. A separate node checks the goal, and failed nodes are repaired before the report.

Every status names its stage and evidence level (`Plan · not run`, `Code · reported done`, `Test · verified`); a run only counts as verified when a test, review, or CI gate passed. A router loads `omh-*` specialist skills (frontend, backend, Rust, security review, verification gates) as needed. Optional extras: LSP-backed renames and references, reviewed long-term memory, and a native TUI with a live lane tree.

## Setup

```sh
curl -fsSL https://omher.app/install | sh
omh setup
omh doctor
omh model        # pick the model chain for each lane category
```

Skill-only route through Hermes' own skills tap:

```sh
hermes skills tap add rlaope/oh-my-hermes
hermes skills install rlaope/oh-my-hermes/skills/omh-routing --yes
```

Windows and other install options are in the upstream `docs/INSTALLATION.md`.

## Prompts

```text
/dag-ulw <your goal>
```

OMH prints the node graph, then a live lane tree with each lane's model, effort, and tokens. Agents can be steered or interrupted from the agent list.

## Skills Needed

- Hermes Agent with a gateway
- oh-my-hermes (`omh`) and its routing skill
- Model providers for each lane category; optionally a language server for `lsp_tools`

## Notes

- Unofficial and independent of Nous Research. The "ultrawork" concept comes from OmO (oh-my-openagent).
- More lanes means more parallel model calls; configure each category's model chain with cost in mind. When a provider rejects a model, the chain moves to the next one rather than silently downgrading.
- Memory candidates are kept, refused, or deferred with a written reason; Hermes-owned memory files are only read, not modified.
- LSP tools are off by default.

## Sources

- Repository (MIT): <https://github.com/rlaope/oh-my-hermes>
- Installation guide: <https://github.com/rlaope/oh-my-hermes/blob/main/docs/INSTALLATION.md>
- Project site and installer: <https://omher.app/>
