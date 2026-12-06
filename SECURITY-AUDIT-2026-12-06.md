# A-to-Z Claude Security Audit — 2026-12-06

Repository: https://github.com/rajveerjaiswal900-max/A-to-Z-Claude  
Branch reviewed: `main`  
Tracked paths at review time: 8,504  
Status: **Remediations committed; audit still has open items. This is not a security certification.**

## Executive summary

The review covered repository structure, the Python skill installer, the embedded ECC Node.js package, local HTTP control-plane services, GitHub Actions definitions, dependency metadata, and the Sentinel Paste API fixture.

The following fixes were committed directly to `main`:

1. Project-scope installer now rejects symlinked destination components and paths resolving outside the selected project.
2. Loopback API Origin validation now requires an exact same-origin match, including the port. This closes the localhost cross-port CSRF gap in Control Pane and Plan Canvas.
3. Control Pane JSON request bodies are capped at 64 KiB and oversized bodies receive HTTP 413.
4. Sentinel Paste API fixture fixes stored HTML injection, file path traversal, a committed placeholder admin token, predictable delete tokens, unbounded request bodies, and missing response hardening.

## Findings and status

| Finding | Severity | Status |
|---|---:|---|
| Project installer could follow a symlink out of the selected project | High | Fixed in `620fe95` |
| Loopback Origin check trusted any localhost port | High | Fixed in `303e188`, `b78b448`, `1fe430e`; regression tests added |
| Control Pane buffered unlimited JSON request bodies | Medium | Fixed in `14d9432` and hardened in `70309ee` |
| Sentinel Paste API stored XSS in HTML view | High | Fixed in `8ef3c17` |
| Sentinel Paste API file path traversal / symlink escape | High | Fixed in `8ef3c17` |
| Sentinel Paste API committed admin placeholder and predictable delete tokens | High | Fixed in `fd7a439`, `9383525` |
| Sentinel Paste API request-body exhaustion and missing HTTP hardening | Medium | Fixed in `8ef3c17` |
| `@x402/evm@2.31.0` is in the affected range for GHSA-5cgh-j82v-jvrj | Medium | Open; patched upstream version is 2.32.0, but lockfile has not yet been safely regenerated |
| Control Pane / Plan Canvas can be explicitly bound to non-loopback interfaces | High if exposed | Open design risk; default is loopback. Do not use a non-loopback bind on an untrusted network without an authenticated access layer |
| Root repository has no active `.github/workflows/` directory | Medium | Open; existing audit workflow is on an unmerged PR and its latest run failed |
| Full dependency audit and ECC test suite | — | Incomplete; see validation below |

## Validation evidence

An existing root-level audit workflow was run on PR #4:

- Gitleaks full-history scan: **passed**; no findings were reported by that run.
- npm registry signature verification: **passed**.
- Sentinel API regression tests: **passed** on the PR #4 snapshot (before the latest direct-to-main port).
- `npm audit --audit-level=high`: **failed**. The run summary did not expose the exact advisory list through the available integration, so the dependency findings still need a fresh local/CI report.
- Full ECC `npm test`: **failed**. The exact failing test output was not available through the connected GitHub integration.
- The audit workflow itself exists only in the unmerged PR branch; workflows stored under `skills_export/ECC/.github/workflows/` are nested and are not automatically discovered as workflows by the outer repository.

Run: https://github.com/rajveerjaiswal900-max/A-to-Z-Claude/actions/runs/47540189121  
PR #4: https://github.com/rajveerjaiswal900-max/A-to-Z-Claude/pull/4  
PR #3 (Sentinel API security work, now ported to main): https://github.com/rajveerjaiswal900-max/A-to-Z-Claude/pull/3

## Dependency advisory

The lockfile pins `@x402/evm@2.31.0`. GHSA-5cgh-j82v-jvrj affects `@x402/evm` versions 2.12.0 through 2.31.0; the upstream 2.32.0 release is reported as the fix. The package is a development dependency in this repository, so runtime exposure depends on whether the payment SDK is used in a shipped/runtime path. Do not treat this as fixed until the package manifest and lockfile are regenerated together and `npm ci`, `npm audit`, and signature verification pass.

Advisory: https://github.com/x402-foundation/x402/security/advisories/GHSA-5cgh-j82v-jvrj  
Package versions: https://www.npmjs.com/package/@x402/evm?activeTab=versions

## Operational notes

- The Sentinel API's old `fixture-token` was a committed placeholder, not verified as a production credential. If it was ever reused outside the fixture, rotate it.
- The Python installer copies skill folders and does not execute their scripts. However, AI-agent skill content is still untrusted input: review instructions and scripts before enabling a skill.
- GitHub private Dependabot/secret-scanning/code-scanning alert endpoints and branch-protection settings were not readable through the connected integration. Their status is therefore **unknown**, not clean.
- This review did not manually read every one of the 8,504 tracked paths or execute every language-specific fixture. The skills corpus and all nested third-party projects need continued targeted review.

## Recommended closure criteria

1. Regenerate the npm lockfile with patched x402 versions and rerun `npm ci`, `npm audit`, and `npm audit signatures`.
2. Diagnose and fix the full ECC test-suite failure.
3. Add a root-level security workflow so scans actually run for this repository.
4. Decide whether non-loopback server binding should be disabled or protected by authentication.
5. Re-run Gitleaks against current `main`, then verify GitHub repository security settings and branch protection in the owner UI.
