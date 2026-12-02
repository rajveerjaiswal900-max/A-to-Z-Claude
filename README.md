<div align="center">
  <img src="assets/repository-banner.svg" alt="A-to-Z Claude — Universal AI skills and workflow library" width="100%">
  <p><strong>A universal, searchable AI skills and workflow library for creative, business, and technical projects.</strong></p>
  <p>561 skills · 77 agent definitions · 99 slash commands · 121 coding rules</p>
  <p>
    <a href="https://github.com/rajveerjaiswal900-max/A-to-Z-Claude/stargazers"><img src="https://img.shields.io/github/stars/rajveerjaiswal900-max/A-to-Z-Claude?style=for-the-badge&logo=github&label=STARS" alt="GitHub stars"></a>
    <a href="https://github.com/rajveerjaiswal900-max/A-to-Z-Claude/network/members"><img src="https://img.shields.io/github/forks/rajveerjaiswal900-max/A-to-Z-Claude?style=for-the-badge&logo=git&label=FORKS" alt="GitHub forks"></a>
    <a href="https://github.com/rajveerjaiswal900-max/A-to-Z-Claude/commits/main"><img src="https://img.shields.io/github/last-commit/rajveerjaiswal900-max/A-to-Z-Claude?style=for-the-badge&logo=github" alt="Last commit"></a>
    <img src="https://img.shields.io/badge/Universal-AI%20Toolkit-7C6CF2?style=for-the-badge" alt="Universal AI toolkit">
    <img src="https://img.shields.io/badge/Collection-561%20skills-16A085?style=for-the-badge" alt="561 skills">
  </p>
</div>

# A-to-Z Claude

**A curated, de-duplicated library of 561 AI skills and workflows, plus agents, slash commands, coding rules, hooks, and configuration examples.**

Created and maintained by **Rajveer Jaiswal** (@rajveerjaiswal900-max). A-to-Z Claude is his project, including its branding, design, catalogue, packaging, installation tooling, and documentation.

> **Creator notice:** A-to-Z Claude was created and is maintained by Rajveer Jaiswal (@rajveerjaiswal900-max). This is an independent project and is not an official Anthropic, OpenAI, Google, Microsoft, Cursor, Windsurf, or OpenCode product. See the [Creator & Distribution Notice](A-TO-Z-CLAUDE-DISTRIBUTION.md).

A-to-Z Claude is designed as a multi-agent AI toolkit. Compatibility is resource-specific: each skill may require a particular assistant, provider, connector, or application, so verify its documented requirements before use. The collection does not claim that every skill works in every AI model.

## What's included

| Collection | Count | Location |
|---|---:|---|
| Built-in / public skills | 9 | `skills_export/public/` |
| Example skills | 35 | `skills_export/examples/` |
| Plugin skills | 210 | `skills_export/plugins/` |
| Uploaded collection | 1 | `skills_export/uploaded/` |
| ECC skills | 306 | `skills_export/ECC/skills/` |
| **Total skills** | **561** | `skills_export/` |
| Agent definitions | 77 files | `skills_export/ECC/agents/` |
| Slash-command prompts | 99 files | `skills_export/ECC/commands/` |
| Coding rules / guidelines | 121 files | `skills_export/ECC/rules/` |

The ECC export also includes configuration, hooks, workflows, MCP configuration examples, schemas, manifests, contexts, documentation, and supporting scripts.

For the detailed catalogue and the original collection notes, see **[skills_export/README.md](skills_export/README.md)**.

## Browse the repository

| Folder / file | Purpose |
|---|---|
| `skills_export/public/` | General-purpose skills, including the MECE + OpenCode project-team skill |
| `skills_export/public/mece-opencode-project-team/` | A reusable skill for splitting projects into small OpenCode tasks and reviewing the results |
| `skills_export/examples/` | Example workflows and reference skills |
| `skills_export/plugins/` | Plugin-provided skills, grouped by source |
| `skills_export/uploaded/` | The uploaded Taste skill collection |
| `skills_export/ECC/skills/` | Specialist skills across engineering, AI, creative, business, and cross-functional workflows |
| `skills_export/ECC/agents/` | Specialist sub-agent definitions |
| `skills_export/ECC/commands/` | Slash-command prompt files |
| `skills_export/ECC/rules/` | Coding standards and project guidance |
| `skills_export/ECC/hooks/` | Hook examples and automation configuration |
| `skills_export/ECC/mcp-configs/` | MCP configuration examples |
| `skills_export/ECC/workflows/` | Workflow utilities and automation examples |
| `skills_export/DUPLICATES_REMOVED.tsv` | Record of byte-identical files removed during collection |
| `skills_export/IMAGES_REMOVED.txt` | List of raster images omitted from the export |

