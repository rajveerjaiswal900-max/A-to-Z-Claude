---
name: ai-media-provenance-workflow
description: Plan, inspect, document, and communicate the provenance of AI-assisted images, video, audio, and other creative assets. Use when a creator, editor, publisher, agency, or brand needs an asset-origin record, Content Credentials/C2PA review, edit-history handoff, or synthetic-media disclosure checklist. Distinguishes cryptographic provenance from factual truth and platform disclosure requirements.
metadata:
  origin: A-to-Z Claude
  created: 2026-12-06
  category: media-provenance
---

# AI Media Provenance Workflow

A practical workflow for documenting how a creative asset was sourced, generated, edited, reviewed, and prepared for publication. It is designed for independent creators, editors, studios, publishers, educators, and marketing teams working with images, video, audio, and mixed-media projects.

This skill produces records, checklists, and review notes. It does not certify that an asset is true, authentic, lawful, unbiased, or safe to publish. It does not replace legal review, platform policy checks, or a qualified rights-holder's permission.

## When to Activate

Use when the user wants to:
- Keep a transparent creation and edit history for an AI-assisted media asset.
- Check whether a file contains Content Credentials or a C2PA manifest.
- Prepare an asset handoff with source, tool, edit, and approval records.
- Review whether a realistic synthetic or materially altered asset needs a platform disclosure.
- Create a repeatable provenance checklist for a content team or campaign.
- Explain what an asset's provenance evidence does and does not establish.

Do not use as the primary workflow for:
- Proving that a depicted event actually happened.
- Identifying a real person in an image or audio clip.
- Determining ownership or copyright status from metadata alone.
- Making a legal determination about consent, publicity rights, licensing, or fair use.
- Removing provenance, disguising synthetic media, or evading platform disclosure rules.

## Inputs and Prerequisites

Record only what is needed:
- Asset filename, media type, version, and a cryptographic hash when a suitable local tool is available.
- Project or campaign identifier that does not expose private client information.
- Source assets and permission references.
- Creation and editing applications, model/provider names, and versions when known.
- Human edit actions and material transformations.
- Contributor roles and approval status.
- Intended publication platforms, audience, and territory.
- Any available Content Credentials/C2PA validation result.
- Disclosure requirements identified from current platform guidance.

Do not request passwords, API keys, private account exports, identity documents, or unnecessary personal data. Do not upload confidential or unreleased media to a third-party validator without authorization. A file hash can help identify a particular file version; it does not prove authorship or ownership.

## Core Concepts and Limits

### Provenance is not the same as truth

Content Credentials/C2PA can carry signed assertions about an asset's source and history. A valid signature and manifest can provide tamper-evident provenance information under the applicable trust model. They do not prove that every statement in the manifest is factually true, that a depicted scene occurred, or that the signer owns all rights.

### Missing credentials are not proof of fakery

Credentials may be absent because a tool did not create them, an export path did not preserve them, a platform stripped metadata, or the asset predates adoption. Do not label an asset fake solely because no manifest is present.

### Validation is contextual

A validator may report manifest integrity, signature status, certificate trust, ingredient relationships, and assertions. Explain exactly what was checked. A cryptographically valid signature is not a blanket endorsement of the content or signer.

### Platform disclosure is separate

C2PA provenance and a platform's synthetic-media disclosure control serve different purposes. A creator may need to disclose realistic synthetic or materially altered content even when no Content Credentials are present. Conversely, a credential does not automatically satisfy every platform, advertising, or legal disclosure requirement.

## Workflow

### 1. Establish the Asset Record

Create one record per final deliverable and preserve the original source files separately.

| Field | Record |
|---|---|
| Asset ID | Non-sensitive project identifier |
| Filename / version | Exact filename and version |
| Media type | Image, video, audio, document, or composite |
| Created / exported | Date and timezone, if known |
| Source assets | File references and permission status |
| Creator / editor roles | Roles, not unnecessary personal details |
| AI tools used | Provider, product, model/version, if known |
| Human edits | Material changes and editor role |
| Review status | Draft, rights review, disclosure review, approved |
| Intended channels | Named platforms and formats |
| Evidence location | Approved storage location for logs and validation output |

Use "unknown" or "not recorded" when evidence is missing. Never infer a model, creator, date, or source from visual style.

### 2. Build the Creation and Edit Timeline

Record the workflow in chronological order:

| Step | Input | Tool / person | Action | Output | Evidence |
|---|---|---|---|---|---|
| 1 | Licensed source image | Editor | Crop and color correction | Working image | Edit log |
| 2 | Prompt and reference image | Named AI service | Generate background | Generated layer | Prompt record, if safe to retain |
| 3 | Working image + layer | Editor | Composite and retouch | Final draft | Project file/version |
| 4 | Final draft | Reviewer | Rights, factual, and disclosure review | Approved export | Approval record |

Record material transformations, not every trivial interface action. Keep prompts only when they are authorized, useful, and free of personal or confidential information. Redact private data before storing prompt logs.

### 3. Inspect Content Credentials / C2PA

If a trusted, approved validator or authoring application is available:

1. Work on a copy of the asset; preserve the received original.
2. Record the validator name, version, date, and whether validation was local or remote.
3. Check whether a manifest is present.
4. Record the reported signature and manifest-integrity result exactly.
5. Review signer identity and certificate-chain status as reported; do not equate a displayed name with verified real-world identity.
6. Review assertions, ingredients, actions, and timestamps for context.
7. Check whether the manifest describes the asset version being reviewed.
8. Record warnings, unsupported features, missing ingredients, or validation failures.
9. Save the report with the asset version and hash, if available.

