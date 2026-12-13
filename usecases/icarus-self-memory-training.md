# Icarus: Self-Memory and Replacement-Model Training

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#orchestration--agent-memory) · **Orchestration & Agent Memory**

| At a glance | Details |
| --- | --- |
| **Outcome** | Shared Markdown memory from sessions, exportable as fine-tuning data for a cheaper replacement model. |
| **Requires** | Icarus plugin; writable notes folder; optional Together AI key and Obsidian. |
| **Available** | Plugin |
| **Validation** | Sources linked below; workflow not run during this catalog update. |
<!-- catalog-summary:end -->

**Class:** Ecosystem integration · **Confidence:** Medium-High · **Demo status:** Plugin; not executed for this catalog update

## Pain Point

Every Hermes session produces decisions, reviews, and handoffs that vanish into transcripts. That work is useful twice over: as memory the next session (or another agent) should see, and as training data for a cheaper model that could take over routine tasks. Neither happens unless something captures it deliberately.

## What It Does

Icarus is a Hermes plugin that gives agents a shared memory written as plain Markdown files, then turns the best of that memory into fine-tuning data. Hooks auto-capture decisions and inject relevant context; tools let the agent recall, write, and search entries and see work assigned to it. Entries can be curated by training value, exported as training pairs, and sent to Together AI to fine-tune a replacement model, with a model registry and switch tools to put it into use.

Flow: Hermes session → Icarus hooks capture entries → `FABRIC_DIR` Markdown notes (optionally an Obsidian vault) → `fabric_recall` in later sessions → `fabric_export` / `fabric_train` → fine-tuned replacement model.

Memory tools include `fabric_recall`, `fabric_write`, `fabric_search`, `fabric_pending`, and `fabric_curate`; training tools include `fabric_export`, `fabric_train`, and `fabric_train_status`.

## Setup

```bash
git clone https://github.com/esaradev/icarus-plugin.git
mkdir -p ~/.hermes/plugins/icarus
cp -r icarus-plugin/* ~/.hermes/plugins/icarus/
```

Add to the Hermes profile `.env` (for example `~/.hermes/.env`):

```bash
FABRIC_DIR=~/Documents/my-vault/icarus      # required: where notes are written
ICARUS_OBSIDIAN=1                           # optional: wikilinks and daily notes
OBSIDIAN_VAULT_PATH=~/Documents/my-vault    # optional: vault root
TOGETHER_API_KEY=...                        # optional: training and eval tools
```

Start `hermes chat` and run `/plugins` to confirm Icarus is loaded with its tools and hooks.

## Prompts

Upstream example to initialize the optional Obsidian view:

```text
Set up Obsidian for my notes
```

The agent calls `fabric_init_obsidian`, which creates `.obsidian/app.json` at the vault root and a `daily/` folder.

## Skills Needed

- Icarus plugin in `~/.hermes/plugins/icarus/`
- A writable notes directory (`FABRIC_DIR`)
- Optional: Obsidian as a viewer; a Together AI account for fine-tuning

## Notes

- Not an Obsidian plugin and not an orchestrator; Obsidian is only an optional viewer for the files Icarus writes.
- Fine-tuning sends exported session content to Together AI. Curate or exclude entries that contain secrets or private data before exporting.
- A replacement model trained on a small export will not match the original model on unfamiliar tasks; route only the work it was trained on.

## Sources

- Repository (MIT): <https://github.com/esaradev/icarus-plugin>
- Official Hermes plugin marketplace listing: <https://hermes-agent.nousresearch.com/docs/plugins/icarus>
