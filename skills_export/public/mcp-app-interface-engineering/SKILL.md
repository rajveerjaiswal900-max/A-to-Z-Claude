---
name: mcp-app-interface-engineering
description: Design, implement, and validate interactive user interfaces delivered by Model Context Protocol (MCP) servers into compatible AI chat hosts. Use when building MCP Apps, tool-linked dashboards, forms, visualizations, multi-step interfaces, or auditing host interoperability, sandboxing, accessibility, and fallback behavior.
---

# MCP App Interface Engineering

## Purpose

Build an interactive interface that is delivered by an MCP server and rendered inside an AI host conversation. Treat the server tool, UI resource, host bridge, and user experience as one versioned integration—not as an ordinary standalone web page.

This skill is a design, implementation, and verification workflow. It does not guarantee that a particular assistant product supports MCP Apps. Verify the target host's current support and negotiated capabilities before choosing this architecture.

## When to activate

Use this skill when a task involves:
- MCP Apps or the `io.modelcontextprotocol/ui` extension.
- Tool-linked interactive charts, forms, editors, dashboards, previews, or multi-step workflows inside an AI conversation.
- A server that returns a `ui://` resource for a host-rendered interface.
- Cross-host testing, sandbox permissions, host-to-app messaging, or accessibility of embedded MCP interfaces.

Do not use it as a substitute for general frontend design when no MCP host integration is required.

## Prerequisites and tools

- A clearly identified MCP server and at least one intended host/client.
- The current stable MCP Apps specification and SDK documentation.
- A supported development runtime and test harness for the chosen SDK.
- A browser or host test environment capable of inspecting iframe behavior and messages.
- Test fixtures containing synthetic, non-sensitive data.

Pin SDK and protocol versions. Do not assume that an SDK's latest development branch is compatible with a stable specification.

## Architecture model

Keep these boundaries explicit:

1. **MCP tool contract:** typed inputs, outputs, errors, authorization, and side effects.
2. **UI resource:** a versioned `ui://` resource with an explicit content type and bounded data requirements.
3. **Host bridge:** negotiated capabilities and documented message methods only.
4. **Sandbox:** host-controlled iframe isolation, content security policy, and narrowly scoped permissions.
5. **Application state:** distinguish ephemeral UI state from server-persisted state and authoritative business records.

The host controls the rendering and sandbox environment. Never assume the embedded app has ordinary browser privileges or direct access to host internals.

## Repeatable workflow

### 1. Establish the compatibility target

- Name each intended host, product version, and deployment mode.
- Check the host's current MCP Apps support matrix and supported specification version.
- Record whether extension negotiation, resource loading, tool invocation, and bidirectional messaging are supported.
- Define a text-only or link-based fallback for hosts that do not support the UI extension.

### 2. Define the user task and tool contract

- Describe the user outcome in one sentence.
- Separate read-only operations from writes and irreversible actions.
- Specify input schemas, output schemas, validation errors, pagination, loading states, and cancellation behavior.
- Require explicit user confirmation for consequential writes, purchases, deletion, publication, or external communication.
- Treat tool results and resource contents as untrusted data.

### 3. Design the interaction before coding

- Sketch the smallest interface that completes the task.
- Choose an appropriate interaction pattern: compact form, status panel, table, chart, editor, or guided sequence.
- Define empty, loading, partial, success, error, offline, and permission-denied states.
- Keep critical status and next actions understandable without color alone.
- Plan keyboard navigation, visible focus, labels, headings, and screen-reader announcements.

### 4. Implement the UI resource and linkage

- Follow the stable MCP Apps resource declaration and tool metadata conventions.
- Keep the UI resource identifier stable and version the contract when breaking changes are necessary.
- Validate every value received from tools before rendering it.
- Render untrusted strings as text; avoid unsafe HTML injection and dynamic code execution.
- Keep secrets and privileged credentials on the server. Never embed API keys in HTML, JavaScript bundles, URLs, or client-visible tool results.
- Minimize dependencies and avoid loading arbitrary third-party scripts into the embedded interface.

### 5. Implement host communication defensively

- Use only documented bridge methods and negotiated capabilities.
- Validate message shape, type, size, and expected origin/context where the SDK provides those guarantees.
- Handle missing capabilities and rejected requests without crashing the interface.
- Prevent message loops and duplicate side effects.
- Make tool invocation outcomes visible and distinguish a host transport failure from a server-side task failure.
- Do not treat a UI message as authorization; enforce permissions again on the server.