If no validator is available, say "not checked" rather than claiming that the asset passed. Do not install a new utility or send files to an external service without the user's explicit authorization and a privacy review.

### 4. Interpret the Result Carefully

Use cautious language:

| Result | Safe interpretation |
|---|---|
| Valid manifest and trusted signer chain | The validator reports that the signed provenance data passes the checks it performed; assess the assertions and trust context separately. |
| Valid signature, signer not trusted | The signature may be intact, but the trust relationship was not established by that validator. |
| Manifest present with validation errors | Provenance evidence exists, but one or more checks failed; investigate before relying on it. |
| No manifest found | No C2PA manifest was detected in the checked file; this does not establish that the asset is fake or unedited. |
| Validator unavailable / unsupported file | No conclusion can be drawn from this check. |
| Conflicting edit log and manifest | Preserve both records, flag the discrepancy, and request clarification from the responsible contributor. |

Never claim "C2PA certified", "real", "unaltered", or "copyright-cleared" unless the exact applicable program or evidence supports that wording.

### 5. Review Rights, Consent, and Sensitive Depictions

Before publication, confirm:
- Permission or licence for source photos, footage, audio, fonts, logos, and stock assets.
- Permission for commercial use and the intended distribution channels.
- Consent for recognizable private individuals and any required releases.
- No fabricated endorsement, testimonial, quotation, or apparent statement by a real person.
- No misleading depiction of a real event, emergency, public figure, or sensitive situation.
- No confidential, identifying, or unnecessary personal information in prompts, metadata, or embedded project files.
- The asset does not imply a real person approved, created, or participated in content without evidence.

Escalate uncertain rights, consent, and high-impact claims to the responsible rights-holder or qualified reviewer. Do not treat a provenance manifest as a substitute for permission.

### 6. Determine Platform Disclosure Requirements

Check the current official rules for every destination immediately before publication. Record the policy URL, date checked, content type, and decision.

For YouTube, its current guidance requires disclosure for realistic altered or synthetic content in specified cases, including making a real person appear to say or do something they did not, altering footage of a real event or place, or generating a realistic scene that did not occur. Use the current YouTube Studio AI/altered-content setting when the policy applies.

For other platforms, do not assume that YouTube's rules or labels apply. Check the relevant platform's own current policy and any applicable local advertising or consumer-protection rules.

Prepare a disclosure note in plain language, for example:
- "This scene was generated with AI and is not real footage."
- "AI was used to create or materially alter parts of this image."

Adapt the wording to the actual asset and platform requirements. Do not use a disclosure that understates the extent of synthetic alteration.

### 7. Prepare the Handoff Package

Deliver:
- Final asset filename and version.
- Asset hash, if generated with an approved local utility.
- Source and permission register.
- Creation/edit timeline.
- C2PA validation result or explicit "not checked" status.
- Rights and consent review status.
- Platform disclosure decision and policy links.
- Named approval role and timestamp.
- Known limitations and unresolved questions.

Keep original files and validation evidence in an access-controlled location. Do not put private contracts, personal data, secret prompts, or unreleased campaign files into a public repository.

### 8. Publication Gate

Use this checklist before scheduling or releasing an asset:

- [ ] Correct final file and version identified.
- [ ] Source materials and licences recorded.
- [ ] Required consent and approvals confirmed.
- [ ] No unsupported factual claims or fabricated endorsements.
- [ ] Provenance check accurately described; no unsupported authenticity claim.
- [ ] Platform-specific AI/synthetic disclosure requirement checked.
- [ ] Disclosure added where required.
- [ ] Metadata and embedded project files checked for private information.
- [ ] Asset owner approved the intended channels and usage period.
- [ ] Evidence and handoff record stored securely.

If a required rights, consent, or disclosure decision is unresolved, mark the asset "HOLD — REVIEW REQUIRED". Do not publish on the assumption that approval will arrive later.

## Example Request

"Prepare a provenance and disclosure handoff for this AI-assisted product video. Record the source clips, generated background, editing steps, C2PA validation status, usage permissions, and the platform disclosure decision. Do not publish it."

Expected output: an asset record, chronological edit log, validation summary with limitations, rights checklist, platform-specific disclosure plan, and a clear approval/hold status.

## Tool and Platform Compatibility

This is primarily a documentation and review workflow. It can be used with any AI assistant that can read the provided files and produce structured reports.

C2PA authoring and validation depend on the chosen media application, validator, file format, and version. Not every image/video editor or social platform preserves Content Credentials. Do not claim that a model or assistant can create, read, or validate manifests unless that capability is documented and available in the current environment.

Platform disclosure controls differ and can change. Re-check the destination platform's official policy on the publication date.

## Research References

Checked 2026-12-06:

- C2PA Technical Specification 2.5: https://spec.c2pa.org/specifications/specifications/2.5/specs/C2PA_Specification.html
- C2PA specifications and guidance index: https://spec.c2pa.org/
- C2PA Content Credentials explainer (September 2025): https://c2pa.org/wp-content/uploads/sites/33/2025/10/content_credentials_wp_0925.pdf
- YouTube Help — Disclosing use of GenAI content: https://support.google.com/youtube/answer/14328491?hl=en
- Cloudinary — Content provenance and authenticity (implementation notes; last updated 2026-11-11): https://cloudinary.com/documentation/content_provenance_and_authenticity

## Quality Checklist for This Skill

Before delivering a provenance report:
- Separate source facts, validator output, and human interpretation.
- Preserve the original asset and identify the exact reviewed version.
- Never infer missing provenance or permissions.
- Explain signature and trust limitations in plain language.
- Check the current policy for each publication destination.
- Protect prompts, personal data, unreleased media, and private approvals.
- Mark unresolved rights or disclosure questions as HOLD.
