---
name: ai-agent-observability
description: Design privacy-aware observability for AI agents and multi-step LLM applications. Use when instrumenting, debugging, evaluating, or operating agent workflows involving model calls, tool execution, handoffs, retrieval, retries, latency, errors, or token usage.
---

# AI Agent Observability & Tracing

## Purpose

Create a practical, privacy-aware observability plan for an AI agent or multi-step LLM application. Produce traces and metrics that help an engineering team understand execution paths, failures, latency, and resource use without collecting unnecessary user content.

This skill is an engineering workflow. It does not require a particular observability vendor and does not guarantee that every framework emits the same telemetry.

## When to activate

Use this skill when asked to:
- Add tracing or metrics to an agent, workflow, or LLM application.
- Diagnose slow, failing, looping, or unexpectedly expensive agent runs.
- Compare agent executions across versions or environments.
- Define dashboards, alerts, or an observability readiness review.
- Adopt OpenTelemetry GenAI semantic conventions.

Do not use it as a substitute for security incident response, privacy/legal review, or production change approval.

## Prerequisites

Collect only what is needed:
- Framework, language, deployment model, and relevant versions.
- A simple description of the agent graph or execution stages.
- Existing telemetry backend and OpenTelemetry SDK/collector, if any.
- Operational objectives (for example, latency, reliability, or budget limits).
- Data classification and retention requirements.

If details are unavailable, mark assumptions explicitly. Never request production secrets, raw customer conversations, credentials, or unrestricted database exports.

## Core model

Represent a run as a trace with bounded, meaningful spans. A useful conceptual hierarchy is:

1. Application request or workflow run.
2. Agent invocation or planning stage, when the framework exposes it.
3. Model inference calls.
4. Tool execution and agent handoffs.
5. Retrieval or external service calls, where supported.
6. Final completion or failure.

Use framework-native instrumentation when it accurately covers the operation. Add manual spans only for important gaps; avoid duplicate spans for the same operation.

OpenTelemetry GenAI semantic conventions are evolving. The dedicated GenAI conventions repository currently labels relevant agent and tool conventions as **Development**. Pin the convention/instrumentation version used by the project, record that version in the implementation notes, and expect schema changes. Do not describe development-stage attributes as stable.

## Repeatable workflow

### 1. Map the execution path

Draw the normal and failure paths:
- Entry point and run identifier.
- Agent steps and delegated agents.
- Model calls.
- Tools, APIs, and data retrieval.
- Retries, timeouts, cancellation, and final status.

Identify which operations are automatic and which require manual instrumentation. Note asynchronous boundaries and streaming behavior.

### 2. Define questions before telemetry

Choose a small set of operational questions, such as:
- Which stage dominates end-to-end latency?
- Which tools fail or time out most often?
- How often do runs retry or terminate unsuccessfully?
- How does token usage vary by workflow version?
- Which deployment or model configuration changed the outcome?

For each question, define a measurable signal and its owner. Avoid collecting data merely because an attribute is available.

### 3. Select semantic conventions carefully

Review the current OpenTelemetry GenAI semantic-conventions documentation and the instrumentation documentation for the exact framework/version.

Where supported, consider:
- Agent invocation spans.
- Model inference spans and duration.
- Tool execution spans and duration.
- Error status and low-cardinality error classification.
- Token usage metrics when emitted reliably.
- Streaming timing metrics where supported.
- Trace context propagation across service boundaries.

Do not copy attribute names from an old blog post without checking the current specification. Keep vendor-specific fields separate from standard fields and document any translation layer.

### 4. Instrument with bounded context

For each span, prefer operational metadata:
- Environment and service version.
- Workflow or agent type using a bounded vocabulary.
- Operation category.
- Tool name from an approved registry.
- Outcome, retry count, and duration.
- Provider/model identifiers only where permitted and useful.

Use stable, low-cardinality values. Do not put user IDs, email addresses, prompt text, model responses, access tokens, full tool arguments, retrieved documents, or personal records into span names or metric labels.

If content capture is genuinely required for a controlled evaluation, use a separately approved, access-restricted, short-retention data path. Redact before export and document consent, purpose, access, and deletion controls.

### 5. Add failure semantics