### 6. Apply sandbox and content-security controls

- Preserve the host's required iframe sandboxing; do not request broader permissions than the feature needs.
- Define a restrictive content security policy and explicit resource origins.
- Avoid wildcard network destinations and unnecessary cross-origin access.
- Do not store authentication tokens in local storage or expose them to the embedded page.
- Ensure server-side authorization is checked for every protected tool operation.
- Log security-relevant outcomes without recording secrets or sensitive payloads.

### 7. Test across hosts and failure modes

Create a compatibility matrix for each target host. Test:
- Extension negotiation and unsupported-host fallback.
- UI resource loading, MIME/content type, and version handling.
- Tool-to-UI linkage and host-to-app messages.
- Narrow and wide viewports, resizing, and high zoom.
- Keyboard-only operation and screen-reader labels.
- Slow responses, timeouts, retries, cancellation, and malformed tool data.
- Expired authorization and permission denial.
- Repeated clicks, duplicate submissions, and interrupted write operations.
- CSP violations and blocked external resources.

Do not report a host as compatible based only on successful local browser rendering.

### 8. Release and maintain

Deliver a versioned tool/UI contract, host support matrix, security notes, test evidence, and fallback behavior. Pin tested SDK versions. Re-run the matrix when the host, SDK, specification, or tool schema changes. Document known unsupported hosts instead of silently degrading.

## Deliverables

- User-flow and component outline.
- MCP tool input/output contract.
- UI resource and tool-linkage implementation plan.
- Host capability and compatibility matrix.
- Accessibility and responsive QA checklist.
- Threat model covering untrusted data, message handling, sandbox, CSP, and authorization.
- Test report with host/version, results, and known limitations.
- Text-only fallback for unsupported hosts.

## Example request

"Build an MCP tool that previews a sales report as an interactive chart and filter panel inside supported AI chat hosts. Users can inspect results, change filters, and export a sanitized report. Keep export read-only, require confirmation before any external sharing, and provide a text summary when the host cannot render MCP Apps."

Expected result: a tool contract, UI resource design, safe bridge flow, host support matrix, accessible interface, test plan, and documented fallback—not an assumption that every MCP client renders the same UI.

## Quality checklist

- [ ] Target host and exact support level are documented.
- [ ] Stable specification and SDK versions are pinned.
- [ ] Tool schemas and side effects are explicit.
- [ ] UI resource is linked using documented MCP Apps conventions.
- [ ] No secrets or privileged tokens reach the UI.
- [ ] Untrusted tool data is validated and safely rendered.
- [ ] Sandbox, CSP, network destinations, and permissions are least-privilege.
- [ ] Server independently authorizes protected operations.
- [ ] Confirmation gates protect consequential actions.
- [ ] Loading, empty, error, timeout, cancellation, and fallback states work.
- [ ] Keyboard, screen-reader, zoom, and responsive checks pass.
- [ ] Every claimed host was tested; unsupported hosts are listed.
- [ ] Test evidence and version information accompany release.

## Safety and limitations

- MCP Apps is an optional extension; host support and feature coverage vary. Capability negotiation and a fallback are mandatory.
- The stable extension specification is versioned separately from drafts. Do not mix draft-only features into a stable implementation without labeling them experimental.
- Sandboxing reduces risk but does not replace server-side authorization, input validation, or secure deployment.
- Treat tool output, resource content, and user-provided data as untrusted.
- Never expose credentials, personal data, or confidential business records in client-visible resources or telemetry.
- This skill does not certify security or guarantee conformance. Use the current specification, SDK guidance, and host-specific documentation.

## Platform compatibility

The workflow is portable as engineering guidance. Implementation is compatible only with MCP servers, SDKs, and hosts that support the relevant MCP Apps specification and negotiated extension capabilities. The official project documents a stable specification dated 2026-01-26; verify each host's current support before claiming compatibility. Non-supporting hosts must receive a useful text or link fallback.

## Research references

Checked: 2026-12-15.

- MCP Apps official specification (stable 2026-01-26): https://github.com/modelcontextprotocol/ext-apps/blob/main/specification/2026-01-26/apps.mdx
- Official MCP Apps SDK and examples: https://github.com/modelcontextprotocol/ext-apps
- MCP Apps API documentation: https://apps.extensions.modelcontextprotocol.io/api/
- MCP Apps Working Group and conformance work: https://modelcontextprotocol.io/community/working-groups/apps
- MCP 2026 specification release-candidate overview (development status; do not treat as stable): https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/
