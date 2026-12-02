---
name: ai-video-storyboard
description: Plan multi-shot AI-generated videos before production. Creates a creative brief, beat sheet, visual-continuity bible, shot list, provider-capability matrix, per-shot prompt pack, generation log, and editor handoff. Use when the user wants to storyboard or plan a consistent AI-generated video, product spot, short film, explainer, or animation. Not for editing existing footage or publishing finished videos.
metadata:
  origin: A-to-Z Claude
  created: 2026-12-02
  category: creative-production
---

# AI Video Storyboard

Turn a video idea into a production-ready, model-aware plan before spending generation credits. This skill handles **pre-production and shot planning**; it does not claim to generate, edit, render, or publish a video unless a separate authorized tool or workflow actually performs that work.

## When to Activate

Use this skill when the user wants to:

- Turn an idea, product brief, script, or campaign concept into scenes and shots.
- Plan a multi-shot AI-generated video with consistent characters, products, locations, props, or visual style.
- Create shot-by-shot prompts for one or more video-generation tools.
- Build a storyboard, beat sheet, reference-image plan, or continuity guide.
- Prepare a video-generation handoff for an editor, animator, or production team.

Do not use it as the primary workflow for:

- Editing or cutting existing footage: use **video-editing**.
- Creating code-driven motion graphics or React compositions: use **remotion-video-creation**.
- Creating mathematical or programmatic animations: use **manim-video**.
- Writing a broad social-content calendar or platform-native posts: use **content-engine**.
- Publishing a finished Short, Reel, or TikTok: use **short-video-distribution**.
- Applying a measured visual style pack to existing footage: use **tasteforge-video**.

## Operating Principles

1. **Plan before generating.** Lock the story, visual rules, and shot sequence before making expensive clips.
2. **One primary action per shot.** Keep the subject, action, and camera instruction clear.
3. **Continuity is explicit.** Repeat the canonical details that must remain stable; do not assume a model remembers another generation.
4. **Use evidence, not assumed features.** Check the selected provider's current documentation before using reference frames, character IDs, seeds, multi-shot modes, audio generation, or API parameters.
5. **Separate creative intent from provider syntax.** Keep a portable master brief, then adapt it to the selected tool.
6. **Review every generated take.** A successful generation response does not prove that the shot is usable or consistent.
7. **Keep human approval in the loop.** Do not spend credits, submit assets, or publish content without the user's authorization.

## Tools and Prerequisites

Required:

- A text-capable AI assistant.
- The user's brief or permission to make clearly labelled assumptions.

Optional:

- An image generator for reference frames or mood-board images.
- A video-generation tool that supports text-to-video, image-to-video, or multi-shot generation.
- An editor or timeline tool for the final assembly.
- A spreadsheet or project board for tracking shots and asset versions.

No specific provider, API, command-line utility, or external account is required to create the planning package. If the user asks for generation or API execution, verify that the selected tool is available and that the user has authorized the action. Never request secrets in chat or place credentials in prompts, logs, or repository files.

## Workflow

### 1. Capture the Brief

Extract the following fields. If a field is missing, make a conservative assumption and label it rather than inventing facts.

| Field | What to establish |
|---|---|
| Goal | Explain, entertain, demonstrate, announce, or promote |
| Audience | Intended viewers and their level of familiarity |
| Core message | One sentence the viewer should remember |
| Format | Short, long-form, ad, explainer, trailer, animation, or other |
| Duration | Target runtime and any hard platform limit |
| Aspect ratio | 16:9, 9:16, 1:1, or a verified platform-specific format |
| Style | Genre, visual references, palette, lighting, pacing, and tone |
| Assets | Approved logos, product images, footage, characters, locations, and audio |
| Constraints | Budget, generation credits, deadline, brand rules, accessibility, and rights |
| Destination | Intended platform or delivery format; do not assume the user wants publishing |

Confirm the story's promise and the required call to action, if any. Do not add unsupported product claims, testimonials, statistics, or endorsements.

### 2. Define the Story

Produce:

- A one-line logline.
- The viewer's starting question or problem.
- The central change, reveal, or demonstration.
- The ending or payoff.
- A short beat sheet with approximate timestamps.

Choose a structure that fits the brief. For a short product spot, a useful starting pattern is hook → context → demonstration → payoff. For a narrative piece, use the actual dramatic progression rather than forcing an advertising structure.

Every scene must advance the story. Remove shots that repeat information without adding evidence, emotion, or pacing value.

### 3. Build the Visual-Continuity Bible

Create a canonical reference sheet before writing individual generation prompts.

Include only details relevant to the project:

- **Characters:** original or authorized identity, approximate age range where relevant, silhouette, clothing, hair, accessories, posture, and permitted voice description.
- **Products and props:** shape, materials, colour, labels, orientation, condition, and which hand or surface holds them.
- **Locations:** layout, background landmarks, furniture, weather, time of day, and spatial relationships.
- **Look:** palette, contrast, lighting direction, lens language, depth of field, texture, and animation style.
- **Motion language:** camera movement, subject movement, screen direction, speed, and whether the camera is locked or moving.
- **Audio:** dialogue intent, ambience, sound effects, music mood, and any licensed or original source requirement.
- **Invariants:** details that must not change between shots.
- **Allowed variations:** details that may change deliberately.

