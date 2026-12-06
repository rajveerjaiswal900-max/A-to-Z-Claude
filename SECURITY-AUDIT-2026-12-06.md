# A-to-Z Claude Security Audit — 2026-12-06

Repository: https://github.com/rajveerjaiswal900-max/A-to-Z-Claude  
Branch reviewed: `main`  
Tracked paths at review time: 8,504  
Status: **Several remediations committed. Audit remains open; this is not a security certification.**

## Executive summary

The review covered repository structure, the Python skill installer, the embedded ECC Node.js package, local HTTP control-plane services, GitHub Actions definitions, dependency metadata, and the Sentinel Paste API fixture.

The following fixes were committed directly to `main`:

1. Project-scope installer now rejects symlinked destination components and paths resolving outside the selected project.
2. Loopback API Origin validation now requires an exact same-origin match, including the port. This closes the localhost cross-port CSRF gap in Control Pane and Plan Canvas.
3. Control Pane JSON request bodies are capped at 64 KiB and oversized bodies receive HTTP 413.
4. Sentinel Paste API fixture fixes stored HTML injection, file path traversal, a committed placeholder admin token, predictable delete tokens, unbounded request bodies, and missing response hardening.
5. Added a root-level GitHub Actions security workflow so scans and tests can run for the outer repository. Commit: `47acfe5`.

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
| `@x402/evm@2.31.0` is in the affected range for GHSA-5cgh-j82v-jvrj | Medium | Open; upstream reports the fix in 2.32.0, but the lockfile has not been regenerated and verified |
| ECC npm dependency tree contains vulnerable packages | Critical / High | Open; audit found 3 critical, 8 high, and 1 moderate advisories across 304 installed packages |
| ECC full validation suite | — | Open; failed on install-manifest validation because numerous manifest entries point to missing paths and the full profile lacks the `education-learning` module |
| Control Pane / Plan Canvas can be explicitly bound to non-loopback interfaces | High if exposed | Open design risk; default is loopback. Do not use a non-loopback bind on an untrusted network without an authenticated access layer |
| Root repository security workflow | Medium | Added on `main` in `47acfe5`; latest run is pending verification |
| GitHub private security-alert settings and branch protection | — | Unknown; the connected integration could not read those settings |

## Dependency audit evidence

The prior audit workflow's dependency job completed these steps successfully:

- `npm ci --ignore-scripts`: completed; 304 packages installed.
- `npm audit signatures`: passed; 304 packages had verified registry signatures and 45 packages had verified attestations.
- `npm audit --audit-level=high`: failed.

The npm audit output reported 12 advisories in total: 3 critical, 8 high, and 1 moderate. The visible affected dependency chains included:

- `cross-spawn`, pulled through `@opencode-ai/sdk` / `@opencode-ai/plugin`; the reported automatic fix required a breaking downgrade of the plugin.
- `glob` and `minimatch`, in the `c8` / `test-exclude` and linting dependency tree; the reported automatic fix required a breaking downgrade of `c8`.
- `ws`, pulled through `viem`.

Do not run `npm audit fix --force` blindly: npm explicitly proposed breaking downgrades. Update compatible direct dependencies or use reviewed overrides, regenerate the lockfile with npm, then rerun tests, signature verification, and the audit. The separate x402 advisory above also needs to be checked against the exact lockfile version before closure.

## Validation evidence

Existing audit run on PR #4:

- Gitleaks full-history scan: **passed**; no findings were reported by that run.
- npm registry signature verification: **passed**.
- Sentinel API regression tests: **passed** on the PR #4 snapshot.
- Dependency audit: **failed** as detailed above.
- Full ECC validation suite: **failed** at install-manifest validation. The log reported many module manifest entries referencing missing paths (including platform directories and skill folders) and reported that the full profile lacks `education-learning`. This is a repository-layout / manifest consistency issue; it has not yet been repaired.
- The audit workflow has now been added to root `.github/workflows/security-audit.yml` on `main`. New run: https://github.com/rajveerjaiswal900-max/A-to-Z-Claude/actions/runs/47620621481

## Operational notes

- The Sentinel API's old `fixture-token` was a committed placeholder, not verified as a production credential. If it was ever reused outside the fixture, rotate it.
- The Python installer copies skill folders and does not execute their scripts. However, AI-agent skill content is still untrusted input: review instructions and scripts before enabling a skill.
- Private Dependabot/secret-scanning/code-scanning alert endpoints and branch-protection settings were not readable through the connected integration. Their status is therefore **unknown**, not clean.
- This review did not manually read every tracked path or execute every language-specific fixture. The skills corpus and all nested projects still need continued targeted review.

## Recommended closure criteria

1. Resolve the npm dependency advisories without unreviewed breaking downgrades; regenerate the lockfile and rerun `npm ci`, `npm audit`, and `npm audit signatures`.
2. Reconcile install manifests with the actual exported directory layout, including the missing `education-learning` module, then rerun the ECC validation suite.
3. Confirm the new root-level security workflow completes successfully on current `main`.
4. Decide whether non-loopback server binding should be disabled or protected by authentication.
5. Re-run Gitleaks against current `main`, then verify GitHub repository security settings and branch protection in the owner UI.
