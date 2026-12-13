# OpenTelemetry Tracing for Hermes Runs

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#observability--evaluation) · **Observability & Evaluation**

| At a glance | Details |
| --- | --- |
| **Outcome** | One trace per turn with model, tool, approval, and sub-agent spans plus token and cost metrics. |
| **Requires** | hermes_otel plugin; an OTLP backend such as Phoenix, Langfuse, or Jaeger. |
| **Available** | Plugin |
| **Validation** | Sources linked below; workflow not run during this catalog update. |
<!-- catalog-summary:end -->

**Class:** Ecosystem integration · **Confidence:** High · **Demo status:** Plugin; not executed for this catalog update

## Pain Point

When a Hermes turn is slow, expensive, or wrong, the chat transcript does not show where the time and tokens went: which API call retried, which tool timed out, which sub-agent burned the budget, or how long an approval sat waiting. Hermes' core gateway monitoring is content-free by design and does not produce per-run traces.

## What It Does

`hermes-otel` maps Hermes lifecycle hooks onto OpenTelemetry. Each turn becomes one trace: a root `agent` / `cron` span, `skill.{name}` spans for loaded skills, `llm.{model}` and `api.{model}` spans with token counts, cost, and finish reason, `tool.{name}` spans with outcome (`completed`, `error`, `timeout`, `blocked`, `cancelled`), `approval.{pattern}` spans with wait time and decision, and `subagent.{role}` spans with the child's own trace nested inside. Attributes are emitted in both OpenInference and OTel GenAI conventions, so Phoenix, Langfuse, LangSmith, Jaeger, Tempo, Honeycomb and other OTLP backends need no custom mapping.

It also adds an **OTel** tab to `hermes dashboard`, an OpenTelemetry page in Hermes Desktop, and a bundled `hermes_otel:observability` skill so you can ask the agent about its own traces.

## Setup

```bash
hermes plugins install hermes_otel
hermes plugins enable hermes_otel   # installing does not enable
```

Hermes 0.21+ installs the plugin's Python dependencies automatically. Restart the gateway if it is running.

One backend needs only an environment variable:

```bash
export OTEL_PHOENIX_ENDPOINT=http://localhost:6006/v1/traces
```

For several backends, create `~/.hermes/hermes_otel.yaml`:

```yaml
project_name: hermes-agent
backends:
  - type: phoenix
    endpoint: http://localhost:6006/v1/traces
  - type: lgtm
    endpoint: http://localhost:4318/v1/traces
    metrics: true
capture_logs: true
```

Set `HERMES_OTEL_DEBUG=true` if no data appears.

## Prompts

Upstream examples for the bundled observability skill:

```text
Why was my last turn slow?
What did this session cost?
How often was the deployer skill loaded this week?
```

The skill wraps a read-only query script (`status`, `traces`, `trace`, `span`, `sessions`, `stats`, `metrics`, `logs`, read-only `sql`).

## Skills Needed

- `hermes_otel` plugin (Hermes plugin catalog)
- An OTLP backend such as Phoenix, Langfuse, Jaeger, Tempo, or Grafana LGTM (optional for the built-in dashboard view)

## Notes

- **Content leaves the machine.** The default `content_capture: full` sends complete prompts and responses to every configured backend. Lower it before pointing at a shared or hosted backend.
- Runs alongside Hermes' core gateway monitoring and the bundled Langfuse plugin; it does not replace either.
- Each Hermes profile has its own install and settings; a multiplexed gateway traces each profile under its own name.
- Exporting is non-blocking, so a slow backend does not stall the agent.

## Sources

- Repository (Apache-2.0): <https://github.com/briancaffey/hermes-otel>
- Documentation: <https://briancaffey.github.io/hermes-otel/>
- Hermes gateway monitoring (core, for comparison): <https://hermes-agent.nousresearch.com/docs/developer-guide/gateway-monitoring>
- Official Hermes plugin marketplace listing: <https://hermes-agent.nousresearch.com/docs/plugins/hermes_otel>