Choose a small set of canonical reference assets. Reuse those same approved references across shots when the provider supports them. Do not let a chain of generated outputs become the only source of truth: visual drift can compound. Record the original reference asset and the approved take separately.

### 4. Create the Shot List

Give every shot a stable ID, such as S01, S02, and S03. Use a table with these fields:

| Field | Required content |
|---|---|
| Shot ID | Stable identifier |
| Scene / beat | Where the shot belongs in the story |
| Duration | Planned seconds; verify provider limits later |
| Purpose | What this shot contributes |
| Subject and action | One main subject and one clear action |
| Framing | Wide, medium, close-up, macro, or a specific composition |
| Camera | Angle, lens impression, movement, and screen direction |
| Environment | Location, background, time, weather, and props |
| Lighting / style | Direction, softness, palette, and texture |
| Continuity links | Required character, product, location, or prop references |
| Audio | Dialogue, ambience, music, or sound effects |
| Transition | Cut, match cut, dissolve, or editor decision |
| Generation notes | Reference input, model capability, and known limitations |

Check that the shot durations add up to the target runtime. Leave deliberate time for titles, captions, transitions, and end cards if those are part of the final edit.

### 5. Build the Provider-Capability Matrix

Before adapting prompts, inspect the official documentation for the selected provider and record:

| Capability | Record |
|---|---|
| Provider and model | Exact current name and version |
| Documentation | Official URL and date checked |
| Input modes | Text, image, video, keyframe, or character reference |
| Multi-shot support | Native sequence support, shot count, and constraints |
| Continuity controls | Reference images, reusable character assets, seeds, or other controls |
| Output | Supported duration, resolution, aspect ratio, frame rate, and audio |
| Restrictions | Content rules, file-size limits, unavailable combinations, and regional/account limits |
| Cost | Current credit or pricing basis, if the user asks and official information is available |

Use **not verified** when a capability cannot be confirmed. Do not copy parameter names or limits from another model. Treat examples in this skill as workflow guidance, not a promise that a provider currently supports them.

Provider-specific observations checked on 2026-12-02:

- Adobe Firefly's **Build a visual story** documentation describes a beta workflow that develops an idea into scenes and shots, stores characters, locations, and objects as reusable elements, generates shot frames, and then generates clips. The same documentation lists desktop/browser and asset-import limitations; check the current page before relying on this feature.
- Runway's **Multi-Shot Video** recipe documents an automatic mode that decomposes a story prompt and a custom mode with an ordered 3–5-shot list. Its documented custom-shot durations must sum to the requested total duration. Confirm the current recipe version and limits before using it.
- Adobe Firefly's composition-reference workflow documents video references for composition guidance. Its accepted reference duration and file-size limits are provider-specific and must not be generalized to other tools.

### 6. Write the Prompt Pack

Create one prompt per shot. Keep the creative master prompt separate from provider-specific request fields.

~~~text
SHOT ID / TARGET DURATION / TARGET ASPECT RATIO

Story purpose:
Subject:
Action:
Location and environment:
Composition and framing:
Camera angle and movement:
Lighting and visual style:
Continuity anchors:
Audio intent:
Hard constraints:
Optional avoid-list (only if the provider supports it):
~~~

Prompt-writing rules:

- Describe what should visibly happen, not only the mood.
- Give one main action and one main camera instruction per shot.
- Keep the character, product, wardrobe, prop, and location descriptors consistent with the continuity bible.
- Specify the opening state and intended end state when the action needs a clear progression.
- Use concrete framing and movement language.
- Keep exact titles, logos, product labels, and legal copy for the editor to add as graphic layers when generated typography cannot be trusted.
- Avoid contradictory instructions such as simultaneous locked-camera and moving-camera requirements.
- If a provider has a separate field for duration, aspect ratio, seed, references, or audio, set it in that field instead of assuming prose can override the API parameter.

### 7. Plan Generation and Review

Generate a low-cost proof shot first when practical. Use it to test the visual bible, prompt style, reference handling, and motion expectations before generating the full sequence.

For each shot:

1. Submit only after the user authorizes generation.
2. Record the provider, model/version, prompt revision, reference asset IDs, seed if supported, date, and returned output identifier.
3. Inspect the actual clip; do not infer quality from the job status.
4. Compare it with the continuity bible and adjacent shots.
5. Mark it **approved**, **revise**, or **rejected**, with a short reason.
6. Change one major variable per revision when diagnosing a failure.
7. Regenerate only the shots that need it; preserve approved takes.

Use a simple review score from 1 to 5 for story clarity, identity/prop continuity, action readability, composition, motion quality, visual artifacts, audio, and format suitability. Any critical continuity, rights, safety, or factual failure is a rejection regardless of the average score.

