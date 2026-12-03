# Install A-to-Z Claude Skills in Other AI Agents

Created and maintained by **Rajveer Jaiswal** ([`@rajveerjaiswal900-max`](https://github.com/rajveerjaiswal900-max)).

A-to-Z Claude contains 559 indexed skill folders in the five collection roots. The installer copies complete portable Agent Skills directories, including supporting references, assets, and scripts, to the selected AI agent's skill directory. It does not convert the separate A-to-Z Toolkit agent definitions, slash commands, rules, hooks, or MCP configurations into each product's proprietary format.

## Quick start

1. Download or clone this repository.
2. Open a terminal in the extracted A-to-Z-Claude folder.
3. Preview an installation first:

    python scripts/install-skills.py --agent codex --scope user --dry-run

4. Install into the AI agent you use:

    # Claude Code
    python scripts/install-skills.py --agent claude-code --scope user

    # OpenAI Codex
    python scripts/install-skills.py --agent codex --scope user

    # Cursor
    python scripts/install-skills.py --agent cursor --scope user

    # Gemini CLI
    python scripts/install-skills.py --agent gemini-cli --scope user

    # GitHub Copilot
    python scripts/install-skills.py --agent github-copilot --scope user

    # Windsurf
    python scripts/install-skills.py --agent windsurf --scope user

    # OpenCode
    python scripts/install-skills.py --agent opencode --scope user

    # Shared skills directory for agents that support the Agent Skills convention
    python scripts/install-skills.py --agent universal --scope user

Use --agent all only when you deliberately want separate copies in every supported agent folder. The universal target is usually more space-efficient for tools that recognize the shared .agents/skills convention.

## Windows PowerShell

Install Python 3.9 or later, open PowerShell in the repository folder, then run:

    py -3 scripts\install-skills.py --agent codex --scope user --dry-run
    py -3 scripts\install-skills.py --agent codex --scope user

Replace codex with claude-code, cursor, gemini-cli, github-copilot, windsurf, or opencode to target another tool.

## Android / Termux

From Termux, install Python and Git, then clone and run the installer:

    pkg install python git
    git clone https://github.com/rajveerjaiswal900-max/A-to-Z-Claude.git
    cd A-to-Z-Claude
    python scripts/install-skills.py --agent claude-code --scope user --dry-run

This copies files to the selected destination. It does not install Claude Code or another AI app on Android. The target application must support the selected skill format and path.

## Project-level installation

To install skills only in the current project:

    python scripts/install-skills.py --agent codex --scope project

To target a different project folder:

    python scripts/install-skills.py --agent cursor --scope project --project-dir /path/to/your/project

## Select a source or individual skills

The default source is all five indexed collections: public, examples, plugins, uploaded, and A-to-Z Toolkit.

    # Engineering Toolkit skills only
    python scripts/install-skills.py --agent codex --source ecc

    # One skill
    python scripts/install-skills.py --agent cursor --skill frontend-design

    # More than one skill
    python scripts/install-skills.py --agent codex --skill frontend-design --skill pdf

Run python scripts/install-skills.py --list-agents to display supported paths.

## What the installer does

- Finds SKILL.md files only in the five indexed collection roots. It does not install translated documentation copies under A-to-Z Toolkit docs.
- Reads each skill's frontmatter name and converts it to a portable lowercase directory ID.
- Keeps the first copy when different source folders resolve to the same ID; duplicate IDs are reported and skipped rather than silently merged.
- Copies the complete skill directory, including supporting files and subdirectories.
- Skips an already-existing destination by default. Use --overwrite only when you intentionally want to replace existing copies.
- Writes an A-to-Z Claude distribution notice beside the destination skills folder, keeping it outside agent skill discovery; it also migrates the exact notice created by older installer versions.
- Does not execute skill scripts, install dependencies, configure MCP servers, or change agent permissions.

## Supported destinations

| Assistant | User-level destination | Project-level destination |
|---|---|---|
| Claude Code | ~/.claude/skills/ | .claude/skills/ |
| OpenAI Codex | ~/.agents/skills/ | .agents/skills/ |
| Cursor | ~/.cursor/skills/ | .cursor/skills/ |
| Gemini CLI | ~/.gemini/skills/ | .gemini/skills/ |
| GitHub Copilot | ~/.copilot/skills/ | .github/skills/ |
| Windsurf | ~/.codeium/windsurf/skills/ | .windsurf/skills/ |
| OpenCode | ~/.config/opencode/skills/ | .opencode/skills/ |
| Universal Agent Skills | ~/.agents/skills/ | .agents/skills/ |

Paths and feature availability vary by application version, operating system, and product surface. The installer copies to these configured locations; it cannot guarantee that every app version will discover every skill. Consult the product documentation if a skill does not appear.

## Security and attribution warning

Skills are instructions an AI agent may follow. A skill can include scripts, dependencies, external-service calls, or prompt-injection content. Inspect the complete skill folder before enabling it. The installer copies files only; it does not execute bundled scripts or audit whether a skill is safe.

A-to-Z Claude is the official distribution point for this repository's curated bundle, maintained by @rajveerjaiswal900-max. The repository maintainer manages its package, index, installer, branding, and documentation. Some bundled components originate from upstream projects and contributors; their existing authorship, attribution, and license terms remain applicable. This is not an official Anthropic, OpenAI, Google, Microsoft, Cursor, Windsurf, or OpenCode product.

## Product documentation

- Claude Agent Skills: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- OpenAI Codex skill locations and setup: https://learn.chatgpt.com/docs/build-skills
- OpenAI Codex CLI installation and reference: https://developers.openai.com/api/reference/cli
- OpenAI Agent Skills: https://developers.openai.com/api/docs/guides/tools-skills
- Cursor Skills: https://cursor.com/help/customization/skills
- Gemini CLI Skills: https://geminicli.com/docs/cli/using-agent-skills/
- GitHub Copilot Skills: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills
- OpenCode Skills: https://opencode.ai/docs/skills
- Windsurf: the installer uses the commonly documented user and workspace skill folders; verify the current Skills documentation in the Windsurf product site for the installed version.
