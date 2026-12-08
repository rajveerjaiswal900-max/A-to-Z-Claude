# A-to-Z Claude — Skills Collection

The A-to-Z Claude catalogue indexes **565 skills** plus agents, commands, rules, hooks, and configuration files. **Created and maintained by Rajveer Jaiswal** (@rajveerjaiswal900-max), who is responsible for the project's identity, design, catalogue, packaging, installer, and documentation. Any third-party materials included retain applicable original notices and license terms. Every skill is a folder with a `SKILL.md` file (name + description + instructions) and optional `scripts/`, `references/` and `assets/` next to it.

## What is inside

> **A-to-Z Claude distribution:** This index is maintained as part of the official A-to-Z Claude bundle. The A-to-Z Toolkit directory name and upstream identifiers remain in place for path compatibility and source attribution. The display name used in A-to-Z Claude guides is **Engineering Toolkit**. See [the collection overview](ECC/A-TO-Z-CLAUDE-OVERVIEW.md) and [distribution notice](../A-TO-Z-CLAUDE-DISTRIBUTION.md).

| Folder | What it is | Skills |
|---|---|---|
| `public/` | Built-in skills (public/) | 9 |
| `examples/` | Example skills (examples/) | 35 |
| `plugins/` | Plugin skills (plugins/) | 210 |
| `uploaded/` | Uploaded skill (uploaded/) | 1 |
| `ECC/skills/` | Engineering Toolkit skills (upstream A-to-Z Toolkit folder) | 310 |
| `ECC/agents/` | Engineering Toolkit specialist agents | 77 files |
| `ECC/commands/` | Engineering Toolkit slash-command prompts | 99 files |
| `ECC/rules/` | Engineering Toolkit coding standards | 121 files |
| `ECC/hooks/`, `ECC/config/`, `ECC/manifests/`, `ECC/schemas/`, `ECC/mcp-configs/`, `ECC/contexts/`, `ECC/workflows/` | Hooks, JSON/YAML config, MCP configs, schemas | - |
| `ECC/docs/` | Translated docs (ja-JP, zh-CN, tr, es, ko-KR, zh-TW); contains 518 translated `SKILL.md` copies that are not listed below | - |
| `DUPLICATES_REMOVED.tsv` | Files removed because they were byte-identical to another file, with the path of the copy that was kept | - |
| `IMAGES_REMOVED.txt` | Raster images (png/jpg/gif/webp/ico) that were removed to save space | - |

## How to use a skill

A skill is just a folder. Claude reads the `description` in `SKILL.md` to decide when the skill applies, then loads the rest of the folder when needed.

### Claude Code
```bash
# personal (all projects)
cp -r public/pdf ~/.claude/skills/pdf

# or per project
mkdir -p .claude/skills && cp -r ECC/skills/coding-standards .claude/skills/
```
The folder must be `~/.claude/skills/<skill-name>/SKILL.md`. Restart Claude Code, then either ask for the task in plain words (Claude picks the skill from its description) or mention the skill by name.

### Claude.ai / Claude app
Zip one skill folder so that `SKILL.md` is inside the folder, then upload it in **Settings → Capabilities → Skills**. Turn the skill on, then ask for the task normally.

