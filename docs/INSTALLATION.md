# Installation guide

Maintained by **Rajveer Jaiswal** ([`@rajveerjaiswal900-max`](https://github.com/rajveerjaiswal900-max)).

For the multi-agent installer, see [Install A-to-Z Claude Skills in Other AI Agents](INSTALL-OTHER-AGENTS.md). The guide below covers manual installation and selected Claude Code resources.

This guide covers selective installation. The collection is large; do not copy every folder into your Claude configuration.

## 1. Clone the repository

```bash
git clone https://github.com/rajveerjaiswal900-max/A-to-Z-Claude.git
cd A-to-Z-Claude
```

You can also download the repository ZIP from GitHub and extract it if you do not use Git.

## 2. Install a single skill in Claude Code

A skill folder should contain its `SKILL.md` file at the folder's top level.

Example using the public `frontend-design` skill:

```bash
mkdir -p ~/.claude/skills
cp -R skills_export/public/frontend-design ~/.claude/skills/frontend-design
```

Restart Claude Code after installation. Then request a task covered by the skill or refer to it by name.

To install an ECC skill instead, choose one folder under `skills_export/ECC/skills/` and copy that folder into `~/.claude/skills/`.

For example, install the new AI video storyboard planning skill with:

```bash
mkdir -p ~/.claude/skills
cp -R skills_export/ECC/skills/ai-video-storyboard ~/.claude/skills/ai-video-storyboard
```


To install the AI-assisted lesson design skill, copy its folder:

```bash
mkdir -p ~/.claude/skills
cp -R skills_export/ECC/skills/ai-assisted-lesson-design ~/.claude/skills/ai-assisted-lesson-design
```

Review the skill's privacy and educator-review safeguards before using it with any learning materials. Do not upload identifiable learner records to an AI service without institutional authorization.

To install the AI search performance analysis skill for reporting work:

```bash
mkdir -p ~/.claude/skills
cp -R skills_export/ECC/skills/ai-search-performance-analysis ~/.claude/skills/ai-search-performance-analysis
```

Use it with report exports you are authorized to access. It does not connect to Search Console or Bing automatically, and it must not invent missing metrics.

## AI media provenance workflow

To document an AI-assisted image, video, or audio asset's sources, edits, Content Credentials/C2PA validation status, rights review, and platform disclosure decision:

```bash
mkdir -p ~/.claude/skills
cp -R skills_export/ECC/skills/ai-media-provenance-workflow ~/.claude/skills/ai-media-provenance-workflow
```

The skill creates a review and handoff record; it does not certify factual truth, ownership, or legal clearance. Check current platform disclosure rules before publishing and do not upload confidential media to external validators without authorization.

## 3. Install one agent or slash command

Agent definitions and command prompts are separate from skills.

```bash
# Install one agent
mkdir -p ~/.claude/agents
cp skills_export/ECC/agents/code-reviewer.md ~/.claude/agents/

# Install one slash command
mkdir -p ~/.claude/commands
cp skills_export/ECC/commands/build-fix.md ~/.claude/commands/
```

Restart or reload the relevant Claude Code session if the new item is not detected.

## 4. Install a coding rule

Choose the rule that matches your stack or project:

```bash
mkdir -p ~/.claude/rules
cp skills_export/ECC/rules/common/coding-style.md ~/.claude/rules/
```

Review the rule first. Some rules are specific to a language, framework, or development setup.

## 5. Windows PowerShell example

Run these commands from the repository directory:

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse ".\skills_export\public\frontend-design" "$HOME\.claude\skills\frontend-design"
```

Some plugin folder names contain a colon (`:`), which is not supported in normal Windows folder names. Prefer compatible folders or rename a selected folder carefully before copying it.

## 6. Claude app / Skills upload

For Claude apps that support uploaded Skills, select one skill folder and follow the current import instructions in the Claude product. Keep the `SKILL.md` file at the top level of the selected skill folder or archive. The available import flow can vary by product and account.

## Safety and compatibility checklist

Before enabling a skill, agent, command, hook, or MCP configuration:

1. Read the complete `SKILL.md` or configuration file.
2. Inspect scripts before running them.
3. Check whether the item requires a connector, API, CLI tool, or external account.
4. Review MCP server commands and permissions before merging them into an existing configuration.
5. Back up your existing Claude configuration before changing it.
6. Never paste real API keys or access tokens into repository files.

This repository includes a resource collection and a file-copy installer. Copying a skill does not install its external dependencies or grant access to third-party services.

## Android / Termux note

The shell commands above are Linux-style file operations and can help you browse or organize the repository in Termux. They do not install Claude Code on Android or guarantee that a particular Claude product runs inside Termux. Use a supported Claude environment to load and run the selected resources.