## Quick start

### 1. Get the repository

```bash
git clone https://github.com/rajveerjaiswal900-max/A-to-Z-Claude.git
cd A-to-Z-Claude
```

### 2. Install one skill in Claude Code

Start with one skill rather than copying the entire collection. For example, to install the public frontend-design skill for your user account:

```bash
mkdir -p ~/.claude/skills
cp -R skills_export/public/frontend-design ~/.claude/skills/frontend-design
```

The installed folder should contain `SKILL.md` at its top level. Restart Claude Code after adding the skill, then ask for the task it describes or refer to the skill by name.

### 3. Add ECC agents or commands selectively

Examples:

```bash
# One specialist agent
mkdir -p ~/.claude/agents
cp skills_export/ECC/agents/code-reviewer.md ~/.claude/agents/

# One slash command
mkdir -p ~/.claude/commands
cp skills_export/ECC/commands/build-fix.md ~/.claude/commands/
```

For more detailed guidance, see **[Installation guide](docs/INSTALLATION.md)**. To coordinate a project with OpenCode, read the **[MECE + OpenCode beginner guide](docs/MECE-OPENCODE-GUIDE.md)**.

### 4. Install across other AI coding agents

A-to-Z Claude includes a cross-platform installer for Claude Code, OpenAI Codex, Cursor, Gemini CLI, GitHub Copilot, Windsurf, and OpenCode. Preview first, then install:

    python scripts/install-skills.py --agent codex --scope user --dry-run
    python scripts/install-skills.py --agent codex --scope user

See the [multi-agent installation guide](docs/INSTALL-OTHER-AGENTS.md) for Windows, Termux, project-level installs, supported destinations, and source filters.

## Before installing a skill

- **Read its `SKILL.md` first.** Check what it does, when it activates, and whether it runs scripts or calls external tools.
- **Check dependencies.** Some skills require a connector, command-line utility, API access, or a particular application.
- **Review configuration carefully.** Merge MCP and settings examples deliberately; do not overwrite your existing configuration blindly.
- **Install selectively.** Start with a few relevant skills and add more only when needed.
- **Protect secrets.** Never commit API keys, access tokens, passwords, or private environment files.
- **Check compatibility.** Some folders under `plugins/` use a colon (`:`) in their names. Windows does not support colons in ordinary folder names; select a compatible folder or rename it carefully before extracting on Windows.

## Known collection notes

- The skills total is based on the collection index. The 518 translated `SKILL.md` copies inside `ECC/docs/` are documentation copies and are **not** counted as additional skills.
- Byte-identical duplicates were removed; the kept-file mapping is recorded in `DUPLICATES_REMOVED.tsv`.
- Some upstream PNG, JPG, GIF, WEBP, and ICO assets were omitted to reduce export size. Their paths are listed in `IMAGES_REMOVED.txt`; related text and scripts may still be present.
- This repository does not currently provide one blanket top-level license for every bundled source. Review the original project license and notices for the material you use.

## Documentation

- **[Creator and authorship](AUTHORS.md)**
- **[Citation metadata](CITATION.cff)**
- **[Detailed skill catalogue](skills_export/README.md)**
- **[Installation guide](docs/INSTALLATION.md)**
- **[Install in other AI agents](docs/INSTALL-OTHER-AGENTS.md)**
- **[Official distribution & safety notice](A-TO-Z-CLAUDE-DISTRIBUTION.md)**
- **[Collection notes and limitations](docs/COLLECTION-NOTES.md)**
- **[MECE + OpenCode beginner guide](docs/MECE-OPENCODE-GUIDE.md)**

## Contributions

Improvements to the catalogue, installation notes, and collection metadata are welcome. When proposing changes, preserve upstream attribution and licensing notices, avoid adding secrets, and explain the source of newly added material.

---

<div align="center">
  <sub>Organized for discovery. Install only what you need. Review before you run.</sub>
</div>