### Claude API / Agent SDK
Upload or reference the skill folder through the Skills feature in the API docs (https://docs.claude.com).

### Agents, commands and rules (Engineering Toolkit / A-to-Z Toolkit source)
```bash
cp ECC/agents/*.md   ~/.claude/agents/      # sub-agents, call by name or let Claude delegate
cp ECC/commands/*.md ~/.claude/commands/    # use as /command-name
cp -r ECC/rules      ~/.claude/rules         # always-on coding rules
```
Hooks and MCP settings live in `ECC/hooks/` and `ECC/mcp-configs/`; read the file you want first and merge it into your own `settings.json` / `.mcp.json` instead of overwriting.

### Tips
- Do not install all skills at once. Each skill's description is read on every request, so copy only the ones you need.
- Several skills depend on connectors (Gmail, Drive, HubSpot, QuickBooks…) or command-line tools. If a skill needs something you do not have, it will say so.
- Folder names under `plugins/` contain a colon (`:`). Windows cannot create such folders, so rename them (for example replace `:` with `-`) before extracting or copying on Windows.
- Some skills lost their images (see `IMAGES_REMOVED.txt`); their text and scripts are intact.

## Agents (ECC/agents)
`a11y-architect.md`, `agent-evaluator.md`, `architect.md`, `bengali-reviewer.md`, `build-error-resolver.md`, `chief-of-staff.md`, `code-architect.md`, `code-explorer.md`, `code-reviewer.md`, `code-simplifier.md`, `comment-analyzer.md`, `commit-reviewer.md`, `conversation-analyzer.md`, `cpp-build-resolver.md`, `cpp-reviewer.md`, `csharp-reviewer.md`, `dart-build-resolver.md`, `database-reviewer.md`, `django-build-resolver.md`, `django-reviewer.md`, `doc-updater.md`, `docs-lookup.md`, `e2e-runner.md`, `fastapi-reviewer.md`, `flutter-reviewer.md`, `fsharp-reviewer.md`, `gan-evaluator.md`, `gan-generator.md`, `gan-planner.md`, `gdscript-reviewer.md`, `go-build-resolver.md`, `go-reviewer.md`, `harmonyos-app-resolver.md`, `harness-optimizer.md`, `healthcare-reviewer.md`, `homelab-architect.md`, `java-build-resolver.md`, `java-reviewer.md`, `kotlin-build-resolver.md`, `kotlin-reviewer.md`, `loop-operator.md`, `marketing-agent.md`, `mle-reviewer.md`, `network-architect.md`, `network-config-reviewer.md`, `network-troubleshooter.md`, `opensource-forker.md`, `opensource-packager.md`, `opensource-sanitizer.md`, `performance-optimizer.md`, `php-reviewer.md`, `planner.md`, `pr-test-analyzer.md`, `python-reviewer.md`, `pytorch-build-resolver.md`, `rag-pipeline-reviewer.md`, `react-build-resolver.md`, `react-reviewer.md`, `refactor-cleaner.md`, `ruby-reviewer.md`, `rust-build-resolver.md`, `rust-reviewer.md`, `security-reviewer.md`, `seo-specialist.md`, `silent-failure-hunter.md`, `spec-miner.md`, `swift-build-resolver.md`, `swift-reviewer.md`, `tdd-guide.md`, `type-design-analyzer.md`, `typescript-reviewer.md`, `vue-reviewer.md, `advertising-strategist.md`, `ai-business-builder.md`, `animation-director.md`, `app-product-builder.md`, `creator-economy-strategist.md`

## Commands (ECC/commands)
`/aside`, `/astra-review`, `/auto-update`, `/build-fix`, `/checkpoint`, `/code-review`, `/cost-report`, `/cpp-build`, `/cpp-review`, `/cpp-test`, `/ecc-guide`, `/epic-claim`, `/epic-decompose`, `/epic-publish`, `/epic-review`, `/epic-sync`, `/epic-unblock`, `/epic-validate`, `/evolve`, `/fastapi-review`, `/feature-dev`, `/flutter-build`, `/flutter-review`, `/flutter-test`, `/gan-build`, `/gan-design`, `/go-build`, `/go-review`, `/go-test`, `/gradle-build`, `/harness-audit`, `/hookify-configure`, `/hookify-help`, `/hookify-list`, `/hookify`, `/instinct-export`, `/instinct-import`, `/instinct-status`, `/issue-review`, `/jira`, `/kotlin-build`, `/kotlin-review`, `/kotlin-test`, `/learn-eval`, `/learn`, `/loop-start`, `/loop-status`, `/marketing-campaign`, `/model-route`, `/multi-backend`, `/multi-execute`, `/multi-frontend`, `/multi-plan`, `/multi-workflow`, `/orch-add-feature`, `/orch-build-mvp`, `/orch-change-feature`, `/orch-fix-defect`, `/orch-refine-code`, `/orch-review`, `/plan-canvas`, `/plan-prd`, `/plan`, `/pm2`, `/pr`, `/project-init`, `/projects`, `/promote`, `/prp-commit`, `/prp-implement`, `/prp-plan`, `/prp-pr`, `/prp-prd`, `/prune`, `/python-review`, `/quality-gate`, `/react-build`, `/react-review`, `/react-test`, `/refactor-clean`, `/resume-session`, `/review-pr`, `/rust-build`, `/rust-review`, `/rust-test`, `/santa-loop`, `/save-session`, `/security-scan`, `/sessions`, `/setup-pm`, `/skill-create`, `/skill-health`, `/skill-host-compat`, `/test-coverage`, `/token-card`, `/ui-canvas`, `/update-codemaps`, `/update-docs`, `/vue-review`

## Skill catalog

### Built-in skills (public/) - 9

| Skill | Folder | What it does |
|---|---|---|
| `docx` | `public/docx` | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx) or Word templates (.dotx). |
| `file-reading` | `public/file-reading` | Use this skill when a file has been uploaded but its content is NOT in your context — only its path at /mnt/user-data/uploads/ is listed in an uploaded_files block. |
| `ai-trend-opportunity-scout` | `public/ai-trend-opportunity-scout` | Research current AI developments and turn verified signals into practical project opportunities across creative, business, and technical domains. |
| `frontend-design` | `public/frontend-design` | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. |
| `pdf` | `public/pdf` | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining or merging multiple PDFs into… |
| `pdf-reading` | `public/pdf-reading` | Use this skill when you need to read, inspect, or extract content from PDF files — especially when file content is NOT in your context and you need to read it from disk. |
| `pptx` | `public/pptx` | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. |
| `product-self-knowledge` | `public/product-self-knowledge` | Stop and consult this skill whenever your response would include specific facts about Anthropic's products. |
| `xlsx` | `public/xlsx` | Use this skill any time a spreadsheet file is the primary input or output. |

### Example skills (examples/) - 35

| Skill | Folder | What it does |
|---|---|---|
| `algorithmic-art` | `examples/algorithmic-art` | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. |
| `artifact-emulator` | `examples/artifact-emulator` | See a page, slide deck or design canvas artifact you made, close to how a person will see it: open its files in the real artifact viewer inside this cloud session, then… |
| `benepass-reimbursement` | `examples/benepass-reimbursement` | Submit expense reimbursements through Benepass (app.getbenepass.com). For users whose employer uses Benepass as their benefits platform. |
| `brand-guidelines` | `examples/brand-guidelines` | Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit from having Anthropic's look-and-feel. |
| `built-in-browser` | `examples/built-in-browser` | Read this skill before the first step that uses the built-in browser, the browser pane inside the Claude desktop app (also called the in-app browser, the browser pane,… |
| `call-to-book` | `examples/call-to-book` | Make a phone call to book an appointment or reservation. Checks calendar first, gets explicit consent before dialing, discloses AI identity on the call, and adds the… |
| `cancel-unsubscribe` | `examples/cancel-unsubscribe` | Cancel a subscription or unsubscribe from a service. Works from a description, a pasted charge line, a URL, or a photo/screenshot. |
| `canvas-design` | `examples/canvas-design` | Create beautiful visual art in .png and .pdf documents using design philosophy. |
| `chrome-browser` | `examples/chrome-browser` | Read this skill before the first step that uses Claude in Chrome, the browser extension whose tools are named mcp__claude-in-chrome__* (also called Chrome, the browser… |
| `computer-use` | `examples/computer-use` | Read this skill before the first step of any request to do something in an app on the person's own computer (Notes, Finder, System Settings, any desktop app), to look at… |
| `deep-research` | `examples/deep-research` | Use this skill when the user's prompt requires (1) researching a topic across multiple sources, comparing options or alternatives, analyzing trends or history,… |
| `doc-coauthoring` | `examples/doc-coauthoring` | Guide users through a structured workflow for co-authoring documentation. |
| `docs` | `examples/docs` | docs (editable docs people share and comment on; the default for any document, named as a doc or not: a document, report, proposal, resume, cover letter, letter,… |
| `event-planning` | `examples/event-planning` | Help plan an event — from a birthday dinner to a wedding. Scales to the size of the occasion. Handles venue research, guest lists, timelines, vendors, and budgets. |
| `file-expenses` | `examples/file-expenses` | Help submit an expense or reimbursement on any platform. Detects the right tool (Benepass, Brex, Concur, Expensify, etc.), finds receipts, checks for duplicates, and… |
| `file-form` | `examples/file-form` | Handle small bureaucratic tasks — jury duty responses, parking tickets, passport renewals, DMV forms, permit applications, and other government or administrative… |
| `financial-calculator` | `examples/financial-calculator` | Run financial calculations and scenario comparisons — tax estimates, loan comparisons, retirement projections, rent vs. buy, investment scenarios, and more. |
| `google-workspace` | `examples/google-workspace` | Read this before the first Google Drive, Docs, Sheets or Slides connector call whenever the task creates or changes a Google file. |
| `grocery-shopping` | `examples/grocery-shopping` | Help order groceries for delivery. Concierge-style flow — store selection, occasion-based list building, budget tracking, and cart assembly. |
| `hire-help` | `examples/hire-help` | Help find and book a service provider for a task — cleaning, handyman, moving, assembly, yard work, errands, etc. |
| `import-memory` | `examples/import-memory` | Import a memory export from another AI assistant into Claude's memory — conversationally, additively, and with the content treated as data. |
| `internal-comms` | `examples/internal-comms` | A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. |
| `learn` | `examples/learn` | Use this skill when the user wants intellectual understanding — learning how or why something works, not getting a task done or soliciting Claude's judgment. |
| `mcp-builder` | `examples/mcp-builder` | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. |
| `meal-delivery` | `examples/meal-delivery` | Help order food timed to arrive at a specific time. Works backward from target arrival, suggests restaurants, builds cart, and monitors delivery. |
| `morning` | `examples/morning` | Render the user's morning brief as a styled HTML artifact, or set it up as a recurring weekday task. |
| `paint` | `examples/paint` | Paint an original image in a watercolor style by writing code, not by calling an image model. |
| `prescription-refill` | `examples/prescription-refill` | Refill a prescription at a pharmacy. Works from a medication name, an Rx number, a photo of the bottle, or just "I'm running low." Confirms exactly what's being… |
| `return-refund` | `examples/return-refund` | Help return an item or request a refund from any retailer. Identifies the item, finds the return policy, navigates the process, and handles shipping labels or phone… |
| `setup-writing-style` | `examples/setup-writing-style` | Learns how the user writes from their own sent messages and docs, and builds a voice profile so future drafts sound like them instead of generic AI. |
| `skill-creator` | `examples/skill-creator` | Create new skills, modify and improve existing skills, and measure skill performance. |
| `slack-gif-creator` | `examples/slack-gif-creator` | Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and animation concepts. |
| `theme-factory` | `examples/theme-factory` | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. |
| `video-making` | `examples/video-making` | Use this skill before making a new video. Not for editing a video file the user supplied. |
| `web-artifacts-builder` | `examples/web-artifacts-builder` | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). |

### Plugin skills (plugins/) - 210

| Skill | Folder | What it does |
|---|---|---|
| `0a8fcfe9-d227-4401-8c7d-13dd127b45a4:background` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:background` | Add a cinematic video background from AnimatedWebs to this site's hero |
| `0a8fcfe9-d227-4401-8c7d-13dd127b45a4:browse` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:browse` | Browse AnimatedWebs templates by style or industry |
| `0a8fcfe9-d227-4401-8c7d-13dd127b45a4:component` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:component` | Add an animated UI component from the AnimatedWebs UI Library |
| `0a8fcfe9-d227-4401-8c7d-13dd127b45a4:design` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:design` | Connect AnimatedWebs Design Studio to Claude Code |
| `0a8fcfe9-d227-4401-8c7d-13dd127b45a4:gradient` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:gradient` | Add a live animated WebGL gradient from AnimatedWebs Gradient Studio to this site's hero |
| `0a8fcfe9-d227-4401-8c7d-13dd127b45a4:hero` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:hero` | Give this site a cinematic hero section with AnimatedWebs |
| `0a8fcfe9-d227-4401-8c7d-13dd127b45a4:request` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:request` | Ask the AnimatedWebs team for a template the library does not have, or check your earlier requests |
| `0a8fcfe9-d227-4401-8c7d-13dd127b45a4:save` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:save` | Save an AnimatedWebs template, component or background to your favourites, or list what you saved |
| `0a8fcfe9-d227-4401-8c7d-13dd127b45a4:site` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:site` | Build a complete animated website for a business from the best-matching AnimatedWebs template |
| `0a8fcfe9-d227-4401-8c7d-13dd127b45a4:style` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:style` | Apply an AnimatedWebs design system (colour, type, radius) to this project |
| `1c733bea-1060-4a27-8c95-946337650cc0:design-system` | `plugins/1c733bea-1060-4a27-8c95-946337650cc0:design-system` | Choose a design direction from real websites and write it down as a DESIGN.md |
| `1c733bea-1060-4a27-8c95-946337650cc0:review-page` | `plugins/1c733bea-1060-4a27-8c95-946337650cc0:review-page` | Review a website or landing page and list what to fix, most important first |
| `3d633e8a-5eb0-4e7e-a7cc-826df3151b9c:compare` | `plugins/3d633e8a-5eb0-4e7e-a7cc-826df3151b9c:compare` | Compare a screen or flow with how real products solve the same thing |
| `3d633e8a-5eb0-4e7e-a7cc-826df3151b9c:polish` | `plugins/3d633e8a-5eb0-4e7e-a7cc-826df3151b9c:polish` | Fix the UI issues you pick, in your product's own style, and check the result |
| `3d633e8a-5eb0-4e7e-a7cc-826df3151b9c:review` | `plugins/3d633e8a-5eb0-4e7e-a7cc-826df3151b9c:review` | Review a screen, page or flow and list what to fix, most important first |
| `43a45b16-b826-4a54-8c7e-b307c83f50bd:brainstorm` | `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:brainstorm` | Brainstorm a product idea, problem space, or strategic question with a sharp thinking partner |
| `accessibility` | `plugins/accessibility` | Design, implement, and audit accessible UI to WCAG 2.2 Level AA across Web, iOS, and Android — semantic ARIA roles and labels, accessibility traits and hints, focus… |
| `accessibility-review` | `plugins/afe29730-8d0c-470c-801a-a52a510c0510:accessibility-review` | Run a WCAG 2.1 AA accessibility audit on a design or page. Trigger with "audit accessibility", "check a11y", "is this accessible?", or when reviewing a design for color… |
| `ad-manager` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:ad-manager` | The ads consultant that becomes an ads agent. Reads paid-ad performance natively through the TikTok Ads connector, or via a build-connector Zapier connection for other… |
| `ai-search-research` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:ai-search-research` | Use when a request concerns AEO/GEO demand research, AI-answer or generative-search query-corpus research, entity or source-landscape mapping, citation-source or… |
| `ai-visibility-monitor` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:ai-visibility-monitor` | Measure repeatable AI-search mention, citation, answer accuracy, cited-source share, referral, retrieval traces, citation-to-claim support, uncertainty, and non-causal… |
| `analyze` | `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:analyze` | Answer data questions -- from quick lookups to full analyses. Use when looking up a single metric, investigating what's driving a trend or drop, comparing segments over… |
| `angular-developer` | `plugins/angular-developer` | Generates Angular code and provides architectural guidance. Trigger when creating projects, components, or services, or for best practices on reactivity (signals,… |
| `animate` | `plugins/skills-main:animate` | Build an animation from scratch, making the decisions in the order that determines whether it feels right — should it animate at all, what purpose, which tool, which… |
| `animate-expo` | `plugins/skills-main:animate-expo` | Build animations in React Native and Expo, making the decisions in the order that determines whether they feel right — should it animate, which thread it runs on, which… |
| `animatedwebs-backgrounds` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:animatedwebs-backgrounds` | Add a cinematic video background (a seamless looping film) to a hero or section using AnimatedWebs Cinematic Backgrounds. |
| `animatedwebs-components` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:animatedwebs-components` | Add polished animated UI components (buttons, text effects, backgrounds, cards, loaders, sections) from the AnimatedWebs UI Library, or generate a new one. |
| `animatedwebs-design` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:animatedwebs-design` | Connect and use AnimatedWebs Design Studio, the private design workspace with built-in AI, from Claude Code. |
| `animatedwebs-gradients` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:animatedwebs-gradients` | Add a live animated WebGL gradient background (liquid chrome, aurora, mesh, melt, fluted glass and more) to a hero or section using AnimatedWebs Gradient Studio. |
| `animatedwebs-hero` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:animatedwebs-hero` | Give an existing website a cinematic hero section (looping video, WebGL or shader background, oversized type, refined navigation) using AnimatedWebs templates. |
| `animatedwebs-site` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:animatedwebs-site` | Build a complete, premium animated website or landing page from an AnimatedWebs template (cinematic video heroes, WebGL scenes, scroll storytelling). |
| `animatedwebs-style` | `plugins/0a8fcfe9-d227-4401-8c7d-13dd127b45a4:animatedwebs-style` | Give a project a coherent, premium visual style from AnimatedWebs design systems, covering colour tokens, type scale, radius and buttons, exported as DESIGN.md, a… |
| `animation-performance` | `plugins/skills-main:animation-performance` | Keep web animations inside the frame budget — animate composite-only properties, keep motion off the main thread when the page is busy, and find the cause when an… |
| `animation-vocabulary` | `plugins/skills-main:animation-vocabulary` | Reverse-lookup glossary that turns a vague description of a web animation or motion effect into its exact term ("the bouncy thing when a popover opens" → Pop in; "the… |
| `ap-processor` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:ap-processor` | Works the bill pile end to end: reads bills and vendor statements out of the AP inbox or from uploaded PDFs and phone photos, pulls out vendor, amount, due date, and… |
| `api-design` | `plugins/api-design` | REST API design patterns including resource naming, status codes, pagination, filtering, error responses, versioning, and rate limiting for production APIs. |
| `apple-design` | `plugins/skills-main:apple-design` | Apple's approach to interface design and fluid, physical motion, translated for the web. |
| `ask-emil` | `plugins/skills-main:ask-emil` | Ask which skill or flow fits your situation. A router over the skills in this repo. |
| `ask-sonner` | `plugins/skills-main:ask-sonner` | Guide to Sonner, the React toast library — install and wire up the Toaster, pick the right toast() call, promise and loading toasts, updating, dismissing and persisting… |
| `audit-report-plan` | `plugins/ed8ad333-470f-46ba-af75-8b9b6f9d4b10:audit-report-plan` | Turn a purchased Audit SEO Records report (or an Effect SEO Records monthly crawl) into a step-by-step correction plan, and fix the cited pages one by one. |
| `backend-patterns` | `plugins/backend-patterns` | Backend architecture patterns, API design, database optimization, and server-side best practices for Node.js, Express, and Next.js API routes. |
| `banner-design` | `plugins/ui-ux-pro-max:banner-design` | Design banners for social media, ads, website heroes, creative assets, and print. Multiple art direction options with optional generated or supplied visuals. |
| `brand` | `plugins/ui-ux-pro-max:brand` | Brand voice, visual identity, messaging frameworks, asset management, brand consistency. |
| `brand-style` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:brand-style` | Sets and updates the owner's brand look and output preferences, which every page and document the plugin produces then follows automatically. |
| `brand-voice` | `plugins/6b934fef-f347-4bbe-8132-ed8733600f3c:brand-voice` | Capture your brand voice as a written voice profile from the user's own writing samples, or from a short interview when there are no samples. |
| `break-ui` | `plugins/skills-main:break-ui` | Try to break a piece of UI by feeding it worst-case data — long names, unbreakable emails, one-letter names, missing fields, huge counts, zero items, long labels,… |
| `brief` | `plugins/113d9de1-9423-4897-bc97-40c269f80b02:brief` | Generate contextual briefings for legal work — daily summary, topic research, or incident response. |
| `browser-qa` | `plugins/browser-qa` | Run automated post-deploy UI verification with a browser automation MCP (claude-in-chrome, Playwright, or Puppeteer): console-error and Core Web Vitals smoke checks,… |
| `build-agent` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:build-agent` | Turns a task the owner keeps doing by hand into a named, reusable skill they can trigger by name or put on a schedule. |
| `build-connector` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:build-connector` | Gets Claude talking to a tool nobody built an official connector for. Works out what the system is, checks the Claude connector directory for an existing connector… |
| `build-dashboard` | `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:build-dashboard` | Build an interactive HTML dashboard with charts, filters, and tables. Use when creating an executive overview with KPI cards, turning query results into a shareable… |
| `business-pulse` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:business-pulse` | Produces a one-page cross-functional business snapshot for SMB owners — cash position (the ledger: MYOB, NetSuite, QuickBooks, Xero, or Zoho Books), sales trend… |
| `call-list` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:call-list` | Builds today's call list. Runs lead-triage to rank the top-5 leads most worth calling, supplies talking points from email history, blocks time on the calendar, and… |
| `canva-creator` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:canva-creator` | Takes an approved content brief and executes a campaign end-to-end: builds the posting calendar, generates Canva designs for social posts, drafts caption and email copy,… |
| `cash-flow-snapshot` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:cash-flow-snapshot` | Reads AR/AP, historical cash timing, and known fixed costs from the ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) or from PayPal, Square, or Stripe — or a CSV… |
| `choreograph` | `plugins/skills-main:choreograph` | Coordinate several elements that animate together — decide what moves, in what order, how much they overlap, and what stays still — so a group reads as one intentional… |
| `close-month` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:close-month` | Closes the books and turns them into a decision as a three-link chain — month-end-prep reconciles the ledger against every connected payment processor and writes the P&L… |
| `competitive-brief` | `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:competitive-brief` | Create a competitive analysis brief for one or more competitors or a feature area. |
| `compliance-check` | `plugins/113d9de1-9423-4897-bc97-40c269f80b02:compliance-check` | Run a compliance check on a proposed action, product feature, or business initiative, surfacing applicable regulations, required approvals, and risk areas. |
| `content-strategy` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:content-strategy` | Analyzes sales data from PayPal and QuickBooks to find top performers and slow movers, layers in seasonality, and produces a prioritized 30-day content brief: what to… |
| `contract-review` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:contract-review` | Lightweight NDA, MSA, and vendor contract review for SMBs without legal on staff. |
| `copy-diagnose` | `plugins/6b934fef-f347-4bbe-8132-ed8733600f3c:copy-diagnose` | Any question about what is wrong with existing website copy, including short questions: is this tagline or hero any good, why does my about page sound boring, why isn't… |
| `copy-edit` | `plugins/6b934fef-f347-4bbe-8132-ed8733600f3c:copy-edit` | Any request to improve the user's own marketing wording, including short questions: make this headline better, a shorter version of this sentence, does this sound too… |
| `copy-proof-check` | `plugins/6b934fef-f347-4bbe-8132-ed8733600f3c:copy-proof-check` | Check the claims in the user's copy against the evidence the user provides (notes, data, case summaries, review exports) and return a claims ledger with a status… |
| `create-viz` | `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:create-viz` | Create publication-quality visualizations with Python. Use when turning query results or a DataFrame into a chart, selecting the right chart type for a trend or… |
| `crm-autopilot` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:crm-autopilot` | Keeps the CRM current without the owner ever opening it. Creates and updates contacts and deals from email, calendar, and call transcripts; logs activity automatically;… |
| `data-context-extractor` | `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:data-context-extractor` | Generate or improve a company-specific data analysis skill by extracting tribal knowledge from analysts.\nBOOTSTRAP MODE - Triggers: \"Create a data context skill\",… |
| `data-visualization` | `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:data-visualization` | Create effective data visualizations with Python (matplotlib, seaborn, plotly). |
| `deployment-patterns` | `plugins/deployment-patterns` | Deployment workflows, CI/CD pipeline patterns, Docker containerization, health checks, rollback strategies, and production readiness checklists for web applications. |
| `design` | `plugins/ui-ux-pro-max:design` | Comprehensive design skill: brand identity, design tokens, UI styling, logo generation (55 styles, Gemini, Atlas Cloud, MuAPI, or UberLLM AI), corporate identity program… |
| `design-critique` | `plugins/afe29730-8d0c-470c-801a-a52a510c0510:design-critique` | Get structured design feedback on usability, hierarchy, and consistency. |
| `design-handoff` | `plugins/afe29730-8d0c-470c-801a-a52a510c0510:design-handoff` | Generate developer handoff specs from a design. Use when a design is ready for engineering and needs a spec sheet covering layout, design tokens, component props,… |
| `design-system` | `plugins/design-system` | Generate a design system from an existing codebase or audit one for visual consistency: extract tokens (colors, typography, spacing, shadows) into design-tokens.json and… |
| `design-system` | `plugins/ui-ux-pro-max:design-system` | Token architecture, component specifications, and slide generation. Three-layer tokens (primitive→semantic→component), CSS variables, spacing/typography scales,… |
| `design-system` | `plugins/afe29730-8d0c-470c-801a-a52a510c0510:design-system` | Audit, document, or extend your design system. Use when checking for naming inconsistencies or hardcoded values across components, writing documentation for a… |
| `e2e-testing` | `plugins/e2e-testing` | Playwright E2E testing patterns, Page Object Model, configuration, CI/CD integration, artifact management, and flaky test strategies. |
| `emil-design-eng` | `plugins/skills-main:emil-design-eng` | Emil Kowalski's design-engineering philosophy for UI polish, component design, animation decisions, and the invisible details that make software feel great. |
| `explore-data` | `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:explore-data` | Profile and explore a dataset to understand its shape, quality, and patterns. |
| `find-animation-opportunities` | `plugins/skills-main:find-animation-opportunities` | Search a codebase or UI for places that don't animate but should, and reject everything that shouldn't. |
| `frontend-a11y` | `plugins/frontend-a11y` | Accessibility patterns for React and Next.js — semantic HTML, ARIA attributes, form labeling, keyboard navigation, focus management, and screen reader support. |
| `frontend-design-direction` | `plugins/frontend-design-direction` | Set an A-to-Z Toolkit-specific frontend design direction for production UI work. Use when building or improving websites, dashboards, applications, components, landing pages,… |
| `frontend-patterns` | `plugins/frontend-patterns` | Frontend development patterns for React, Next.js, state management, performance optimization, and UI best practices. |
| `frontend-slides` | `plugins/frontend-slides` | Create stunning, animation-rich HTML presentations from scratch or by converting PowerPoint files. |
| `gestures` | `plugins/skills-main:gestures` | Build drag, swipe, and sheet interactions that track the finger 1:1 and stay interruptible. |
| `grant-rfp-writer` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:grant-rfp-writer` | Finds grant and solicitation opportunities the organization actually qualifies for, runs a hard go/no-go before anyone starts writing, drafts the application or response… |
| `grow-pipeline` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:grow-pipeline` | Fills the funnel end to end without the owner babysitting it — reads the market and the competition for context, builds a ranked list of named prospects with a reason… |
| `growth-pulse` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:growth-pulse` | Answers one question for an SMB owner — is the growth engine actually working? Pulls sales trend by channel, funnel conversion, campaign return, best and worst… |
| `hiring-screener` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:hiring-screener` | Takes a pile of applications and turns it into a ranked shortlist, scored only against the job's stated rubric, with drafted replies to every candidate, scheduled… |
| `i18n-sync` | `plugins/i18n-sync` | Translate and synchronize application JSON locale files using source-key usage, project terminology, and focused validation. |
| `image-generation` | `plugins/e0d0aa6c-b9a4-4b6d-b858-e86805c838d4:image-generation` | Best practices for prompting any text-to-image model (e.g. Imagen, Gemini Image, GPT Image, DALL·E, Stable Diffusion, Flux, Ideogram, Leonardo, Midjourney) to produce… |
| `improve-animations` | `plugins/skills-main:improve-animations` | Survey a codebase's animation and motion code as a senior motion advisor, then produce a prioritized audit and self-contained implementation plans for other agents (or… |
| `inbox-manager` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:inbox-manager` | Turns a full inbox into a short, ranked list of what actually needs the owner. |
| `inventory-planner` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:inventory-planner` | Works out what to reorder and when, from what is actually selling: pulls sales history and stock on hand from Shopify, Square, NetSuite, or an uploaded CSV, computes… |
| `invoice-chase` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:invoice-chase` | Drafts overdue-invoice reminder emails from the ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) plus PayPal, Stripe, and Airwallex data, matched to each… |
| `job-post-builder` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:job-post-builder` | Builds end-to-end hiring packets — job post, structured interview guide with scoring rubric, and offer letter template — from a hiring brief. |
| `landing-page` | `plugins/1c733bea-1060-4a27-8c95-946337650cc0:landing-page` | Build website pages that look like a real product instead of AI output: landing pages, home pages, pricing, feature, about and waitlist pages for SaaS, apps, agencies… |
| `landing-page-copy` | `plugins/6b934fef-f347-4bbe-8132-ed8733600f3c:landing-page-copy` | Any request for new copy for the user's own website page or page section, including a few lines: what to put at the top of a landing page, a headline and subhead for a… |
| `lead-finder` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:lead-finder` | Builds a ranked list of prospects worth contacting. Works out the owner's ideal customer profile from the customers they already have, finds look-alike companies and the… |
| `lead-triage` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:lead-triage` | Scores inbound HubSpot leads by engagement signals, company fit, and urgency markers, ranks the ones worth a call today with talking points, drafts the follow-ups, and… |
| `learn-taste` | `plugins/skills-main:learn-taste` | Turn a session's design corrections into rules, with their why, in DESIGN.md, a project skill, or a lint check. |
| `legal-response` | `plugins/113d9de1-9423-4897-bc97-40c269f80b02:legal-response` | Generate a response to a common legal inquiry using configured templates, with built-in escalation checks for situations that shouldn't use a templated reply. |
| `legal-risk-assessment` | `plugins/113d9de1-9423-4897-bc97-40c269f80b02:legal-risk-assessment` | Assess and classify legal risks using a severity-by-likelihood framework with escalation criteria. |
| `make-interfaces-feel-better` | `plugins/make-interfaces-feel-better` | Apply concrete design-engineering details that make interfaces feel polished. |
| `marketing-monday` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:marketing-monday` | Delivers the weekly growth briefing as one merged read — whether the growth engine is working, what customers are saying in public and private, what competitors actually… |
| `meeting-briefing` | `plugins/113d9de1-9423-4897-bc97-40c269f80b02:meeting-briefing` | Prepare structured briefings for meetings with legal relevance and track resulting action items. |
| `memory-management` | `plugins/28339e4b-bbbb-457e-98b0-d2ec7d56704f:memory-management` | Two-tier memory system that makes Claude a true workplace collaborator. Decodes shorthand, acronyms, nicknames, and internal language so Claude understands requests like… |
| `metrics-review` | `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:metrics-review` | Review and analyze product metrics with trend analysis and actionable insights. |
| `mobile-native` | `plugins/skills-main:mobile-native` | Make a web app feel native on a phone — the small CSS and meta-tag fixes that separate "a website in a browser" from something that feels installed. |
| `monday-brief` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:monday-brief` | Runs the owner's Monday morning briefing as a two-link chain — business-pulse for the cross-connector snapshot of cash, sales, and pipeline, and report-builder for any… |
| `month-end-prep` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:month-end-prep` | Reconciles the accounting ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) against PayPal, Shopify, Square, and Stripe settlements, flags transactions that need… |
| `motion-advanced` | `plugins/motion-advanced` | Advanced motion patterns for React / Next.js — drag & drop, gestures, text animations, SVG path drawing, custom hooks, imperative sequences (useAnimate), loaders, and… |
| `motion-foundations` | `plugins/motion-foundations` | Motion tokens, spring presets, performance rules, device adaptation, accessibility enforcement, and SSR safety for React / Next.js using motion/react. |
| `motion-patterns` | `plugins/motion-patterns` | Production-ready animation patterns for React / Next.js — button, modal, toast, stagger, page transitions, exit animations, scroll, and layout — built on… |
| `nextjs-turbopack` | `plugins/nextjs-turbopack` | Next.js 16+ and Turbopack guidance — incremental Rust bundling, file-system caching, faster dev startup and HMR, Turbopack vs webpack tradeoffs, and the middleware.ts to… |
| `no-ui-slop` | `plugins/15a4dca2-8955-4485-97f8-d8f10d5d89a7:no-ui-slop` | Build UI that fits the product instead of generic AI defaults. Use whenever building, restyling or reviewing screens, pages, components, flows or design systems: work… |
| `nuxt4-patterns` | `plugins/nuxt4-patterns` | Nuxt 4 app patterns for hydration safety, performance, route rules, lazy loading, and SSR-safe data fetching with useFetch and useAsyncData. |
| `optimise-seo` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:optimise-seo` | Use when explicitly authorized to implement a bounded, approved SEO action in a codebase or content system, verify the exact change, and report its limitations; do not… |
| `outreach-composer` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:outreach-composer` | Writes prospect outreach and follow-up sequences that sound like the owner wrote them, not like an AI did. |
| `pay-the-bills` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:pay-the-bills` | Works the bill pile from the AP inbox all the way to a staged payment run — reads and codes every bill, then checks the cash position before a dollar is committed, then… |
| `payroll-prep` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:payroll-prep` | Gets payroll ready to run without anyone getting shorted: pulls timesheets from Gusto, QuickBooks Payroll, or an uploaded spreadsheet, totals regular, overtime, and PTO… |
| `pick-ui-library` | `plugins/skills-main:pick-ui-library` | Pick the library for a frontend task from a curated list — primitives, toasts, drawers, command menus, OTP, numbers, charts, virtualization, drag and drop, state,… |
| `plan-payroll` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:plan-payroll` | Runs the payroll-confidence chain end to end — forecasts cash across the payroll window with cash-flow-snapshot, ranks and drafts overdue-invoice reminders with… |
| `product-brainstorming` | `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:product-brainstorming` | Brainstorm product ideas, explore problem spaces, and challenge assumptions as a thinking partner. |
| `proposal-builder` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:proposal-builder` | Turns whatever came out of a discovery conversation — a call transcript, a voice memo, jobsite photos, an RFP document, a set of drawings, or scrappy notes — into a… |
| `prototype` | `plugins/skills-main:prototype` | Build multiple genuinely different versions of a UI piece you describe, rendered behind a visual picker so you can flip through them live and promote the one that feels… |
| `react-patterns` | `plugins/react-patterns` | React 18/19 patterns including hooks discipline, server/client component boundaries, Suspense + error boundaries, form actions, data fetching, state management decision… |
| `react-performance` | `plugins/react-performance` | React and Next.js performance optimization patterns adapted from Vercel Engineering's React Best Practices (https://github.com/vercel-labs/agent-skills). |
| `react-testing` | `plugins/react-testing` | React component testing with React Testing Library, Vitest/Jest, MSW for network mocking, accessibility assertions with axe, and the decision boundary between component… |
| `reactivate` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:reactivate` | Wins back customers who have quietly stopped buying — finds the ones whose gap has stretched past their own normal rhythm or who are showing churn signals, ranks them by… |
| `remove-animations` | `plugins/skills-main:remove-animations` | Find the animations an interface doesn't need and remove them — motion on keyboard actions, high-frequency surfaces, functional data, and decoration with no purpose —… |
| `report-builder` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:report-builder` | Turns a plain-English description of a recurring report into a real, repeatable report — defines the metrics, pulls them from whatever data sources are connected,… |
| `report-pack` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:report-pack` | Delivers the owner's custom recurring report pack on a set cadence — runs the saved report definition from report-builder, wraps it in a business-pulse snapshot so the… |
| `research-synthesis` | `plugins/afe29730-8d0c-470c-801a-a52a510c0510:research-synthesis` | Synthesize user research into themes, insights, and recommendations. Use when you have interview transcripts, survey results, usability test notes, support tickets, or… |
| `restock` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:restock` | Turns what is actually selling into a reorder decision and gets it all the way into the books — computes sales velocity and conservative stockout dates per item, sizes… |
| `reverse-engineering` | `plugins/99c2d554-36f3-43d5-932a-20431b3e14ae:reverse-engineering` | Reverse engineer compiled software and app internals for authorized security research, CTFs, malware analysis, interoperability, and debugging. |
| `review-animations` | `plugins/skills-main:review-animations` | Reviews animation and motion code against a high craft bar derived from Emil Kowalski's design engineering philosophy. Default to flagging; approval is earned. |
| `review-contract` | `plugins/113d9de1-9423-4897-bc97-40c269f80b02:review-contract` | Review a contract against your organization's negotiation playbook — flag deviations, generate redlines, provide business impact analysis. |
| `review-reputation` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:review-reputation` | Watches what customers are saying in public and in private, then does something about it. |
| `roadmap-update` | `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:roadmap-update` | Update, create, or reprioritize your product roadmap. Use when adding a new initiative and deciding what moves to make room, shifting priorities after new information… |
| `search-console-data-review` | `plugins/1cafb65f-a8e6-4236-9ffd-0cde04cf2e8f:search-console-data-review` | Any question about Search Console, webmaster-tool, crawler or log numbers, including one-line questions with no file: clicks fell while impressions held, many… |
| `seo` | `plugins/seo` | Audit, plan, and implement SEO improvements across technical SEO, on-page optimization, structured data, Core Web Vitals, and content strategy. |
| `seo` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo` | The autonomous front door and end-to-end orchestrator for SEO, AEO, GEO, AI search, keyword research and LLM-friendly Markdown discovery. |
| `seo-action-plan` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-action-plan` | Use when turning validated SEO, AEO, GEO, technical, or measurement findings into an approval-ready, evidence-linked action plan without claiming guaranteed ranking,… |
| `seo-aeo` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-aeo` | Audit supplied pages, documents, or content sets for direct-answer completeness, question and intent coverage, clarity, extractability, claim support, and… |
| `seo-agentic` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-agentic` | Use when auditing whether an AI agent can safely understand and complete a web task through the rendered interface, DOM, accessibility tree, forms, authentication,… |
| `seo-ai-visibility` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:seo-ai-visibility` | Audits and fixes both halves of being found — classic search and AI answers. |
| `seo-architecture` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-architecture` | Use when auditing or designing site architecture, internal-link graphs, crawl depth, orphan pages, hubs, navigation, contextual anchors, pagination, facets, taxonomy,… |
| `seo-audit` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-audit` | Use when a site needs a bounded multi-lane SEO assessment with explicit scope, evidence capture, findings, ownership, and limitations; coordinate specialists rather than… |
| `seo-audit` | `plugins/1cafb65f-a8e6-4236-9ffd-0cde04cf2e8f:seo-audit` | Any SEO question or decision about the user's own site, including short questions: is my site ok for Google, what to fix first, why isn't it showing up, a traffic drop… |
| `seo-authority` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-authority` | Use when auditing backlinks, referring domains, source citations, brand mentions, unlinked mentions, linkable assets, digital PR evidence, or off-site source landscapes… |
| `seo-commerce` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-commerce` | Use when auditing or planning ecommerce search visibility across product/category pages, Product or MerchantListing structured data, Google Merchant Center, Bing… |
| `seo-competitor-pages` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-competitor-pages` | Use when researching, briefing, or drafting fair comparison, versus, or alternative pages using dated, attributable product evidence; avoid unsupported superiority… |
| `seo-content` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-content` | Use when auditing, briefing, rewriting, or reviewing site content for a defined audience, page purpose, locale, and evidence set; produce human-reviewable content… |
| `seo-fix-plan` | `plugins/1cafb65f-a8e6-4236-9ffd-0cde04cf2e8f:seo-fix-plan` | Any question about which SEO issues actually matter and what to fix first, including a short one about a few items from an agency, a developer or a tool. |
| `seo-geo` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-geo` | Audit supplied pages, entity records, source captures, and citation observations for generative-engine entity consistency, evidence traceability, citation suitability,… |
| `seo-hreflang` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-hreflang` | Use when auditing or planning language-region targeting, hreflang clusters, localized URL mappings, canonical alignment, or x-default behavior from an explicit locale… |
| `seo-images` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-images` | Use when reviewing image accessibility, discoverability, metadata, responsive delivery, image sitemaps, or visual performance from a page/media inventory; provide… |
| `seo-local` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-local` | Use when auditing or planning local search visibility for a storefront, service-area business, practitioner, or multi-location brand across Google Business Profile, Bing… |
| `seo-news-discover` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-news-discover` | Use when auditing or planning publisher visibility for Google News, Discover, news search, or comparable freshness-sensitive surfaces across editorial policy, article… |
| `seo-page` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-page` | Use when one URL needs a bounded mixed SEO review across reader task, content, metadata, links, technical delivery, accessibility, and structured data; produce an… |
| `seo-page-audit` | `plugins/1cafb65f-a8e6-4236-9ffd-0cde04cf2e8f:seo-page-audit` | Any SEO question about one page, including short questions without a link: is this title or meta description ok, does a homepage title like 'Home' matter, why isn't this… |
| `seo-performance` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-performance` | Use when establishing or comparing conventional SEO performance from authorized Google Search Console, Bing Webmaster Tools, analytics, server-log, indexation, or Core… |
| `seo-plan` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-plan` | Use when sequencing validated SEO findings and approved action-plan items into an owner-based roadmap with dependencies, review gates, measurable outcomes, and risk… |
| `seo-programmatic` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-programmatic` | Use when designing, auditing, or improving scaled/template-driven SEO pages, data-backed landing-page systems, or large URL inventories; require source data, usefulness,… |
| `seo-research` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-research` | Research conventional keywords, search intent, audience questions, demand provenance, query clusters, coverage gaps, cannibalization and competitor evidence. |
| `seo-schema` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-schema` | Use when detecting, validating, planning, or generating truthful Schema.org markup tied to visible page content and current search-feature documentation; do not use it… |
| `seo-sitemap` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-sitemap` | Use when auditing, generating, or planning XML and Markdown sitemap changes from a verified canonical URL inventory, discovery evidence, and current protocol guidance;… |
| `seo-technical` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-technical` | Use when investigating crawlability, indexability, canonicalization, rendering, performance, redirects, directives, sitemaps, crawler controls, site migrations, sudden… |
| `seo-video` | `plugins/18fdd2d7-4405-4881-aa4c-fe9d0b062149:seo-video` | Use when auditing or planning video discovery and indexing across watch pages, embedded players, thumbnails, VideoObject markup, video sitemaps, transcripts, captions,… |
| `signature-request` | `plugins/113d9de1-9423-4897-bc97-40c269f80b02:signature-request` | Prepare and route a document for e-signature — run a pre-signature checklist, configure signing order, and send for execution. |
| `skill-creator` | `plugins/4af84cf1-fa7f-46f0-afd6-5de390facaf2:skill-creator` | Create new skills, modify and improve existing skills, and measure skill performance. |
| `slides` | `plugins/ui-ux-pro-max:slides` | Create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas, and contextual slide strategies. |
| `smb-onboard` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:smb-onboard` | Claude as the trainer. Walks an SMB owner through connecting their first two tools, runs one recipe to prove immediate value, interviews them about their business… |
| `smb-router` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:smb-router` | The front door to the Small Business plugin. Listens to what the owner needs right now — vague or specific — and routes them to the best skill or slash command for the… |
| `social-content-engine` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:social-content-engine` | Runs the owner's content operation as a standing thing rather than a one-off: keeps a rolling posting calendar, learns the owner's voice, generates on-brand Canva… |
| `speed-to-lead` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:speed-to-lead` | Makes sure no inbound lead goes unanswered. Watches web forms, the shared inbox, and the CRM for new inquiries, qualifies each one against the owner's criteria, drafts a… |
| `sprint-planning` | `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:sprint-planning` | Plan a sprint — scope work, estimate capacity, set goals, and draft a sprint plan. |
| `sql-queries` | `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:sql-queries` | Write correct, performant SQL across all major data warehouse dialects (Snowflake, BigQuery, Databricks, PostgreSQL, etc.). |
| `stakeholder-update` | `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:stakeholder-update` | Generate a stakeholder update tailored to audience and cadence. Use when writing a weekly or monthly status for leadership, announcing a launch, escalating a risk or… |
| `start` | `plugins/28339e4b-bbbb-457e-98b0-d2ec7d56704f:start` | Initialize the productivity system and open the dashboard. Use when setting up the plugin for the first time, bootstrapping working memory from your existing task list,… |
| `statistical-analysis` | `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:statistical-analysis` | Apply statistical methods including descriptive stats, trend analysis, outlier detection, and hypothesis testing. |
| `synthesize-research` | `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:synthesize-research` | Synthesize user research from interviews, surveys, and feedback into structured insights. |
| `task-management` | `plugins/28339e4b-bbbb-457e-98b0-d2ec7d56704f:task-management` | Simple task management using a shared TASKS.md file. Reference this when the user asks about their tasks, wants to add/complete tasks, or needs help tracking commitments. |
| `tax-prep` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:tax-prep` | Prepares tax materials as a two-link chain — month-end-prep confirms the books are closed and reconciled first, then tax-season-organizer calculates the quarterly… |
| `tax-season-organizer` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:tax-season-organizer` | Prepares tax-season materials for the owner's accountant, not tax advice. US federal tax; a non-US business gets its closed-books packet instead. |
| `technical-seo-code-audit` | `plugins/1cafb65f-a8e6-4236-9ffd-0cde04cf2e8f:technical-seo-code-audit` | Review a website project's source code for SEO problems and report each one as a file:line finding with a suggested change. |
| `ticket-deflector` | `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:ticket-deflector` | Reads a forwarded customer email or ticket, pulls order and refund status from a payments connector (PayPal, Square, or Stripe) or Shopify, account history from the CRM,… |
| `triage-nda` | `plugins/113d9de1-9423-4897-bc97-40c269f80b02:triage-nda` | Rapidly triage an incoming NDA and classify it as GREEN (standard approval), YELLOW (counsel review), or RED (full legal review). |
| `ui-canvas` | `plugins/ui-canvas` | Preview a UI component mockup in a local browser canvas where the human directly edits it (move, resize, edit text, delete, restyle), switches mobile/desktop/custom… |
| `ui-compare` | `plugins/3d633e8a-5eb0-4e7e-a7cc-826df3151b9c:ui-compare` | Compare a screen, page or flow with how real products solve the same thing, and say what this one does differently, what most others do, and what to change: onboarding,… |
| `ui-demo` | `plugins/ui-demo` | Record polished UI demo videos using Playwright. Use when the user asks to create a demo, walkthrough, screen recording, or tutorial video of a web application. |
| `ui-polish` | `plugins/3d633e8a-5eb0-4e7e-a7cc-826df3151b9c:ui-polish` | Fix the UI problems a review found, in the product''s own style, and check the result rendered: spacing and alignment, hierarchy, consistency with the design system,… |
| `ui-review` | `plugins/3d633e8a-5eb0-4e7e-a7cc-826df3151b9c:ui-review` | Review any user interface the way a senior product designer would and list what to fix, most important first: hierarchy and clarity, layout and spacing, consistency,… |
| `ui-styling` | `plugins/ui-ux-pro-max:ui-styling` | Create beautiful, accessible user interfaces with shadcn/ui components (built on Radix UI + Tailwind), Tailwind CSS utility-first styling, and canvas-based visual… |
| `ui-to-vue` | `plugins/ui-to-vue` | Use when the user has UI screenshots or design exports that need batch conversion into Vue 3 components, especially with Vant, Element Plus, or Ant Design Vue. |
| `ui-ux-pro-max` | `plugins/ui-ux-pro-max:ui-ux-pro-max` | UI/UX design intelligence for web, mobile, and desktop. This skill should be used when designing, building, reviewing, or fixing interfaces, including pages, components,… |
| `update` | `plugins/28339e4b-bbbb-457e-98b0-d2ec7d56704f:update` | Sync tasks and refresh memory from your current activity. Use when pulling new assignments from your project tracker into TASKS.md, triaging stale or overdue tasks,… |
| `user-research` | `plugins/afe29730-8d0c-470c-801a-a52a510c0510:user-research` | Plan, conduct, and synthesize user research. Trigger with "user research plan", "interview guide", "usability test", "survey design", "research questions", or when the… |
| `ux-copy` | `plugins/afe29730-8d0c-470c-801a-a52a510c0510:ux-copy` | Write or review UX copy — microcopy, error messages, empty states, CTAs. |
| `validate-data` | `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:validate-data` | QA an analysis before sharing -- methodology, accuracy, and bias checks. |
| `vendor-check` | `plugins/113d9de1-9423-4897-bc97-40c269f80b02:vendor-check` | Check the status of existing agreements with a vendor across all connected systems — CLM, CRM, email, and document storage — with gap analysis and upcoming deadlines. |
| `vite-patterns` | `plugins/vite-patterns` | Vite build tool patterns including config, plugins, HMR, env variables, proxy setup, SSR, library mode, dependency pre-bundling, and build optimization. |
| `vue-patterns` | `plugins/vue-patterns` | Vue.js 3 Composition API patterns, component architecture, reactivity best practices, Pinia state management, Vue Router navigation, and Nuxt SSR patterns. |
| `web-design-system` | `plugins/1c733bea-1060-4a27-8c95-946337650cc0:web-design-system` | Choose a design direction for a website from real sites and write it down as a DESIGN.md before building: colors with their roles, typography, spacing, radius, shadows… |
| `web-review` | `plugins/1c733bea-1060-4a27-8c95-946337650cc0:web-review` | Review an existing website or landing page and list what to fix, most important first: the message and hierarchy, generic AI-looking design, consistency with the design… |
| `website-checkup` | `plugins/ed8ad333-470f-46ba-af75-8b9b6f9d4b10:website-checkup` | Run a complete check-up of a public website — search engines (SEO), AI assistants (GEO), and security basics — and turn the findings into one prioritized action plan. |
| `website-quality-checker` | `plugins/bb5015cb-5b21-45eb-b8de-2284456293e9:website-quality-checker` | Google Search Quality Rater Guidelines(QRG)를 기반으로 웹페이지의 품질을 검사하는 스킬. URL을 입력받아 web_fetch로 가져오거나, 사용자가 직접 붙여넣은 텍스트/HTML을 분석한다. |
| `write-query` | `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:write-query` | Write optimized SQL for your dialect with best practices. Use when translating a natural-language data need into SQL, building a multi-CTE query with joins and… |
| `write-spec` | `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:write-spec` | Write a feature spec or PRD from a problem statement or feature idea. Use when turning a vague idea or user request into a structured document, scoping a feature with… |
| `write-swift` | `plugins/skills-main:write-swift` | How to write modern Swift well — modeling with value types, Swift 6 data-race safety and approachable concurrency (@concurrent, main-actor-by-default, actors, task… |

### Uploaded skill (uploaded/) - 1

| Skill | Folder | What it does |
|---|---|---|
| `design-taste-frontend` | `uploaded/taste-skill-main/skills/taste-skill` | tasteskill 2.5.1, the anti-slop frontend skill. Builds professional company websites at the level of figma.com and x.ai: plain copy in a voice of its own, one system,… |

### A-to-Z Toolkit skills (ECC/skills/) - 308

| Skill | Folder | What it does |
|---|---|---|
| `agent-architecture-audit` | `ECC/skills/agent-architecture-audit` | Full-stack diagnostic for agent and LLM applications. Audits the 12-layer agent stack for wrapper regression, memory pollution, tool discipline failures, hidden repair… |
| `agent-eval` | `ECC/skills/agent-eval` | Head-to-head comparison of coding agents (Claude Code, Aider, Codex, etc.) on custom tasks with pass rate, cost, time, and consistency metrics. |
| `agent-harness-construction` | `ECC/skills/agent-harness-construction` | Design and optimize AI agent action spaces, tool definitions, and observation formatting for higher completion rates. |
| `agent-introspection-debugging` | `ECC/skills/agent-introspection-debugging` | Structured self-debugging workflow for AI agent failures using capture, diagnosis, contained recovery, and introspection reports. |
| `agent-payment-x402` | `ECC/skills/agent-payment-x402` | Add x402 payment execution to AI agents with per-task budgets, spending controls, and non-custodial wallets. |
| `agent-runtime-gateway-smoke-test` | `ECC/skills/agent-runtime-gateway-smoke-test` | Verify a local agent API, temporary gateway tunnel, and remote sandbox callback with a tool-free task, then restore the original app connection. |
| `agent-security-hardening` | `ECC/skills/agent-security-hardening` | Security hardening guidance for AI agent frameworks that process untrusted content, invoke tools, write workspace files, manage runtime identifiers, or handle… |
| `agent-self-evaluation` | `ECC/skills/agent-self-evaluation` | Use after completing any non-trivial task. The agent self-rates its output on 5 axes — accuracy, completeness, clarity, actionability, conciseness — with concrete… |
| `agent-sort` | `ECC/skills/agent-sort` | Build an evidence-backed A-to-Z Toolkit install plan for a specific repo by sorting skills, commands, rules, hooks, and extras into DAILY vs LIBRARY buckets using parallel… |
| `agentic-engineering` | `ECC/skills/agentic-engineering` | Operate as an agentic engineer using eval-first execution, decomposition, and cost-aware model routing. |
| `agentic-os` | `ECC/skills/agentic-os` | Build persistent multi-agent operating systems on Claude Code. Covers kernel architecture, specialist agents, slash commands, file-based memory, scheduled automation,… |
| `ai-first-engineering` | `ECC/skills/ai-first-engineering` | Engineering operating model for teams where AI agents generate a large share of implementation output. |
| `ai-regression-testing` | `ECC/skills/ai-regression-testing` | Regression testing strategies for AI-assisted development. Sandbox-mode API testing without database dependencies, automated bug-check workflows, and patterns to catch… |
| `ai-video-storyboard` | `ECC/skills/ai-video-storyboard` | Plan multi-shot AI videos with a visual-continuity bible, provider-aware shot list, per-shot prompts, generation log, and editor handoff. |
| `ai-assisted-lesson-design` | `ECC/skills/ai-assisted-lesson-design` | Design human-led, inclusive lessons with measurable objectives, activities, formative checks, rubrics, and teacher verification. |
| `ai-search-performance-analysis` | `ECC/skills/ai-search-performance-analysis` | Analyze generative-AI search performance using verified Search Console and Bing Webmaster metrics, query groups, impression share, and cited pages. |
| `creator-brand-partnership-ops` | `ECC/skills/creator-brand-partnership-ops` | Organize transparent creator-brand collaborations with briefs, deliverables, approvals, disclosure planning, usage rights, and campaign closeout. |
| `android-clean-architecture` | `ECC/skills/android-clean-architecture` | Clean Architecture patterns for Android and Kotlin Multiplatform projects — module structure, dependency rules, UseCases, Repositories, and data layer patterns. |
| `api-connector-builder` | `ECC/skills/api-connector-builder` | Build a new API connector or provider by matching the target repo's existing integration pattern exactly. |
| `architecture-decision-records` | `ECC/skills/architecture-decision-records` | Capture architectural decisions as numbered ADR markdown files in docs/adr/ with context, alternatives considered, consequences, and an index README. |
| `article-writing` | `ECC/skills/article-writing` | Write articles, guides, blog posts, tutorials, newsletter issues, and other long-form content in a distinctive voice derived from supplied examples or brand guidance. |
| `automation-audit-ops` | `ECC/skills/automation-audit-ops` | Evidence-first automation inventory and overlap audit workflow for A-to-Z Toolkit. Use when the user wants to know which jobs, hooks, connectors, MCP servers, or wrappers are live,… |
| `autonomous-agent-harness` | `ECC/skills/autonomous-agent-harness` | Transform Claude Code into a fully autonomous agent system with persistent memory, scheduled operations, computer use, and task queuing. |
| `autonomous-loops` | `ECC/skills/autonomous-loops` | Patterns and architectures for autonomous Claude Code loops — from simple sequential pipelines to RFC-driven multi-agent DAG systems. |
| `benchmark` | `ECC/skills/benchmark` | Measure performance baselines and detect regressions across browser Core Web Vitals (LCP, INP, CLS, page weight), API endpoint latency percentiles, and build/test… |
| `benchmark-methodology` | `ECC/skills/benchmark-methodology` | Score a scoped competitor set into comparable profile cards: nine weighted dimensions (positioning, voice, visual craft, offer packaging, evidence, enterprise-readiness,… |
| `benchmark-optimization-loop` | `ECC/skills/benchmark-optimization-loop` | Turn a user's improvement goal into a bounded benchmark-guided loop: define success and hard constraints, establish a baseline, test one-hypothesis variants, and promote… |
| `bengali-nlp` | `ECC/skills/bengali-nlp` | Bengali (Bangla) text processing patterns including Unicode normalization, script detection, tokenization, conjunct handling, and Bangla-specific NLP best practices for… |
| `blender-motion-state-inspection` | `ECC/skills/blender-motion-state-inspection` | Inspects Blender characters, rigs, poses, animation retargeting, ground contact, facing direction, or model-vs-motion alignment where screenshots alone are not enough. |
| `blueprint` | `ECC/skills/blueprint` | Turn a one-line objective into a step-by-step construction plan for multi-session, multi-agent engineering projects: one-PR-sized steps with self-contained context… |
| `brand-discovery` | `ECC/skills/brand-discovery` | Run a structured, resumable multi-session brand identity interview across 8 modules (purpose, positioning, audience, personality, voice, narrative, founder tension)… |
| `brand-voice` | `ECC/skills/brand-voice` | Build a source-derived writing style profile from real posts, essays, launch notes, docs, or site copy, then reuse that profile across content, outreach, and social… |
| `brownfield-retrospective` | `ECC/skills/brownfield-retrospective` | Run the A-to-Z Toolkit engineering process retroactively against an existing project slice. |
| `bun-runtime` | `ECC/skills/bun-runtime` | Bun as runtime, package manager, bundler, and test runner. When to choose Bun vs Node, migration notes, and Vercel support. |
| `canary-watch` | `ECC/skills/canary-watch` | Monitors and verifies deployed URLs after releases by checking HTTP endpoints, SSE streams, static assets, console errors, and performance regressions after deploys,… |
| `carrier-relationship-management` | `ECC/skills/carrier-relationship-management` | Manage truckload, LTL, and intermodal carrier portfolios: sourcing and FMCSA vetting, freight rate and fuel-surcharge negotiation, RFPs and routing guides, carrier… |
| `change-impact` | `ECC/skills/change-impact` | Perform evidence-backed impact analysis before changing code, data, interfaces, or governance documents, then compare the planned impact with the actual diff after… |
| `cisco-ios-patterns` | `ECC/skills/cisco-ios-patterns` | Cisco IOS and IOS-XE review patterns for show commands, config hierarchy, wildcard masks, ACL placement, interface hygiene, and safe change-window verification. |
| `ck` | `ECC/skills/ck` | Persistent per-project memory for Claude Code (Context Keeper) driven by deterministic Node.js /ck commands: init, save, resume, info, list, forget, and v1-to-v2… |
| `click-path-audit` | `ECC/skills/click-path-audit` | Trace every user-facing button/touchpoint through its full state change sequence to find bugs where functions individually work but cancel each other out, produce wrong… |
| `clickhouse-io` | `ECC/skills/clickhouse-io` | ClickHouse database patterns, query optimization, analytics, and data engineering best practices for high-performance analytical workloads. |
| `code-tour` | `ECC/skills/code-tour` | Create CodeTour `.tour` files — persona-targeted, step-by-step walkthroughs with real file and line anchors. |
| `codebase-onboarding` | `ECC/skills/codebase-onboarding` | Analyze an unfamiliar codebase and generate a structured onboarding guide with architecture map, key entry points, conventions, and a starter CLAUDE.md. |
| `codehealth-mcp` | `ECC/skills/codehealth-mcp` | Real-time structural Code Health via CodeScene MCP — review before edits, verify score deltas after changes, gate commits and PRs. |
| `coding-standards` | `ECC/skills/coding-standards` | Baseline cross-project coding conventions for naming, readability, immutability, and code-quality review. |
| `competitive-platform-analysis` | `ECC/skills/competitive-platform-analysis` | Use when scoping a competitive landscape — identifying, categorising, and score-filtering a competitor set before any benchmarking begins. |
| `competitive-report-structure` | `ECC/skills/competitive-report-structure` | Assemble scored competitor profile cards (from benchmark-methodology) into a decision-grade competitive report with landscape map, competitor tiers, benchmarking matrix,… |
| `compose-multiplatform-patterns` | `ECC/skills/compose-multiplatform-patterns` | Compose Multiplatform and Jetpack Compose patterns for KMP projects — state management, navigation, theming, performance, and platform-specific UI. |
| `config-gc` | `ECC/skills/config-gc` | Garbage collection for your Claude Code configuration. Periodically scans ~/.claude (skills, memory, hooks, permissions, MCP servers, caches) for redundant, stale,… |
| `config-health` | `ECC/skills/config-health` | Runtime configuration integrity monitoring for Claude Code. Detects config drift, rule staleness, and hook wiring gaps at startup, with an optional per-tool mode. |
| `configure-ecc` | `ECC/skills/configure-ecc` | Run the conversational A-to-Z Toolkit setup wizard inside the current harness: inventory the install, collect scope (user/project/local) and hook mode (off/minimal/standard/strict)… |
| `connections-optimizer` | `ECC/skills/connections-optimizer` | Reorganize the user's X and LinkedIn network with review-first pruning, add/follow recommendations, and channel-specific warm outreach drafted in the user's real voice. |
| `content-engine` | `ECC/skills/content-engine` | Create platform-native content systems for X, LinkedIn, TikTok, YouTube, newsletters, and repurposed multi-platform campaigns. |
| `content-hash-cache-pattern` | `ECC/skills/content-hash-cache-pattern` | Cache expensive file processing results using SHA-256 content hashes — path-independent, auto-invalidating, with service layer separation. |
| `context-and-decisions` | `ECC/skills/context-and-decisions` | Govern stable domain context with a narrowly scoped CONTEXT.md when needed, and route hard-to-reverse decisions to A-to-Z Toolkit's existing architecture-decision-records skill. |
| `context-budget` | `ECC/skills/context-budget` | Routes live context checks to the native Codex or Claude Code meter without scanning files, and performs a bounded static component audit only when explicitly requested. |
| `continuous-agent-loop` | `ECC/skills/continuous-agent-loop` | Patterns for continuous autonomous agent loops with quality gates, evals, and recovery controls. |
| `continuous-learning` | `ECC/skills/continuous-learning` | [DEPRECATED - use continuous-learning-v2] Legacy v1 stop-hook skill extractor. v2 is a strict superset with instinct-based, project-scoped, hook-reliable learning. |
| `continuous-learning-v2` | `ECC/skills/continuous-learning-v2` | Instinct-based learning system that observes sessions via hooks, creates atomic instincts with confidence scoring, and evolves them into skills/commands/agents. |
| `contract-first` | `ECC/skills/contract-first` | Coordinate frontend/backend or service-to-service work through one authoritative machine-checkable contract (OpenAPI, AsyncAPI, Protocol Buffers, or JSON Schema), with… |
| `conventional-commit-review` | `ECC/skills/conventional-commit-review` | Reviews staged changes and drafts a Conventional Commits-compliant commit message with the right type, scope, and length. |
| `cost-aware-llm-pipeline` | `ECC/skills/cost-aware-llm-pipeline` | Cost optimization patterns for LLM API usage — model routing by task complexity, budget tracking, retry logic, and prompt caching. |
| `cost-tracking` | `ECC/skills/cost-tracking` | Track and report Claude Code token usage, spending, and budgets from the local A-to-Z Toolkit cost-tracker metrics log. |
| `council` | `ECC/skills/council` | Convene a four-voice council for ambiguous decisions, tradeoffs, and go/no-go calls. |
| `council-multi-model` | `ECC/skills/council-multi-model` | Add one optional external Codex critique after the existing council has produced a decision draft. |
| `counterparty-channel-discipline` | `ECC/skills/counterparty-channel-discipline` | Per-channel strict prompts, mention gating, silent observation, and a communication autonomy policy for agents that sit in shared channels with external counterparties. |
| `cpp-coding-standards` | `ECC/skills/cpp-coding-standards` | C++ coding standards based on the C++ Core Guidelines (isocpp.github.io). |
| `cpp-testing` | `ECC/skills/cpp-testing` | Use only when writing/updating/fixing C++ tests, configuring GoogleTest/CTest, diagnosing failing or flaky tests, or adding coverage/sanitizers. |
| `crosspost` | `ECC/skills/crosspost` | Multi-platform content distribution across X, LinkedIn, Threads, and Bluesky. Adapts content per platform using content-engine patterns. |
| `csharp-testing` | `ECC/skills/csharp-testing` | C# and .NET testing patterns with xUnit, FluentAssertions, mocking, integration tests, and test organization best practices. |
| `customer-billing-ops` | `ECC/skills/customer-billing-ops` | Operate customer billing workflows such as subscriptions, refunds, churn triage, billing-portal recovery, and plan analysis using connected billing tools like Stripe. |
| `customs-trade-compliance` | `ECC/skills/customs-trade-compliance` | Codified customs and trade compliance expertise — HS/HTS tariff classification with GRI rules, commercial invoices and entry documentation, Incoterms 2020, FTA… |
| `dart-flutter-patterns` | `ECC/skills/dart-flutter-patterns` | Production-ready Dart and Flutter patterns covering null safety, immutable state with Freezed, async composition, widget architecture, state management (BLoC, Riverpod,… |
| `dashboard-builder` | `ECC/skills/dashboard-builder` | Build monitoring dashboards that answer real operator questions for Grafana, SigNoz, and similar platforms. |
| `data-scraper-agent` | `ECC/skills/data-scraper-agent` | Build a fully automated AI-powered data collection agent for any public source — job boards, prices, news, GitHub, sports, anything. |
| `data-throughput-accelerator` | `ECC/skills/data-throughput-accelerator` | Diagnose and accelerate large data movement — ingestion, backfill, export, ETL, warehouse loading, manifest catch-up, and table synchronization — by isolating the true… |
| `database-migrations` | `ECC/skills/database-migrations` | Safe, reversible database migration patterns: forward-only production changes, expand-contract zero-downtime renames, concurrent indexes, batched backfills, and per-tool… |
| `deep-research` | `ECC/skills/deep-research` | Produce cited research reports from multiple web sources using firecrawl and exa MCP tools — plan sub-questions, search and deep-read sources, then synthesize findings… |
| `deepseek-harness-setup` | `ECC/skills/deepseek-harness-setup` | Install and operate Everything Claude Code (A-to-Z Toolkit) on the DeepSeek Harness (DSH): native skill roots (~/.dsh/skills, .agents/skills), the… |
| `defi-amm-security` | `ECC/skills/defi-amm-security` | Security checklist for Solidity AMM contracts, liquidity pools, and swap flows. |
| `delivery-gate` | `ECC/skills/delivery-gate` | Stop hook that blocks Claude from finishing until quality checks pass. Detects rationalization patterns (surface text heuristics), stale learning logs (filesystem… |
| `dev-team` | `ECC/skills/dev-team` | Simulate a collaborative dev team session where multiple role-based personas (PM, Architect, Developer, QA) respond to the same problem together in one session. |
| `devfleet` | `ECC/skills/devfleet` | Orchestrate multi-agent coding tasks via Claude DevFleet — plan projects, dispatch parallel agents in isolated worktrees, monitor progress, and read structured reports. |
| `django-celery` | `ECC/skills/django-celery` | Django + Celery async task patterns — configuration, task design, beat scheduling, retries, canvas workflows, monitoring, and testing. |
| `django-patterns` | `ECC/skills/django-patterns` | Django architecture patterns, REST API design with DRF, ORM best practices, caching, signals, middleware, and production-grade Django apps. |
| `django-security` | `ECC/skills/django-security` | Django security best practices, authentication, authorization, CSRF protection, SQL injection prevention, XSS prevention, and secure deployment configurations. |
| `django-tdd` | `ECC/skills/django-tdd` | Django testing strategies with pytest-django, TDD methodology, factory_boy, mocking, coverage, and testing Django REST Framework APIs. |
| `django-verification` | `ECC/skills/django-verification` | Run the full Django verification loop — environment check, mypy/ruff/black linting, migration safety, pytest with coverage targets, pip-audit and bandit security scans,… |
| `dmux-workflows` | `ECC/skills/dmux-workflows` | Multi-agent orchestration using dmux (tmux pane manager for AI agents). Patterns for parallel agent workflows across Claude Code, Codex, OpenCode, and other harnesses. |
| `docker-patterns` | `ECC/skills/docker-patterns` | Docker and Docker Compose patterns for local development, hardened CLI installer harnesses, container security, networking, volumes, and multi-service orchestration. |
| `docs-governance` | `ECC/skills/docs-governance` | Route broad documentation-governance requests to existing A-to-Z Toolkit skills and run an opt-in, read-only audit of mapped documentation roles, links, ADR indexes, and evidence… |
| `documentation-lookup` | `ECC/skills/documentation-lookup` | Use up-to-date library and framework docs via Context7 MCP instead of training data. |
| `dotnet-patterns` | `ECC/skills/dotnet-patterns` | Idiomatic C# and .NET patterns, conventions, dependency injection, async/await, and best practices for building robust, maintainable .NET applications. |
| `dynamic-workflow-mode` | `ECC/skills/dynamic-workflow-mode` | Design task-local harnesses, eval gates, and reusable skill extraction for Claude dynamic workflow mode and other adaptive agent harnesses. |
| `ecc-contribution-review` | `ECC/skills/ecc-contribution-review` | Prepare an A-to-Z Toolkit skill contribution for review by organizing repository, install-surface, cross-harness, validation, security, and commit observations into a local… |
| `ecc-guide` | `ECC/skills/ecc-guide` | Answer questions about A-to-Z Toolkit by reading the live repo surface — agents, skills, commands, hooks, rules, install profiles, and docs — instead of memory. |
| `ecc-recipes` | `ECC/skills/ecc-recipes` | Map a described workflow to the right A-to-Z Toolkit command group with run-order and stop condition, or browse all command-group recipe families read live from the commands… |
| `ecc-tools-cost-audit` | `ECC/skills/ecc-tools-cost-audit` | Evidence-first A-to-Z Toolkit Tools burn and billing audit workflow. Use when investigating runaway PR creation, quota bypass, premium-model leakage, duplicate jobs, or GitHub App… |
| `email-ops` | `ECC/skills/email-ops` | Evidence-first mailbox triage, drafting, send verification, and sent-mail-safe follow-up workflow for A-to-Z Toolkit. |
| `energy-procurement` | `ECC/skills/energy-procurement` | Procure electricity and natural gas for commercial and industrial facilities: tariff and rate-schedule optimization, demand-charge mitigation, supplier RFPs,… |
| `enterprise-agent-ops` | `ECC/skills/enterprise-agent-ops` | Operational controls for long-lived or cloud-hosted agent systems — runtime lifecycle (start, pause, stop, restart), observability (logs, metrics, traces),… |
| `error-handling` | `ECC/skills/error-handling` | Patterns for robust error handling across TypeScript, Python, and Go. Covers typed errors, error boundaries, retries, circuit breakers, and user-facing error messages. |
| `esign-field-placement` | `ECC/skills/esign-field-placement` | Deterministic method for placing signature, date, and text fields in a web e-signature composer through a browser automation session, using a fixed signature page,… |
| `eval-harness` | `ECC/skills/eval-harness` | Eval-driven development (EDD) framework for AI coding sessions — define capability and regression evals before coding, grade with code-based, model-based, rule, or human… |
| `evm-token-decimals` | `ECC/skills/evm-token-decimals` | Prevent silent decimal mismatch bugs across EVM chains. Covers runtime decimal lookup, chain-aware caching, bridged-token precision drift, and safe normalization for… |
| `exa-search` | `ECC/skills/exa-search` | Neural search via Exa MCP for web, code, and company research. Use when the user needs web search, code examples, company intel, people lookup, or AI-powered deep… |
| `fal-ai-media` | `ECC/skills/fal-ai-media` | Unified media generation via fal.ai MCP — image, video, and audio. Covers text-to-image (Nano Banana), text/image-to-video (Seedance, Kling, Veo 3), text-to-speech… |
| `fastapi-patterns` | `ECC/skills/fastapi-patterns` | FastAPI best practices covering project structure, Pydantic v2 schemas, dependency injection, async handlers, authentication, authorization, transactional service… |
| `finance-billing-ops` | `ECC/skills/finance-billing-ops` | Evidence-first revenue, pricing, refunds, team-billing, and billing-model truth workflow for A-to-Z Toolkit. |
| `flox-environments` | `ECC/skills/flox-environments` | Create reproducible, cross-platform (macOS/Linux) development environments with Flox, a declarative Nix-based environment manager. |
| `flutter-dart-code-review` | `ECC/skills/flutter-dart-code-review` | Library-agnostic Flutter/Dart code review checklist covering widget best practices, state management patterns (BLoC, Riverpod, Provider, GetX, MobX, Signals), Dart… |
| `foundation-models-on-device` | `ECC/skills/foundation-models-on-device` | Apple FoundationModels framework for on-device LLM — text generation, guided generation with @Generable, tool calling, and snapshot streaming in iOS 26+. |
| `fsharp-testing` | `ECC/skills/fsharp-testing` | F# testing patterns with xUnit, FsUnit, Unquote, FsCheck property-based testing, integration tests, and test organization best practices. |
| `gan-style-harness` | `ECC/skills/gan-style-harness` | GAN-inspired Generator-Evaluator agent harness for building high-quality applications autonomously. Based on Anthropic's March 2026 harness design paper. |
| `gateguard` | `ECC/skills/gateguard` | PreToolUse fact-forcing gate that denies the first Edit/Write/Bash (including MultiEdit and NotebookEdit) attempt until the agent presents concrete facts (importers,… |
| `generating-python-installer` | `ECC/skills/generating-python-installer` | Commercial-grade Python installer expert for Windows: Nuitka extreme compilation, dist slimming, DLL footprint analysis, and Inno Setup packaging to ship the smallest,… |
| `git-workflow` | `ECC/skills/git-workflow` | Git workflow patterns including branching strategies, commit conventions, keeping history clean and readable, tidying local commits before merging, merge vs rebase,… |
| `github-ops` | `ECC/skills/github-ops` | GitHub repository operations, automation, and management. Issue triage, PR management, CI/CD operations, release management, and security monitoring using the gh CLI. |
| `godot-patterns` | `ECC/skills/godot-patterns` | Idiomatic Godot 4 GDScript patterns - static typing, scene and node design, signals, resources, autoloads, input, and lifecycle safety. |
| `godot-testing` | `ECC/skills/godot-testing` | Testing Godot 4 GDScript projects - a zero-dependency headless check scene, gdUnit4 and GUT suites, scene-runner tests, signal assertions, and CI commands. |
| `golang-patterns` | `ECC/skills/golang-patterns` | Idiomatic Go patterns, best practices, and conventions for building robust, efficient, and maintainable Go applications. |
| `golang-testing` | `ECC/skills/golang-testing` | Go testing patterns including table-driven tests, subtests, benchmarks, fuzzing, and test coverage. Follows TDD methodology with idiomatic Go practices. |
| `google-workspace-ops` | `ECC/skills/google-workspace-ops` | Operate across Google Drive, Docs, Sheets, and Slides as one workflow surface for plans, trackers, decks, and shared documents. |
| `growth-log` | `ECC/skills/growth-log` | Write growth log entries that extract reusable patterns from completed work — root cause, transferable rule, and a recognizable signal — instead of diary-style event… |
| `healthcare-cdss-patterns` | `ECC/skills/healthcare-cdss-patterns` | Clinical Decision Support System (CDSS) development patterns. Drug interaction checking, dose validation, clinical scoring (NEWS2, qSOFA), alert severity classification,… |
| `healthcare-emr-patterns` | `ECC/skills/healthcare-emr-patterns` | EMR/EHR development patterns for healthcare applications. Clinical safety, encounter workflows, prescription generation, clinical decision support integration, and… |
| `healthcare-eval-harness` | `ECC/skills/healthcare-eval-harness` | Patient safety evaluation harness for healthcare application deployments. |
| `healthcare-phi-compliance` | `ECC/skills/healthcare-phi-compliance` | Protected Health Information (PHI) and PII compliance patterns for healthcare applications: data classification, row-level access control, tamper-proof audit trails,… |
| `hermes-imports` | `ECC/skills/hermes-imports` | Convert local Hermes operator workflows into sanitized A-to-Z Toolkit skills and release-pack artifacts. |
| `hexagonal-architecture` | `ECC/skills/hexagonal-architecture` | Design, implement, and refactor Ports & Adapters systems with clear domain boundaries, dependency inversion, and testable use-case orchestration across TypeScript, Java,… |
| `hipaa-compliance` | `ECC/skills/hipaa-compliance` | HIPAA-specific entrypoint for healthcare privacy and security work. Use when a task is explicitly framed around HIPAA, PHI handling, covered entities, BAAs, breach… |
| `homelab-network-readiness` | `ECC/skills/homelab-network-readiness` | Readiness checklist for homelab VLAN segmentation, local DNS filtering (Pi-hole, AdGuard Home), and WireGuard-style remote access. |
| `homelab-network-setup` | `ECC/skills/homelab-network-setup` | Practical home and homelab network planning for gateways, switches, access points, IP ranges, DHCP reservations, DNS, cabling, and common beginner mistakes. |
| `homelab-pihole-dns` | `ECC/skills/homelab-pihole-dns` | Pi-hole installation, blocklist management, DNS-over-HTTPS setup, DHCP integration, local DNS records, and troubleshooting broken DNS resolution on a home network. |
| `homelab-vlan-segmentation` | `ECC/skills/homelab-vlan-segmentation` | Segmenting home networks into VLANs for IoT, guest, trusted, and server traffic using UniFi, pfSense/OPNsense, and MikroTik — including switch trunk config, firewall… |
| `homelab-wireguard-vpn` | `ECC/skills/homelab-wireguard-vpn` | WireGuard VPN server setup, peer configuration, key generation, split tunneling vs full tunnel routing, and remote access to a home network from mobile and laptop… |
| `hookify-rules` | `ECC/skills/hookify-rules` | Create and configure hookify rules — markdown files with YAML frontmatter that match bash, file, prompt, or stop events by regex or conditions and show warn/block… |
| `inherit-legacy-style` | `ECC/skills/inherit-legacy-style` | Prevent AI style drift on legacy projects by scanning the codebase for implicit conventions, resolving conflicts with the operator one at a time, and writing an… |
| `intent-driven-development` | `ECC/skills/intent-driven-development` | Turn ambiguous or high-impact product and engineering changes into scoped, verifiable acceptance criteria before or alongside implementation. |
| `inventory-demand-planning` | `ECC/skills/inventory-demand-planning` | Codified demand planning expertise for multi-location retailers: demand forecasting method selection, ABC/XYZ segmentation, safety stock and reorder-point optimization,… |
| `investor-materials` | `ECC/skills/investor-materials` | Create and update pitch decks, one-pagers, investor memos, accelerator applications, financial models, and fundraising materials. |
| `investor-outreach` | `ECC/skills/investor-outreach` | Draft cold emails, warm intro blurbs, follow-ups, update emails, and investor communications for fundraising. |
| `ios-icon-gen` | `ECC/skills/ios-icon-gen` | Generate iOS app icons as PNG imagesets for Xcode asset catalogs from SF Symbols (5000+ Apple-native) or Iconify API (275k+ open source icons from 200+ collections). |
| `issue-review` | `ECC/skills/issue-review` | Review a GitHub issue the way /code-review reviews a PR. Fetches the issue with the gh CLI, checks the report against the current codebase, searches for duplicates and… |
| `iterative-retrieval` | `ECC/skills/iterative-retrieval` | Pattern for progressively refining context retrieval to solve the subagent context problem. |
| `ito-baskets` | `ECC/skills/ito-baskets` | Read-only Itô basket and prediction-market data skill. Index the live basket catalog, compare a basket against user-supplied research or a watchlist, build a… |
| `ito-compute` | `ECC/skills/ito-compute` | Query live GPU inventory, submit an authenticated Itô fixed-rate RFQ, inspect RFQ or procurement status, revoke device credentials, and run explicitly gated node… |
| `ito-inference` | `ECC/skills/ito-inference` | Inspect the availability of model serving on a completed Itô compute booking and, when the canonical backend becomes available, hand off an explicitly confirmed serving… |
| `ito-training` | `ECC/skills/ito-training` | Inspect the availability of ML training on a completed Itô compute booking and, when the canonical backend becomes available, hand off an explicitly confirmed training… |
| `java-coding-standards` | `ECC/skills/java-coding-standards` | Java coding standards for Spring Boot and Quarkus services: naming, immutability, Optional usage, streams, exceptions, generics, CDI, reactive patterns, and project… |
| `jira-integration` | `ECC/skills/jira-integration` | Retrieves Jira tickets, analyzes requirements, updates ticket status, adds comments, or transitions issues via MCP or direct REST API patterns. |
| `jpa-patterns` | `ECC/skills/jpa-patterns` | JPA/Hibernate patterns for entity design, relationships, query optimization, transactions, auditing, indexing, pagination, and pooling in Spring Boot. |
| `knowledge-ops` | `ECC/skills/knowledge-ops` | Knowledge base management, ingestion, sync, and retrieval across multiple storage layers (local files, MCP memory, vector stores, Git repos). |
| `kotlin-coroutines-flows` | `ECC/skills/kotlin-coroutines-flows` | Kotlin Coroutines and Flow patterns for Android and KMP — structured concurrency, Flow operators, StateFlow, error handling, and testing. |
| `kotlin-exposed-patterns` | `ECC/skills/kotlin-exposed-patterns` | JetBrains Exposed ORM patterns including DSL queries, DAO pattern, transactions, HikariCP connection pooling, Flyway migrations, and repository pattern. |
| `kotlin-ktor-patterns` | `ECC/skills/kotlin-ktor-patterns` | Ktor server patterns including routing DSL, plugins, authentication, Koin DI, kotlinx.serialization, WebSockets, and testApplication testing. |
| `kotlin-patterns` | `ECC/skills/kotlin-patterns` | Idiomatic Kotlin patterns, best practices, and conventions for building robust, efficient, and maintainable Kotlin applications with coroutines, null safety, and DSL… |
| `kotlin-testing` | `ECC/skills/kotlin-testing` | Kotlin testing patterns with Kotest, MockK, coroutine testing, property-based testing, and Kover coverage. Follows TDD methodology with idiomatic Kotlin practices. |
| `kubernetes-patterns` | `ECC/skills/kubernetes-patterns` | Kubernetes workload patterns, resource management, RBAC, probes, autoscaling, ConfigMap/Secret handling, and kubectl debugging for production-grade deployments. |
| `laravel-patterns` | `ECC/skills/laravel-patterns` | Laravel architecture patterns, routing/controllers, Eloquent ORM, service layers, queues, events, caching, and API resources for production apps. |
| `laravel-plugin-discovery` | `ECC/skills/laravel-plugin-discovery` | Discover and evaluate Laravel packages via LaraPlugins.io MCP. Use when the user wants to find plugins, check package health, or assess Laravel/PHP compatibility. |
| `laravel-security` | `ECC/skills/laravel-security` | Laravel security best practices — authentication, authorization, Eloquent safety, CSRF, XSS prevention, API security, and secure deployment configurations. |
| `laravel-tdd` | `ECC/skills/laravel-tdd` | Laravel testing strategies with PHPUnit, Pest, model factories, HTTP tests, Sanctum authentication testing, mocking, and coverage. |
| `laravel-verification` | `ECC/skills/laravel-verification` | Verification loop for Laravel projects: env checks, linting, static analysis, tests with coverage, security scans, and deployment readiness. |
| `latency-critical-systems` | `ECC/skills/latency-critical-systems` | Optimize and verify latency-sensitive systems — realtime dashboards, market data feeds, streaming agents, execution gateways, queues, and caches — by tracking… |
| `lead-intelligence` | `ECC/skills/lead-intelligence` | AI-native lead intelligence and outreach pipeline. Replaces Apollo, Clay, and ZoomInfo with agent-powered signal scoring, mutual ranking, warm path discovery,… |
| `leanrea` | `ECC/skills/leanrea` | Reverse engineers shipped software with bounded local CLI inspection. Covers PE headers, Electron archives, custom binary formats, SQLite databases, and JavaScript… |
| `liquid-glass-design` | `ECC/skills/liquid-glass-design` | iOS 26 Liquid Glass design system — dynamic glass material with blur, reflection, and interactive morphing for SwiftUI, UIKit, and WidgetKit. |
| `living-docs-governance` | `ECC/skills/living-docs-governance` | Keep a long-lived project's documentation from rotting by assigning existing project docs clear constitution, map, status, and history roles, then wiring the active… |
| `llm-trading-agent-security` | `ECC/skills/llm-trading-agent-security` | Security patterns for autonomous trading agents with wallet or transaction authority. |
| `logistics-exception-management` | `ECC/skills/logistics-exception-management` | Codified freight-exception handling expertise for shipment delays, damages, losses, shortages, and carrier disputes, with escalation protocols, carrier-specific… |
| `loop-design-check` | `ECC/skills/loop-design-check` | Design a goal-oriented agent loop or review one for failure modes: spinning, Goodhart-gaming the verifier, or running a wrong answer to completion. |
| `mailtrap-email-integration` | `ECC/skills/mailtrap-email-integration` | Guides agents through integrating transactional email sending via Mailtrap's Email API, including sandbox testing, domain verification, and API authentication. |
| `manim-video` | `ECC/skills/manim-video` | Build reusable Manim explainers for technical concepts, graphs, system diagrams, and product walkthroughs, then hand off to the wider A-to-Z Toolkit video stack if needed. |
| `market-research` | `ECC/skills/market-research` | Conduct market research, competitive analysis, investor due diligence, and industry intelligence with source attribution and decision-oriented summaries. |
| `marketing-campaign` | `ECC/skills/marketing-campaign` | End-to-end marketing campaign planning and execution. Covers audience research, positioning, campaign angle definition, landing page copy, email sequences, social posts,… |
| `master-agreement-generator` | `ECC/skills/master-agreement-generator` | Generate review drafts of counterparty master agreements from one template plus a JSON spec, with role-selected clauses and a Schedule A workflow limited to the executed… |
| `mcp-dependency-review` | `ECC/skills/mcp-dependency-review` | Statically review MCP configuration for mutable package references before approval or CI, without executing discovered MCP servers. |
| `mcp-server-patterns` | `ECC/skills/mcp-server-patterns` | Build MCP servers with Node/TypeScript SDK — tools, resources, prompts, Zod validation, stdio vs Streamable HTTP. Use Context7 or official MCP docs for latest API. |
| `messages-ops` | `ECC/skills/messages-ops` | Evidence-first live messaging workflow for A-to-Z Toolkit. Use when the user wants to read texts or DMs, recover a recent one-time code, inspect a thread before replying, or prove… |
| `ml-adoption-playbook` | `ECC/skills/ml-adoption-playbook` | End-to-end methodology for AI agents and software engineers to add machine learning algorithms to existing non-ML codebases. |
| `mle-workflow` | `ECC/skills/mle-workflow` | Production machine-learning engineering workflow for data contracts, reproducible training, model evaluation, deployment, monitoring, and rollback. |
| `module-governance` | `ECC/skills/module-governance` | Establish or maintain a business module's local agent instructions, domain-context links, and interface ownership when implementing a new module or changing its… |
| `module-regression` | `ECC/skills/module-regression` | Govern cross-module regression in large repositories with a REGRESSION.md ledger that records each module's downstream consumers and executable acceptance command. |
| `motion-advanced` | `ECC/skills/motion-advanced` | Advanced motion patterns for React / Next.js — drag & drop, gestures, text animations, SVG path drawing, custom hooks, imperative sequences (useAnimate), loaders, and… |
| `motion-foundations` | `ECC/skills/motion-foundations` | Motion tokens, spring presets, performance rules, device adaptation, accessibility enforcement, and SSR safety for React / Next.js using motion/react. |
| `motion-patterns` | `ECC/skills/motion-patterns` | Production-ready animation patterns for React / Next.js — button, modal, toast, stagger, page transitions, exit animations, scroll, and layout — built on… |
| `mybatis-patterns` | `ECC/skills/mybatis-patterns` | MyBatis and MyBatis-Spring patterns for mapper design, XML and annotation SQL, result mapping, dynamic SQL safety, transactions, batching, pagination, and query… |
| `mysql-patterns` | `ECC/skills/mysql-patterns` | MySQL and MariaDB schema, query, indexing, transaction, replication, and connection-pool patterns for production backends. |
| `nanoclaw-repl` | `ECC/skills/nanoclaw-repl` | Operate and extend NanoClaw, A-to-Z Toolkit's zero-dependency session-aware REPL, with persistent markdown-backed sessions and slash commands for model switching, skill loading,… |
| `nasiko-control-plane` | `ECC/skills/nasiko-control-plane` | Manage the experimental Nasiko CLI lifecycle through A-to-Z Toolkit — read-only status checks, consent-gated install of the pinned qualified version with dry-run preview, and… |
| `nestjs-patterns` | `ECC/skills/nestjs-patterns` | NestJS architecture patterns for modules, controllers, providers, DTO validation, guards, interceptors, config, and production-grade TypeScript backends. |
| `netmiko-ssh-automation` | `ECC/skills/netmiko-ssh-automation` | Safe Python Netmiko patterns for read-only collection, bounded batch SSH, TextFSM parsing, guarded config changes, timeouts, and network automation error handling. |
| `network-bgp-diagnostics` | `ECC/skills/network-bgp-diagnostics` | Diagnostics-only BGP troubleshooting patterns for neighbor state, route exchange, prefix policy, AS path inspection, and safe evidence collection. |
| `network-config-validation` | `ECC/skills/network-config-validation` | Pre-deployment checks for router and switch configuration, including dangerous commands, duplicate addresses, subnet overlaps, stale references, management-plane risk,… |
| `network-interface-health` | `ECC/skills/network-interface-health` | Diagnose interface errors, drops, CRCs, duplex mismatches, flapping, speed negotiation issues, and counter trends on routers, switches, and Linux hosts. |
| `nodejs-keccak256` | `ECC/skills/nodejs-keccak256` | Prevent Ethereum hashing bugs in JavaScript and TypeScript. Node's sha3-256 is NIST SHA3, not Ethereum Keccak-256, and silently breaks selectors, signatures, storage… |
| `nutrient-document-processing` | `ECC/skills/nutrient-document-processing` | Process, convert, OCR, extract, redact, sign, and fill documents using the Nutrient DWS API. Works with PDFs, DOCX, XLSX, PPTX, HTML, and images. |
| `openclaw-persona-forge` | `ECC/skills/openclaw-persona-forge` | 为 OpenClaw AI Agent 锻造完整的龙虾灵魂方案。根据用户偏好或随机抽卡， 输出身份定位、灵魂描述(SOUL.md)、角色化底线规则、名字和头像生图提示词。 如当前环境提供已审核的生图 skill，可自动生成统一风格头像图片。 当用户需要创建、设计或定制 OpenClaw 龙虾灵魂时使用。 不适用于：微调已有… |
| `opensource-pipeline` | `ECC/skills/opensource-pipeline` | Open-source pipeline: fork, sanitize, and package private projects for safe public release. Chains 3 agents (forker, sanitizer, packager). |
| `operator-approval-loop` | `ECC/skills/operator-approval-loop` | Operator approval contract with internal filing notices for agent-drafted outbound messages, hashed drafts, epoch-keyed decisions, durable delivery claims and receipts,… |
| `orch-add-feature` | `ECC/skills/orch-add-feature` | Orchestrate building a brand-new feature end to end — research, plan, TDD implementation, review, and gated commit — by delegating each phase to the matching A-to-Z Toolkit agent. |
| `orch-build-mvp` | `ECC/skills/orch-build-mvp` | Orchestrate bootstrapping a working MVP from a design or spec document — ingest the SDD/PRD, plan thin vertical slices, scaffold the first end-to-end slice, then drive a… |
| `orch-change-feature` | `ECC/skills/orch-change-feature` | Orchestrate altering an existing, working feature to new desired behavior — update its tests to the new spec, change the implementation to match, review, and gated… |
| `orch-fix-defect` | `ECC/skills/orch-fix-defect` | Orchestrate fixing a bug — reproduce it as a failing regression test, fix to green, review, and gated commit — by delegating each phase to the matching A-to-Z Toolkit agent. |
| `orch-pipeline` | `ECC/skills/orch-pipeline` | Shared orchestration engine behind the orch-* skill family — the gated Research-Plan-TDD-Review-Commit pipeline, size classifier, agent and command map, and two human… |
| `orch-refine-code` | `ECC/skills/orch-refine-code` | Orchestrate a behavior-preserving refactor — confirm tests are green, restructure without changing behavior, keep tests green, review, and gated commit. |
| `osint-investigation` | `ECC/skills/osint-investigation` | Sparse-clue OSINT investigation methodology for extracting overlooked leads, connecting fragmented evidence, and testing explanations across sources. |
| `parallel-execution-optimizer` | `ECC/skills/parallel-execution-optimizer` | Speed up a task by turning it into a dependency graph of parallel lanes with a lane matrix, batched reads and checks, write surfaces isolated by file, worktree, branch,… |
| `perl-patterns` | `ECC/skills/perl-patterns` | Modern Perl 5.36+ idioms, best practices, and conventions for building robust, maintainable Perl applications. Use when writing or reviewing modern Perl 5.36+ code. |
| `perl-security` | `ECC/skills/perl-security` | Comprehensive Perl security covering taint mode, input validation, safe process execution, DBI parameterized queries, web security (XSS/SQLi/CSRF), and perlcritic… |
| `perl-testing` | `ECC/skills/perl-testing` | Perl testing patterns using Test2::V0, Test::More, prove runner, mocking, coverage with Devel::Cover, and TDD methodology. |
| `plan-canvas` | `ECC/skills/plan-canvas` | Open plans and HTML artifacts in a local browser canvas where the human annotates elements, chats, and approves or requests changes without leaving the page. |
| `plan-orchestrate` | `ECC/skills/plan-orchestrate` | Read a plan document, decompose it into steps, classify each step, and emit the ready-to-paste A-to-Z Toolkit slash command for that step, carrying the step identifier and scope in… |
| `plankton-code-quality` | `ECC/skills/plankton-code-quality` | Write-time code quality enforcement using Plankton — auto-formatting, linting, and Claude-powered fixes on every file edit via hooks. |
| `platform-factory` | `ECC/skills/platform-factory` | Build deterministic OCI images, SBOM/provenance evidence and hardened container or microVM runs from a compiled executable with the Platform Factory (pf) CLI, and keep… |
| `postgres-patterns` | `ECC/skills/postgres-patterns` | PostgreSQL database patterns for query optimization, schema design, indexing, and security. Based on Supabase best practices. |
| `prediction-market-oracle-research` | `ECC/skills/prediction-market-oracle-research` | Research prediction markets as data sources or oracle signals for products, agents, dashboards, and corporate decision intelligence. |
| `prediction-market-risk-review` | `ECC/skills/prediction-market-risk-review` | Review prediction-market, basket, oracle, and trading-agent workflows for compliance, safety, data-quality, privacy, and execution risk. |
| `prisma-patterns` | `ECC/skills/prisma-patterns` | Prisma ORM patterns for TypeScript backends — schema design, query optimization, transactions, pagination, and critical traps like updateMany returning count not… |
| `product-capability` | `ECC/skills/product-capability` | Translate PRD intent, roadmap asks, or product discussions into an implementation-ready capability plan that exposes constraints, invariants, interfaces, and unresolved… |
| `product-lens` | `ECC/skills/product-lens` | Validate the why before building through four product diagnostics — a YC-style product diagnostic that produces PRODUCT-BRIEF.md with a go/no-go recommendation, a… |
| `production-audit` | `ECC/skills/production-audit` | Local-evidence production readiness audit for shipped apps, pre-launch reviews, post-merge checks, and "what breaks in prod?" questions without sending repo data to an… |
| `production-scheduling` | `ECC/skills/production-scheduling` | Codified expertise for production scheduling, job sequencing, line balancing, changeover optimization, and bottleneck resolution in discrete and batch manufacturing. |
| `project-flow-ops` | `ECC/skills/project-flow-ops` | Operate execution flow across GitHub and Linear by triaging issues and pull requests, linking active work, and keeping GitHub public-facing while Linear remains the… |
| `prompt-caching-strategy` | `ECC/skills/prompt-caching-strategy` | Optimize LLM prompt caching hit rate to reduce API costs and improve latency. |
| `prompt-optimizer` | `ECC/skills/prompt-optimizer` | Analyze draft prompts, detect intent and missing context, match A-to-Z Toolkit commands, skills, and agents, and output a ready-to-paste optimized prompt with diagnosis and… |
| `python-patterns` | `ECC/skills/python-patterns` | Pythonic idioms, PEP 8 standards, type hints, and best practices for building robust, efficient, and maintainable Python applications. |
| `python-testing` | `ECC/skills/python-testing` | Python testing strategies using pytest, TDD methodology, fixtures, mocking, parametrization, and coverage requirements. |
| `pytorch-patterns` | `ECC/skills/pytorch-patterns` | PyTorch deep learning patterns and best practices for building robust, efficient, and reproducible training pipelines, model architectures, and data loading. |
| `quality-nonconformance` | `ECC/skills/quality-nonconformance` | Quality control and non-conformance management for regulated manufacturing (FDA 21 CFR 820, IATF 16949, AS9100): NCR lifecycle and disposition,… |
| `quarkus-patterns` | `ECC/skills/quarkus-patterns` | Quarkus 3.x LTS architecture patterns with Camel for messaging, RESTful API design, CDI services, data access with Panache, and async processing. |
| `quarkus-security` | `ECC/skills/quarkus-security` | Quarkus security implementation patterns: JWT and OIDC authentication, @RolesAllowed RBAC and SecurityIdentity checks, Bean Validation and custom validators,… |
| `quarkus-tdd` | `ECC/skills/quarkus-tdd` | Test-driven development for Quarkus 3.x LTS using JUnit 5, Mockito, REST Assured, Camel testing, and JaCoCo. |
| `quarkus-verification` | `ECC/skills/quarkus-verification` | Verification loop for Quarkus projects: build, static analysis (Checkstyle, PMD, SpotBugs), tests with JaCoCo coverage, OWASP dependency and container security scans,… |
| `rails-patterns` | `ECC/skills/rails-patterns` | Ruby on Rails framework patterns for Rails 7.1+ and 8.x apps. Covers the directory contract, skinny controllers with service objects, form objects, query objects,… |
| `rails-security` | `ECC/skills/rails-security` | Ruby on Rails security practices for Rails 7.1+ and 8.x apps. Covers production configuration, authentication, authorization, strong parameters, SQL injection, XSS and… |
| `ralphinho-rfc-pipeline` | `ECC/skills/ralphinho-rfc-pipeline` | Split an RFC into a multi-agent execution DAG — decompose into work units with dependencies and acceptance tests, run research, plan, implement, test, and review per… |
| `react-native-patterns` | `ECC/skills/react-native-patterns` | React Native and Expo app patterns — Expo Router navigation, state separation (server/client/route/form), TanStack Query data fetching with Zod, performant lists,… |
| `recsys-pipeline-architect` | `ECC/skills/recsys-pipeline-architect` | Design composable recommendation, ranking, and feed pipelines using the six-stage Source→Hydrator→Filter→Scorer→Selector→SideEffect framework popularized by xAI's… |
| `recursive-decision-ledger` | `ECC/skills/recursive-decision-ledger` | Run repeated rollouts ("Prime Gauss" style recursive prompting) while keeping an append-only decision ledger of trials, marks, coherence checks, and promotion gates, so… |
| `redis-patterns` | `ECC/skills/redis-patterns` | Redis data structure patterns, caching strategies, distributed locks, rate limiting, pub/sub, and connection management for production applications. |
| `regex-vs-llm-structured-text` | `ECC/skills/regex-vs-llm-structured-text` | Decision framework for parsing structured text (quizzes, forms, invoices, receipts, tables) with a hybrid regex-first pipeline — regex extraction handles 95%+ cheaply, a… |
| `remotion-video-creation` | `ECC/skills/remotion-video-creation` | Best practices for Remotion - Video creation in React. 29 domain-specific rules covering 3D, animations, audio, captions, charts, transitions, and more. |
| `repo-scan` | `ECC/skills/repo-scan` | Bootstrap pointer that installs the external repo-scan skill from a pinned, reviewable commit. |
| `research-ops` | `ECC/skills/research-ops` | Evidence-first current-state research workflow for A-to-Z Toolkit. Use when the user wants fresh facts, comparisons, enrichment, or a recommendation built from current public… |
| `returns-reverse-logistics` | `ECC/skills/returns-reverse-logistics` | Codified expertise for returns authorization, receipt and inspection, disposition decisions, refund processing, fraud detection, and warranty claims management. |
| `roundhouse-x402` | `ECC/skills/roundhouse-x402` | Discover x402-paid services and ERC-8004 agent identity via Roundhouse (open catalog, paid SQL, MCP server, rh-x402 CLI), and optionally settle through Roundhouse's Base… |
| `rules-distill` | `ECC/skills/rules-distill` | Scan skills to extract cross-cutting principles and distill them into rules — append, revise, or create new rule files. |
| `rust-patterns` | `ECC/skills/rust-patterns` | Idiomatic Rust patterns, ownership, error handling, traits, concurrency, and best practices for building safe, performant applications. |
| `rust-testing` | `ECC/skills/rust-testing` | Rust testing patterns including unit tests, integration tests, async testing, property-based testing, mocking, and coverage. Follows TDD methodology. |
| `safety-guard` | `ECC/skills/safety-guard` | Guard against destructive operations with three modes: Careful intercepts dangerous commands (rm -rf, git push --force, DROP TABLE) for confirmation, Freeze locks writes… |
| `santa-method` | `ECC/skills/santa-method` | Multi-agent adversarial verification: two independent reviewers with the same rubric must both pass before output ships, with a fix-and-re-review convergence loop and… |
| `scientific-db-openalex-database` | `ECC/skills/scientific-db-openalex-database` | OpenAlex REST API workflows for cross-disciplinary literature search, DOI/PMID lookup, open-access links, citation counts, and reproducible search logs. |
| `scientific-db-pubmed-database` | `ECC/skills/scientific-db-pubmed-database` | Direct PubMed and NCBI E-utilities search workflows for biomedical literature, MeSH queries, PMID lookup, citation retrieval, and API-backed literature monitoring. |
| `scientific-db-uspto-database` | `ECC/skills/scientific-db-uspto-database` | USPTO patent and trademark data workflow for official record lookup, PatentSearch queries, TSDR checks, assignment data, and reproducible IP research logs. |
| `scientific-pkg-gget` | `ECC/skills/scientific-pkg-gget` | gget CLI and Python workflow for quick genomic database queries, sequence lookup, BLAST-style searches, enrichment checks, and reproducible bioinformatics evidence logs. |
| `scientific-thinking-literature-review` | `ECC/skills/scientific-thinking-literature-review` | Systematic literature-review workflow for academic, biomedical, technical, and scientific topics, including search planning, source screening, synthesis, citation… |
| `scientific-thinking-scholar-evaluation` | `ECC/skills/scientific-thinking-scholar-evaluation` | Structured scholarly-work evaluation for papers, proposals, literature reviews, methods sections, evidence quality, citation support, and research-writing feedback. |
| `search-first` | `ECC/skills/search-first` | Research-before-coding workflow: search npm/PyPI, MCP servers, skills, and GitHub for existing tools before writing custom code, then adopt, extend, or build. |
| `security-bounty-hunter` | `ECC/skills/security-bounty-hunter` | Hunt for exploitable, bounty-worthy security issues in repositories. Focuses on remotely reachable vulnerabilities that qualify for real reports instead of noisy… |
| `security-review` | `ECC/skills/security-review` | Security review checklist and patterns for adding authentication, handling user input, managing secrets, creating API endpoints, or implementing payment and sensitive… |
| `security-scan` | `ECC/skills/security-scan` | Scan your Claude Code configuration (.claude/ directory) for security vulnerabilities, misconfigurations, and injection risks using AgentShield. |
| `short-video-distribution` | `ECC/skills/short-video-distribution` | Ship a finished vertical video to TikTok, YouTube Shorts, and Instagram Reels. |
| `skill-comply` | `ECC/skills/skill-comply` | Visualize whether skills, rules, and agent definitions are actually followed — auto-generates scenarios at 3 prompt strictness levels, runs agents, classifies behavioral… |
| `skill-host-compat` | `ECC/skills/skill-host-compat` | Lint A-to-Z Toolkit skills for Codex/Cursor-safe frontmatter and Claude-only substitutions before a skill PR. |
| `skill-scout` | `ECC/skills/skill-scout` | Search existing local, marketplace, GitHub, and web skill sources before creating a new skill. |
| `skill-stocktake` | `ECC/skills/skill-stocktake` | Use when auditing Claude skills and commands for quality. Supports Quick Scan (changed skills only) and Full Stocktake modes with sequential subagent batch evaluation. |
| `social-graph-ranker` | `ECC/skills/social-graph-ranker` | Weighted social-graph ranking for warm intro discovery, bridge scoring, and network gap analysis across X and LinkedIn. |
| `social-publisher` | `ECC/skills/social-publisher` | Agent-driven scheduling and publishing of social media posts across 13 platforms via SocialClaw. |
| `springboot-patterns` | `ECC/skills/springboot-patterns` | Spring Boot architecture patterns, REST API design, layered services, data access, caching, async processing, and logging. Use for Java Spring Boot backend work. |
| `springboot-security` | `ECC/skills/springboot-security` | Spring Security best practices for authn/authz, validation, CSRF, secrets, headers, rate limiting, and dependency security in Java Spring Boot services. |
| `springboot-tdd` | `ECC/skills/springboot-tdd` | Test-driven development for Spring Boot using JUnit 5, Mockito, MockMvc, Testcontainers, and JaCoCo. Use when adding features, fixing bugs, or refactoring. |
| `springboot-verification` | `ECC/skills/springboot-verification` | Run the full Spring Boot verification loop — Maven or Gradle build, SpotBugs, PMD, and Checkstyle static analysis, unit and Testcontainers integration tests with JaCoCo… |
| `story-lifecycle` | `ECC/skills/story-lifecycle` | Manage a file-based epic → story → sprint development loop without requiring an external project management tool. |
| `strategic-compact` | `ECC/skills/strategic-compact` | Suggests manual context compaction at logical intervals to preserve context through task phases rather than arbitrary auto-compaction. |
| `swift-actor-persistence` | `ECC/skills/swift-actor-persistence` | Thread-safe data persistence in Swift using actors — in-memory cache with file-backed storage, eliminating data races by design. |
| `swift-concurrency-6-2` | `ECC/skills/swift-concurrency-6-2` | Swift 6.2 Approachable Concurrency — single-threaded by default, @concurrent for explicit background offloading, isolated conformances for main actor types. |
| `swift-protocol-di-testing` | `ECC/skills/swift-protocol-di-testing` | Protocol-based dependency injection for testable Swift code — mock file system, network, and external APIs using focused protocols and Swift Testing. |
| `swiftui-patterns` | `ECC/skills/swiftui-patterns` | SwiftUI architecture patterns, state management with @Observable, view composition, navigation, performance optimization, and modern iOS/macOS UI best practices. |
| `taste` | `ECC/skills/taste` | Creative-direction layer for music videos and short-form edits in the angelcore / cloud-trance / hyperpop family — a named-genre aesthetic vocabulary, mood + color +… |
| `taste-application` | `ECC/skills/taste-application` | Generate new video against a distilled style pack and cut it into a finished piece - plan takes from the reference's cut rhythm, generate on fal, grade with the pack's… |
| `taste-distillation` | `ECC/skills/taste-distillation` | Measure a set of reference videos into a reusable style pack - colour grade as a 3D LUT, cut rhythm as a shot-length distribution, hero stills, screen-blend overlay… |
| `tasteforge-video` | `ECC/skills/tasteforge-video` | Use for file-driven multimodal image, video, and 3D-asset discovery; taste interviews; distill or apply workflows; style-pack validation; editable EDL/FCPXML export;… |
| `tdd-workflow` | `ECC/skills/tdd-workflow` | Test-driven development workflow: write a failing test first, watch it fail, implement the smallest change to green, then refactor with 80%+ coverage across unit,… |
| `team-agent-orchestration` | `ECC/skills/team-agent-orchestration` | Run team-based orchestration for agent squads: work items with owners and scope, agent Kanban state, branch isolation, control pane visibility, and merge gates. |
| `team-builder` | `ECC/skills/team-builder` | Interactive picker that discovers available agent personas via the claude agents command and agents/ markdown globs, groups them into domains, has the user select up to… |
| `terminal-opener` | `ECC/skills/terminal-opener` | Open an executable and its argument array in a visible terminal window through a reusable, shell-free launch plan with dry-run, JSON, capability detection, detached… |
| `terminal-ops` | `ECC/skills/terminal-ops` | Evidence-first repo execution workflow for A-to-Z Toolkit. Use when the user wants a command run, a repo checked, a CI failure debugged, or a narrow fix pushed with exact proof of… |
| `terraform-patterns` | `ECC/skills/terraform-patterns` | Terraform and OpenTofu infrastructure-as-code patterns for project layout, remote state, modules, variables, secrets, safe plan/apply workflows, and CI. |
| `test-collaboration` | `ECC/skills/test-collaboration` | Inventory and govern a project's test assets. Connect requirements, business rules, risks, bugs, and cross-boundary contracts to stable TEST-IDs and executable evidence… |
| `tinystruct-patterns` | `ECC/skills/tinystruct-patterns` | Expert guidance for developing with the tinystruct Java framework. Use when working on the tinystruct codebase or any project built on tinystruct — including generating… |
| `token-budget-advisor` | `ECC/skills/token-budget-advisor` | Offer a choice of response depth (25%/50%/75%/100%) with token estimates before answering, then answer at that level. |
| `token-card` | `ECC/skills/token-card` | Render a token-usage stat card from local Claude Code, Codex, Gemini CLI, and OpenCode session logs and commit it into the repository as a file. |
| `typescript-patterns` | `ECC/skills/typescript-patterns` | TypeScript patterns for strict, type-safe, maintainable code in modern TypeScript and JavaScript applications. |
| `ui-canvas` | `ECC/skills/ui-canvas` | Preview a UI component mockup in a local browser canvas where the human directly edits it (move, resize, edit text, delete, restyle), switches mobile/desktop/custom… |
| `uncloud` | `ECC/skills/uncloud` | Use when managing an Uncloud cluster — deploying services, configuring Caddy ingress, adding static proxy routes for non-cluster devices, publishing ports, scaling,… |
| `unified-memory` | `ECC/skills/unified-memory` | Share durable, inspectable context and handoffs between Claude, Codex, Hermes, Cursor, OpenCode, and other agents through the local A-to-Z Toolkit Memory Vault. |
| `unified-notifications-ops` | `ECC/skills/unified-notifications-ops` | Operate notifications as one A-to-Z Toolkit-native workflow across GitHub, Linear, desktop alerts, hooks, and connected communication surfaces. |
| `verification-loop` | `ECC/skills/verification-loop` | Run a six-phase verification of a Claude Code session's work — build, type check, lint, tests with coverage, security grep, and diff review — then produce a PASS/FAIL… |
| `video-editing` | `ECC/skills/video-editing` | AI-assisted video editing workflows for cutting, structuring, and augmenting real footage. |
| `videodb` | `ECC/skills/videodb` | Ingest, index, search, edit, and monitor video and audio with the VideoDB Python SDK — upload from files, URLs, or RTSP feeds, build spoken and scene indexes with… |
| `visa-doc-translate` | `ECC/skills/visa-doc-translate` | Translate visa document images (bank deposit, employment, income, and retirement certificates; HEIC, PNG, or JPG) into English via OCR and produce a bilingual PDF… |
| `vue-patterns` | `ECC/skills/vue-patterns` | Vue.js 3 Composition API patterns, component architecture, reactivity best practices, Pinia state management, Vue Router navigation, and Nuxt SSR patterns. |
| `web-perimeter-owasp-2025-audit` | `ECC/skills/web-perimeter-owasp-2025-audit` | Passive, non-destructive web perimeter security auditing mapped to OWASP Top 10:2025 surface leads, CDN Unkeyed Header Web Cache Poisoning (X-Forwarded-Host), supply… |
| `windows-desktop-e2e` | `ECC/skills/windows-desktop-e2e` | E2E testing for Windows native desktop apps (WPF, WinForms, Win32/MFC, Qt) using pywinauto and Windows UI Automation. |
| `workspace-surface-audit` | `ECC/skills/workspace-surface-audit` | Audit the active repo, MCP servers, plugins, connectors, env surfaces, and harness setup, then recommend the highest-value A-to-Z Toolkit-native skills, hooks, agents, and operator… |
| `x-api` | `ECC/skills/x-api` | X/Twitter API integration for posting tweets, threads, reading timelines, search, and analytics. |
| `yoruba-localization-testing` | `ECC/skills/yoruba-localization-testing` | Test Yoruba (yo) and English bilingual interfaces for tone marks, underdots, Unicode normalization, translation fallback, and accessibility. |


## AI Agent Observability & Tracing

- **ai-agent-observability** — Design privacy-aware traces, metrics, dashboards, alerts, and validation plans for multi-step AI agent applications. See [SKILL.md](ECC/skills/ai-agent-observability/SKILL.md). OpenTelemetry GenAI conventions are evolving; verify the exact framework and convention version before implementation.