Represent failures consistently:
- Mark failed spans with the appropriate status.
- Record a bounded error category, not raw secrets or user content.
- Distinguish timeout, cancellation, validation failure, provider error, tool error, and policy refusal where the application can reliably identify them.
- Link retries to the same logical operation without hiding repeated attempts.
- Preserve parent/child relationships across asynchronous work.

Do not silently convert failures into successful spans.

### 6. Build useful dashboards

Start with a small operational dashboard:
- Run count and success/failure rate.
- End-to-end latency percentiles.
- Latency by workflow stage and tool.
- Retry and timeout rates.
- Token usage by provider/model where available.
- Estimated cost only when the pricing source, date, and calculation are documented.
- Telemetry coverage and dropped-span indicators.

Use trace exemplars or links to representative traces where the backend supports them. Avoid high-cardinality metric labels such as trace IDs, user IDs, prompt hashes, or arbitrary tool arguments.

### 7. Define alerts and evaluation boundaries

Create alerts only for actionable symptoms with an owner and runbook. Examples include sustained failure-rate increases, latency objective breaches, or a sudden increase in retry volume.

Keep operational observability separate from quality evaluation:
- Traces explain what happened.
- Evaluations assess whether outputs met task-specific criteria.
- Human review remains necessary for high-impact decisions.

Do not infer answer correctness from a successful HTTP response or a completed trace.

### 8. Validate before rollout

In a non-production environment:
- Verify trace parentage and propagation.
- Confirm each important model/tool operation appears once.
- Exercise success, error, timeout, retry, cancellation, and streaming paths.
- Check that sensitive fields are absent from exported telemetry.
- Verify sampling does not erase required error evidence.
- Confirm dashboards handle missing metrics honestly.
- Measure telemetry overhead and collector backpressure.
- Test retention and access controls.

Roll out incrementally and provide a rollback switch for instrumentation.

## Deliverables

Produce:
1. Execution-path diagram or concise span tree.
2. Instrumentation and convention-version matrix.
3. Attribute allowlist and sensitive-data denylist.
4. Dashboard and alert specification.
5. Test plan with observed outcomes.
6. Rollout, sampling, retention, and rollback notes.
7. Known gaps and framework-specific limitations.

## Example

For a customer-support assistant, trace one request through the orchestration entrypoint, policy check, knowledge retrieval, model inference, and response assembly. Record durations, bounded operation names, status, and retry count. Do not record the customer's message, retrieved private documents, or full model output in telemetry. If quality review is needed, use a separately governed evaluation dataset.

## Compatibility

The workflow is conceptually portable across OpenTelemetry-compatible languages and backends. Actual span names, attributes, automatic instrumentation, and metrics differ by framework and version. Verify support in the chosen SDK, agent framework, collector, and backend before claiming compatibility.

## Safety and privacy constraints

- Never commit credentials, API keys, access tokens, or production telemetry dumps.
- Do not export raw prompts, completions, tool payloads, personal data, or confidential retrieved content by default.
- Apply data minimization, redaction, access control, retention limits, and deletion procedures.
- Treat telemetry backends as sensitive systems.
- Avoid unbounded/high-cardinality labels.
- Do not enable content capture without explicit authorization and a documented purpose.
- Do not change production instrumentation or retention settings without owner approval.

## Quality checklist

- [ ] Execution path and async boundaries documented.
- [ ] Framework and convention versions recorded.
- [ ] Development-stage conventions clearly identified.
- [ ] Important model, agent, and tool operations traced without duplication.
- [ ] Success, error, timeout, retry, cancellation, and streaming paths tested.
- [ ] Sensitive content excluded by default.
- [ ] Metric labels are bounded and low-cardinality.
- [ ] Dashboard units, percentiles, and cost assumptions documented.
- [ ] Alerts have owners and runbooks.
- [ ] Sampling, retention, access, and rollback reviewed.
- [ ] Compatibility claims verified against actual versions.

## Research references

Checked: 2026-12-08.

- OpenTelemetry GenAI semantic conventions — agent/framework spans: https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-agent-spans.md
- OpenTelemetry GenAI semantic conventions — tool execution: https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/execute-tool.md
- OpenTelemetry GenAI semantic conventions — client spans: https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-spans.md
- OpenTelemetry semantic conventions repository: https://github.com/open-telemetry/semantic-conventions-genai
- OpenTelemetry Collector documentation: https://opentelemetry.io/docs/collector/

The GenAI agent and tool documents were marked Development when checked. Re-check upstream status and breaking changes before each implementation.
