# Super Hermes: Self-Written Analysis Prisms with Blind-Spot Reports

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#knowledge--research) · **Knowledge & Research**

| At a glance | Details |
| --- | --- |
| **Outcome** | Code or document analysis with a report of what the lens examined and what it skipped. |
| **Requires** | Five prism-* skills from the Skills Hub; any Hermes-supported model. |
| **Available** | Skill |
| **Validation** | Sources linked below; workflow not run during this catalog update. |
<!-- catalog-summary:end -->

**Class:** Ecosystem integration · **Confidence:** Medium · **Demo status:** Skills; not executed for this catalog update

## Pain Point

Ask an agent to review code or a plan and you usually get a surface checklist: a few named patterns and generic advice, with no indication of what the review did not examine. You cannot tell whether "no security issues" means none were found or none were looked for.

## What It Does

Super Hermes is a set of Hermes skills built around "prisms": task-specific analysis instructions. Before a complex analysis, the agent writes its own prism for the artifact, runs it, and reports both its findings and a constraint report of what that lens maximized and what it skipped. Seven pre-written prisms ship with the `prism-scan` skill (error resilience, conservation laws, critical-path optimization, identity vs. behavior, information loss, assumption inversion, and temporal simulation).

| Skill | What it does |
| --- | --- |
| `/prism-scan` | Generate a lens for this artifact, run it, report findings and constraints |
| `/prism-full` | Multi-pass analysis where later passes attack earlier findings |
| `/prism-3way` | WHERE / WHEN / WHY passes plus a synthesis; works on code, business plans, or strategy documents |
| `/prism-discover` | Map every possible analysis domain for an artifact |
| `/prism-reflect` | Findings plus analysis of what the analysis concealed |

## Setup

Install from the Skills Hub (no clone needed):

```bash
hermes skills install Cranot/super-hermes/skills/prism-scan
hermes skills install Cranot/super-hermes/skills/prism-full
hermes skills install Cranot/super-hermes/skills/prism-3way
hermes skills install Cranot/super-hermes/skills/prism-discover
hermes skills install Cranot/super-hermes/skills/prism-reflect
```

`prism-scan` brings the seven proven prisms as reference files. Works with any model Hermes supports.

## Prompts

Upstream examples:

```text
/prism-scan code.py
/prism-reflect code.py
/prism-scan other_file.py
```

`/prism-reflect` saves its constraint report to `.prism-history.md`; a later `/prism-scan` reads that file and adjusts its lens to cover past gaps. Add "focusing on X" to direct a scan.

## Skills Needed

- The five `prism-*` skills from `Cranot/super-hermes`
- Any Hermes-supported model

## Notes

- Comparison figures in the README (bug counts, word counts, prism scores) come from the author's own runs and AI-judged scoring on open-source files; treat them as the project's evidence, not an independent benchmark.
- Outputs are longer than a vanilla review. The README reports similar cost per run; `/prism-reflect` uses two to three calls.
- Strong claims such as "structural impossibility" are model reasoning. Check them against the cited line references before acting on them.
- The prisms are plain prompt files and also work outside Hermes as system prompts.

## Sources

- Repository (MIT): <https://github.com/Cranot/super-hermes>
- Research repository with raw outputs: <https://github.com/Cranot/agi-in-md>
