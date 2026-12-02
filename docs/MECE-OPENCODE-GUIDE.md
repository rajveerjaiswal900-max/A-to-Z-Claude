# MECE + OpenCode: A Beginner's Guide

This guide explains how to use OpenCode like a small project team.

## 1. What are these tools?

- **ChatGPT** helps make the plan and check the result.
- **OpenCode** is the helper that can work on files in your project folder.
- **A cell** is one small job given to one helper.
- **A report** is a note that says what the helper finished.
- **MECE** means splitting a big job into small jobs that do not repeat or clash.

Think of building a house. One person plans, one builds the walls, and another checks the work. They should not all try to build the same wall at the same time.

## 2. Install OpenCode

1. Open the official website: https://opencode.ai/
2. Follow its installation steps for your device.
3. Open your terminal.
4. Type this command:

```bash
opencode --version
```

If you see a version number, OpenCode is installed.

If you use Android, you may use Termux if your device and the current OpenCode installation method support it. Follow the official instructions. Do not paste passwords or secret keys into a chat.

## 3. Connect your own AI account

1. Start OpenCode.
2. Use its `/connect` command.
3. Choose a provider you have an account with.
4. Follow the sign-in steps shown by OpenCode.

Your account and keys belong to you. Never share them in a task file or report.

## 4. Prepare your project

Open the terminal inside your project folder. For example:

```bash
cd A-to-Z-Claude
```

Check that you are in the correct folder:

```bash
pwd
```

Look at the files:

```bash
ls
```

Read the project's README before changing anything.

## 5. Make small jobs

A project can have jobs such as:

- Research: find reliable information.
- Build: make the agreed changes.
- Test: check that the changes work.
- Write: explain how to use the result.

Give each job its own list of files. Two jobs should not edit the same file at the same time.

The example task folder is:

```text
.mece/
  WAVE.md
  cells/
    RESEARCH/TASK.md
    BUILD/TASK.md
    TEST/TASK.md
```

## 6. Ask OpenCode to do a job

From the main project folder, run:

```bash
opencode run --dir . "$(cat .mece/cells/RESEARCH/TASK.md)"
```

This sends the instructions inside TASK.md to OpenCode.

Do the same for the other task files. Check `opencode --help` if your installed version uses different options.

## 7. Check the result

A job is not finished just because the AI says it is finished.

Open its REPORT.md. Check which files changed and what tests passed. Then inspect the actual files.

Keep a final note in `.mece/SYNTHESIS.md` explaining:

- What is finished.
- What still needs work.
- What did not pass.
- What a person must do next.

## 8. Important safety rules

- Never share passwords, API keys, or access tokens.
- Do not run a script before understanding what it does.
- Keep a backup of important work.
- Check changes before committing them.
- Do not publish changes without the required approval.
- Keep original author credits and license notices.
- Do not promise daily updates unless a scheduler is actually set up.

## 9. Quick checklist

- [ ] OpenCode is installed.
- [ ] Your own AI provider is connected.
- [ ] You opened the correct project folder.
- [ ] You read the project instructions.
- [ ] Every job has a clear task.
- [ ] Jobs do not edit the same files.
- [ ] Reports exist for finished jobs.
- [ ] You checked the changed files.
- [ ] You checked the final result before publishing.

**Remember:** Make one small change, check it, and then move to the next change.