### 8. Prepare the Editor Handoff

Deliver an ordered edit plan containing:

- Shot IDs and approved source filenames or output IDs.
- Intended in/out durations and sequence order.
- Transitions and match-cut notes.
- Narration, dialogue, captions, music, and sound-effect cues.
- Titles, logos, product labels, and end-card text to add in the editor.
- Target frame rate, aspect ratio, resolution, and export settings, verified for the destination.
- Missing assets, unresolved approvals, and known generation defects.

Use **video-editing** for editing existing/generated clips and **remotion-video-creation** when a code-based, reusable composition is appropriate. A storyboard is not an edited timeline and must not be described as a rendered video.

### 9. Rights, Safety, and Disclosure Review

Before generation and delivery:

- Use only assets the user owns, has permission to use, or is otherwise authorized to use.
- Do not create deceptive depictions of real people saying or doing things they did not say or do.
- Do not imitate a real person's voice or likeness without appropriate permission.
- Avoid unlicensed music, protected characters, unapproved logos, and misleading endorsements.
- Do not invent product performance claims, testimonials, or real-world events.
- Keep source and license notes for reference images, footage, music, voices, and generated assets.
- Check the destination platform's current synthetic-media disclosure rules before upload.

YouTube's current help documentation requires disclosure for realistic AI-generated or meaningfully altered content in specified circumstances, including realistic depictions of people, places, or events that did not happen. Its examples distinguish production assistance such as outlining or scripting from realistic synthetic content. Re-check the current policy and use the platform's own upload controls; do not assume one platform's rule applies everywhere.

## Deliverables

Return a compact production package:

1. Creative brief and clearly labelled assumptions.
2. Logline and beat sheet.
3. Visual-continuity bible.
4. Ordered shot list with total runtime checked.
5. Provider-capability matrix with official documentation links.
6. Per-shot prompt pack.
7. Generation and asset-provenance log template.
8. Editor handoff and destination-specific review checklist.
9. Rights, safety, and disclosure notes.
10. Open questions or decisions that genuinely require the user's approval.

## Example: 30-Second Reusable-Bottle Product Spot

**Concept:** Show a reusable bottle moving from a desk to an outdoor walk, then finish on a clean product hero frame. This is a fictional planning example, not a claim about a real product.

| Shot | Duration | Story beat | Visual |
|---|---:|---|---|
| S01 | 4s | Hook | Wide desk scene; morning light reveals the bottle as the focal object. |
| S02 | 7s | Detail | Close-up of a hand picking up the same bottle; preserve its cap, colour, and label placement. |
| S03 | 9s | Use context | Medium tracking shot of the bottle carried on a walk; keep the same product design and wardrobe. |
| S04 | 10s | Payoff | Stable product hero shot with clear negative space; add the exact brand name and CTA in the editor. |
| **Total** | **30s** |  |  |

Before generation, create one canonical product reference, confirm the intended aspect ratio, verify each provider's clip-duration rules, and decide whether the final text will be added in post.

## Quality Checklist

- [ ] The brief, audience, core message, and destination are clear.
- [ ] The beat sheet has a beginning, progression, and payoff.
- [ ] Shot durations add up to the target runtime.
- [ ] Each shot has one clear purpose and primary action.
- [ ] Character, product, prop, location, and style invariants are documented.
- [ ] Canonical references are identified and reused where supported.
- [ ] Provider capabilities and limits are linked to current official documentation.
- [ ] Provider-specific parameters are separated from portable prompt text.
- [ ] Every generated take is inspected and approved individually.
- [ ] Generation metadata and asset provenance are recorded.
- [ ] Rights, consent, factual claims, and disclosure requirements are reviewed.
- [ ] The editor handoff identifies unresolved work and does not claim that a render exists when it does not.

## Platform Compatibility

The planning method and Markdown deliverables are model-agnostic. The skill can be adapted to any assistant or agent harness that can read structured skill instructions, but automatic activation, file access, reference uploads, provider APIs, and generation controls are platform-specific. Do not claim that every model or installer supports every feature. Use the repository's installer and the target agent's current documentation to verify compatibility.

## Research References

Checked 2026-12-02:

- Adobe Firefly, [Build a visual story](https://helpx.adobe.com/firefly/web/work-with-audio-and-video/work-with-video/build-a-story.html) — beta story-to-scenes/shots workflow and documented limitations.
- Runway Developer Docs, [Multi-Shot Video](https://docs.dev.runwayml.com/recipes/multi-shot-video/) — automatic and custom multi-shot workflow, ordered shots, and duration constraints.
- Adobe Firefly, [Use video as composition reference](https://helpx.adobe.com/firefly/web/work-with-audio-and-video/work-with-video/use-video-as-composition-reference.html) — provider-specific composition-reference workflow.
- YouTube Help, [Disclosing the use of GenAI content](https://support.google.com/youtube/answer/14328491) — current platform disclosure examples and upload controls.
