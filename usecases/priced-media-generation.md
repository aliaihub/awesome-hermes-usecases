# Priced Media Generation with a Spend Ceiling

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#hosting--model-providers) · **Hosting & Model Providers**

| At a glance | Details |
| --- | --- |
| **Outcome** | Image, video, music and speech output under a quoted per-call spend ceiling. |
| **Requires** | MartLLM API key with prepaid balance; martllm-mcp-local via npx; Node 18+. |
| **Available** | Plugin |
| **Validation** | Sources linked below; workflow not run during this catalog redesign. |
<!-- catalog-summary:end -->

**Class:** Vendor integration (maker-maintained) · **Confidence:** Medium · **Demo status:** MCP server, run end to end

## Pain Point

Asking an agent for a video or a voice clip means handing spend control to a model that cannot see a price page. The usual outcome is either a very short `max_tokens` gamble or a bill found afterwards. Media jobs are also long: a video can take minutes, so a synchronous call with no budget is the wrong shape.

## What It Does

[MartLLM](https://martllm.com) is a marketplace in front of third-party model providers: several sellers offer each model and a request is billed at the cheapest live offer. Every media job can be priced first, and the priced ceiling then binds the call.

The local MCP server exposes four tools:

- `list_models` — media models for one modality, with the cheapest offer price on each
- `get_model` — one model by id, with offers and prices
- `quote` — returns `cost_usd` and `max_cost_usd` for a call that has not run
- `generate` — runs it, and refuses before charging if the ceiling is too low

Flow: `list_models` → `quote` → `generate` with `max_cost_usd` from the quote → artifact. For speech the server writes the file to `~/.martllm/output/` and returns the path. Video returns a job to poll.

The catalogue is 1,473 models, of which 287 produce images, 573 video, 74 music and 47 audio (counted twice from the public model endpoint).

## Setup

```bash
npx -y github:AL-Global-Org/martllm-mcp-local
```

Add to Hermes's MCP server config:

```yaml
mcp_servers:
  martllm:
    command: npx
    args: ["-y", "github:AL-Global-Org/martllm-mcp-local"]
    env:
      MARTLLM_API_KEY: "<your key>"
```

The key comes from <https://martllm.com/dashboard/keys>. Reading the catalogue and asking for a quote work without one.

## Prompts

```text
List the five cheapest image models that are currently available, quote one
1024x1024 image on the first, and generate it inside the quoted ceiling.
```

```text
I need a 5-second clip of a red ball bouncing. Quote the three cheapest video
models for that prompt and show me the ceilings before spending anything.
```

```text
Say "your order shipped" with the cheapest audio model, quoting first and
staying inside the ceiling.
```

## Skills Needed

- MCP server support in Hermes (built in)
- Node 18 or newer for the local server
- A funded balance and an API key; the catalogue and the price tools need neither

## Licensing

The MCP server is MIT. The models are third-party and each provider's own terms apply to the media it produces. The hosted endpoint at `https://api.martllm.com/mcp` is closed source; the local server is the open one.

## Notes

- **Not free.** Prepaid, $5 minimum top-up, no sign-up credit. Quoting is free; generation spends balance.
- **Marketplace, not a lab.** MartLLM does not own the models, so quality and latency are the provider's, and the cheapest offer for a model is also not always the best one.
- **A `max_cost` refusal is the feature, not an error.** `400 max_cost_too_low` means the ceiling was under the quote; re-quote and raise it deliberately.
- `quote` prices media only and refuses chat models.

## Sources

- Project site: <https://martllm.com>
- MCP documentation: <https://martllm.com/docs/mcp>
- Local MCP server: <https://github.com/AL-Global-Org/martllm-mcp-local>
