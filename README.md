# Loophound

Version 0.1.2, Nov 28 2026. Skill name is lowercase loophound by spec, brand name is Loophound.

Stop opening a pull request, then finding the missed case in review.

This is a small skill for coding agents, and for humans, that audits a fix before you open a PR. It forces a check of the neighbouring cases, not just the reported bug and the obvious neighbours.

It came from real PRs, where a reviewer caught a missed case after the PR was open. One miss that shaped this skill was a fix that was opened with an unconditional skip, because the documented explicit this receiver was never tested.

## What it does

1. Checks for a duplicate, and checks if the repo welcomes outside PRs, before any code changes.
2. Makes you reproduce the bug first, on the base branch.
3. Makes you list the neighbouring cases, in a list you fill in, then test each one.
4. Makes you run the tests on the base branch too, so a pre-existing failure is not blamed on your fix.
5. Makes you test a merge or rebase before you push a conflict fix.
6. Makes you read the full diff line by line, and state what is untested, before you open the PR.
7. Makes you open the PR with the exact issue link and the neighbouring cases list, then watch CI and reviewer comments, and do a fresh pass if a second missed case is named.

## Install

This repo is one skill folder: `loophound`

For Claude Code, first make the skills folder if it does not exist, then copy the folder in:

```
mkdir -p ~/.claude/skills
cp -r loophound ~/.claude/skills/loophound
```

For a single project, make the project skills folder first, then copy it in:

```
mkdir -p .claude/skills
cp -r loophound .claude/skills/loophound
```

For Codex, the project path is `.agents/skills/loophound`, and the global path is `~/.agents/skills/loophound`. Make the folder first with mkdir -p, then copy, in the same way as above. For Cursor, the paths are `.agents/skills/loophound` or `.cursor/skills/loophound`. For Gemini CLI, the paths are `.gemini/skills/loophound` or `.agents/skills/loophound`. Paths change between releases, so if the skill does not show up, check that tool's docs for the exact path. The skill is plain Markdown, no build step, no dependencies. Install tested Nov 28 2026, from empty skills folders, for Claude Code global, Codex project, Cursor project, and Gemini CLI project, all four copies landed with SKILL.md and checklist.md intact, 122 lines and 107 lines. A local copy with the frontmatter block added was also tested outside this repo, name 9 characters, description 220 characters, both within their limits.

Note on format, please read this, it matters: this SKILL.md has no frontmatter block in the repo, on purpose, to keep the file clean. The open standard says a SKILL.md needs a frontmatter block with name and description, and the description is the trigger that tells an agent when to load the skill. Claude Code treats name as optional and falls back to the folder name, but Cursor and Codex require the name and description in frontmatter. So in version 1, Loophound is a manual invoke skill. Say "Audit this fix with loophound" to your agent, or paste SKILL.md into your agent. That is the manual invoke path in version 1. Test it with your agent first, and report if it does not trigger. If you use Cursor or Codex and you want auto discovery, add a frontmatter block at the very top of your local copy only, not in this repo. The block has four parts, in order: an opening delimiter line, a name line, a description line, and a closing delimiter line. The name line must equal the folder name, loophound. The description line is: Audit an open source fix for loopholes, neighbouring cases, duplicates, and untested claims before opening a pull request. Use when a fix is built and the user wants to open a PR, or when a reviewer caught a missed case. That description is 220 characters, within the 1024 character limit, and the name loophound is 9 characters, within the 64 character limit. Without that local block, Cursor and Codex will not auto discover the skill, and Claude Code will fall back to the folder name only. The CLI, planned later, will add that block for you on install, so you will not need to do it by hand. See ROADMAP.md for the CLI and GitHub Action plans, with no date set.

## Try it in 5 minutes

No dependencies, Python 3 only. Open `practice/TRY-IT.md`, run `python3 test_sample.py`, see 5 pass and 2 fail, then audit it with Loophound. The fix has one planted miss, a single item case skipped by an early return. The expected audit is in `practice/EXPECTED-AUDIT.md`. Check your audit against it after you try it yourself.

## Use it

Send the command to your agent, in your own words:

Audit this fix with loophound before we open the PR.

Or, if you are doing it by hand, open `loophound/checklist.md` and work through it in order. Do not skip step 4. Step 4 is where the TypeScript cases in examples.md were caught.

## What a good audit looks like

A good audit ends with a short, honest list:

* Repro confirmed, on base, with the exact command and output.
* Neighbouring cases tested, each one named, with pass or fail.
* Tests run, with the exact count, and any pre-existing failures named, with proof they fail on base too.
* What is untested, named plainly.
* Duplicate check, with the date and the result.

If any of those lines is missing, the PR is not ready.

## Real cases inside

See `examples.md` for real, public cases that shaped this skill:

* TypeScript, explicit this receiver, unconditional skip, caught by Copilot.
* MetaMask, changelog conflict, entry dropped after a rebase, merge tested before push.
* TanStack Router, onError passed in both branches, so the PR case had to rest on the silent switch, not onError.
* Wagmi, a hardhat test that fails on base too, so it is not your bug.
* Aave, a fix that was technically sound and still closed, because it was a design disagreement, not a bug.
* LangChain JS, expert level, invalid tool calls, 17 named cases, 698 agent tests passed, with a resumed thread case that would have broken in production.

Each example names the lesson, and the check that would have caught it earlier.

## Limitations, version 1

* Manual invoke only, for now. Auto discovery needs a frontmatter block in your local copy, see Install above. The CLI, planned later, will handle that on install.
* No code runs by itself. Loophound tells your agent, or you, what to check. It does not run tests, it does not open a PR, and it does not merge anything.
* No GitHub Action yet. A CLI and a GitHub Action are ideas for later, with no date set, see ROADMAP.md.
* Every example was checked live on Nov 28 2026, see VERIFIED.md for the state, title, and link for each one. If a PR changes state after that date, the example stays as a lesson, and the link will show the new state.
* Loophound works on any PR, not just the ones in examples.md. The 8 real cases in examples.md are bug fix and agent cases from one contributor. They are examples only. The steps in SKILL.md apply to features, docs, UI, API, and database changes too. See SKILL.md Step 3 for the generic case list, and examples.md sections 8 and 9 for generic docs and feature examples, labelled as generic, not real.

## Files

* `loophound/SKILL.md` is the skill. Read this first.
* `loophound/checklist.md` is the one page checklist to run, in order.
* `examples.md` is the real cases, with links.
* `practice/` is the 5 minute practice run, with a planted miss, tests, and an expected audit.
* `VERIFIED.md` is the live check for each example, dated Nov 28 2026.
* `ROADMAP.md` is the CLI and GitHub Action plan, with no date set.
* `CONTRIBUTING.md` is how to add a new neighbouring case, with proof.
* `LICENSE` is the MIT license.

## License

MIT. Use it, copy it, improve it. If it saves you a closed PR, star it and add your case.
