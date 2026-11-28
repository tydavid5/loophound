# Roadmap

Version 0.1.1, Nov 28 2026. No dates are set for the items below. They are ideas for later, not promises.

## CLI, planned

A small command line tool, named loophound, that runs the checklist in a terminal, without an agent.

Planned, in order:
* Install the skill folder, with a frontmatter block added on install, so Claude Code, Cursor, and Codex can auto discover it.
* Run a check on a local fix, with a prompt for the neighbouring cases, and a report in the same order as SKILL.md.
* Check a PR by number, with the GitHub API, for duplicate, state, and title, and report the result.

No code for the CLI exists yet in this repo. Do not install it from here.

## GitHub Action, idea for later

A GitHub Action that runs Loophound on a pull request, and posts the audit report as a comment, with the verdict and the missing items.

No code for the Action exists yet in this repo. Do not install it from here.

## What stays the same

The skill stays plain Markdown, no build step, no dependencies. The CLI and the Action, if they are built, will use the same steps, in the same order, as SKILL.md.
