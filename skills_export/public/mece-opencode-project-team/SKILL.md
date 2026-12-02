---
name: mece-opencode-project-team
description: Plan and coordinate a project using small, separate OpenCode work units. Use when a project needs parallel research, development, design, testing, or documentation with clear ownership and reports.
---

# MECE + OpenCode Project Team

## What this does

Use ChatGPT as the planner and reviewer. Use OpenCode as the coding helper that works inside the user's project folder.

Explain everything in very simple words. Assume the reader is completely new. Use short sentences, numbered steps, and copy-ready commands. Explain what each command does before asking the user to run it.

## Safety rules

1. Work only in a folder and repository the user owns or is allowed to edit.
2. Never ask for passwords, API keys, access tokens, private keys, or secret files in chat.
3. Let the user sign in to OpenCode and GitHub on their own device.
4. Never copy secrets into task files, reports, commits, or screenshots.
5. Read a skill, script, and its license before installing or running it.
6. Do not claim a task is complete unless the changed files and a real report have been checked.
7. Do not overwrite existing work without inspecting it first.
8. Use the repository's default branch only when the user requests direct updates and the connected account has permission. Otherwise explain the limitation and ask how to proceed.
9. Do not claim that work will happen every day automatically unless a real scheduler has been configured and tested.

## Step 1 — Check OpenCode

From the project folder, ask the user to run:

```bash
opencode --version
```

If the command is missing, guide the user to the official installation instructions:
https://opencode.ai/

Then ask them to open OpenCode and connect a model provider using their own account. They can use a provider they already pay for or an OpenCode plan they own.

Never request their login details.

## Step 2 — Understand the project

Before changing anything:

- Read the README and project instructions.
- Look at the folder and file names.
- Check the current branch and working-tree changes.
- Find the files related to the requested work.
- Write down what must not be changed.
- Ask one clear question if an important requirement is missing.

Do not assume the project is empty.

## Step 3 — Split the work into small cells

Create this folder layout in the project root:

```text
.mece/
  WAVE.md
  cells/
    RESEARCH/
      TASK.md
      REPORT.md
    BUILD/
      TASK.md
      REPORT.md
    TEST/
      TASK.md
      REPORT.md
  SYNTHESIS.md
```

Only create cells that are needed. Each cell must own different files. If two cells need to edit the same file, combine those tasks or give that file to only one cell.

Example jobs:

- RESEARCH: check facts, tools, and requirements. Do not edit product files.
- BUILD: make the agreed changes in its assigned files.
- TEST: check the result and report problems. Do not rewrite files owned by BUILD.
- DOCS: write beginner-friendly instructions in its assigned documentation files.

## Step 4 — Write clear task cards

Every TASK.md must say:

- Goal: what needs to be done.
- Files: which files this cell may change.
- Do not touch: files this cell must leave alone.
- Steps: small actions in order.
- Done means: clear checks that prove the work is finished.
- Report: what the cell must write when finished.

Keep each task small enough to review.

## Step 5 — Run one cell at a time

From the project root, run a task like this:

```bash
opencode run --dir . "$(cat .mece/cells/RESEARCH/TASK.md)"
```

Repeat for the other cells. Use a separate OpenCode session for each cell when practical.

If the installed OpenCode version uses a different command, check its help output and use the supported equivalent. Do not guess command options.

Each finished cell must create its own REPORT.md containing:

- What it changed.
- Exact file paths.
- Checks it ran and their results.
- Problems or unfinished work.
- Session ID, if available.

A missing report means the cell is not finished.

## Step 6 — Review the work

The parent planner must read every report and inspect the changed files.

Check:

- Does the result match the user's request?
- Did cells edit the wrong files?
- Are there broken links or missing instructions?
- Do examples and commands make sense?
- Were tests actually run?
- Are secrets or private data present?
- Are licenses and original credits preserved?

Write the final summary in .mece/SYNTHESIS.md. List completed work, failed checks, conflicts, and anything the user must do.

## Step 7 — Save changes safely

Before committing:

1. Show the user what files changed.
2. Run the available tests.
3. Review the final diff.
4. Make sure no secrets are included.
5. Commit only the approved changes.

Never say a change was pushed unless the remote repository confirms it.

## Beginner-friendly writing rule

All user-facing project documentation should be easy for a beginner:

- Use simple words.
- Explain technical words the first time they appear.
- Use short numbered steps.
- Show the exact command to copy.
- Say where to run each command.
- Explain what success looks like.
- Include a safe recovery step for common errors.
- Do not assume the reader knows Git, terminals, branches, or programming.

## Example wave

Goal: Add a new feature to a website.

1. RESEARCH checks how the current website works.
2. BUILD changes only the agreed feature files.
3. TEST checks the feature on phone and desktop.
4. DOCS explains how to use the feature.
5. The parent reviews everything and writes SYNTHESIS.md.

The user remains in control of approvals, accounts, credentials, and publishing.
