# Factonio: Feature Request to Tested Pull Request

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#coding--engineering) · **Coding & Engineering**

| At a glance | Details |
| --- | --- |
| **Outcome** | A spec, acceptance contract, parallel build, and cross-vendor verification before a PR opens. |
| **Requires** | Factonio plugin; git plus gh or glab; Build and Verify models from different vendors. |
| **Available** | Plugin |
| **Validation** | Sources linked below; workflow not run during this catalog update. |
<!-- catalog-summary:end -->

**Class:** Ecosystem integration · **Confidence:** Medium-High · **Demo status:** Plugin; not executed for this catalog update

## Pain Point

Coding agents open pull requests quickly, but the result often has weakened tests, unhandled edge cases, and a review done by the same model that wrote the code. Someone still has to define what "done" means and check it independently.

## What It Does

Factonio is a Hermes plugin that runs each feature request through four phases on a headless `factonio` worker profile, then opens a pull request, merge request, or local branch:

1. **Define** writes a specification (`spec.md`), an acceptance contract (`acceptance.md`), and hidden "holdout" test scenarios.
2. **Design** (optional, UI work only) builds previews.
3. **Build** runs each unit of work in a parallel git worktree.
4. **Verify** first runs mechanical checks (lint, types, tests, coverage, dependency rules, property and mutation tests) on the exact commit, then AI checks. The Verify model is meant to come from a different vendor family than Build.

A Hermes Desktop sidebar shows work, a ledger, and insights, and lets you approve and land from the chat. First-class stacks are Python, JS/TS, Go, and Rust.

## Setup

Prerequisites: Hermes Agent, `git`, and an authenticated `gh` (GitHub) or `glab` (GitLab). Linux or macOS; Windows only through WSL2.

```bash
hermes plugins install https://github.com/omnim-ai/factonio
hermes plugins enable factonio
hermes factonio init --apply-config
hermes factonio doctor
```

Set the phase models (`factonio_define`, `factonio_build`, `factonio_verify`, and optional slots) under `hermes model` → **Auxiliary Models**, then check them:

```bash
hermes factonio models
```

Register a repository:

```bash
hermes factonio add owner/repo                    # GitHub
hermes factonio add --local --path ~/src/app      # local Git checkout
```

## Prompts

From the upstream quick start: ask your Hermes chat to onboard `owner/repo`, then to build a feature on it. Edit settings later with `hermes factonio update`.

## Skills Needed

- Factonio plugin and its headless worker profile
- `gh` or `glab` (not needed for local-only repositories)
- At least two model providers from different vendor families (Build and Verify)

## Notes

- Using a different vendor for Verify than for Build is the core safeguard; with one model for both, the independent check is weaker.
- Mechanical verification runs before any AI check and fails fast, which saves model spend on broken builds.
- Native Windows is unsupported. Under WSL2, keep the Hermes home and repositories on the Linux filesystem, not `/mnt/c/`.
- Compare with [oh-my-hermes](oh-my-hermes-parallel-lanes.md) (parallel lanes for one goal) and [deterministic workflow delegation](deterministic-workflow-delegation.md).

## Sources

- Repository (MIT): <https://github.com/omnim-ai/factonio>
- Manual: <https://factonio.omnim.ai/docs/>
- Official Hermes plugin marketplace listing: <https://hermes-agent.nousresearch.com/docs/plugins/factonio>
