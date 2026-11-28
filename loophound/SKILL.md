# loophound

Name: loophound
Description: Audit an open source fix for loopholes, neighbouring cases, duplicates, and untested claims before opening a pull request. Use when a fix is built and the user wants to open a PR, or when a reviewer caught a missed case.

## When to use this skill

Use this skill when:
* A fix is ready, and a PR is about to be opened.
* A reviewer, bot, or maintainer caught a missed case.
* The user says check for loopholes, check for mistakes, or do a final check before opening a PR.
* The fix touches a public API, a type system, a linter, a parser, or a rule with documented cases.

Do not use this skill to write the fix. Use it after the fix is built, as a separate audit pass.

## The core rule

A fix is not ready because the reported case passes, and the obvious neighbours pass.

A fix is ready when the documented neighbouring cases pass, and each one was tested by name.

Reusing a closed PR's approach does not mean it is correct. Verify the neighbouring cases yourself.

## Step 1. Duplicate and favourability check, before code

1. Search the repo issues and PRs for the same bug, with the same words, and with different words for the same behaviour.
2. Record the date, the search terms, and the result. Clean means no open issue, no open PR, no closed PR with the same fix.
3. Check if the repo welcomes outside PRs. Look at recent merged PRs. If it mostly merges internal PRs, or if it closes outside PRs without review, or with a generic close reason, stop and tell the user. Do not open a PR there. For TypeScript, one such close reason is No Undirected Activity, that is an example only, not the test for every repo.
4. Check if the issue is a design disagreement in disguise. If maintainers have said the behaviour is intended, a code fix will be closed, even if the code is sound. Ask the user before you continue.

If the duplicate check is not clean, stop. Do not write code to work around it.

## Step 2. Reproduce on base, first

1. Check out the base branch, clean, with no fix applied.
2. Reproduce the bug with the smallest possible case. Record the exact command and the exact output.
3. If you cannot reproduce it on base, stop. Do not guess at a fix.
4. Save the repro. It becomes the first regression test.

## Step 3. List the neighbouring cases, before you test

This step works on any PR, not just a bug fix, and not just a TypeScript PR. Use the generic core list first, then add the domain list that fits your PR type.

Generic core list, for every PR:

* The reported case, exactly as in the issue, or the new behaviour, exactly as in the feature request.
* The documented cases, from the docs, the spec, or the type definitions. Every one, not just the easy ones.
* The empty state, the single item state, and the many item state.
* The error state, the loading state, and the permission denied state, where they apply.
* The new user, versus the existing user, where they apply.
* The offline state, where they apply.
* The missing field, the null field, and the wrong type field, where they apply.
* The large payload, the rate limit, and the auth expired state, where they apply.
* The duplicate key, the concurrent write, and the migration rollback, where they apply.
* The long text, the mobile layout, the screen reader, and the keyboard only use, where they apply.
* The broken link, the wrong command, the missing step, and the wrong version, where they apply.
* The case that already worked before your fix, to prove you did not break it.

Mapping, by PR type:

* For a docs PR, use broken link, wrong command, missing step, wrong version, outdated screenshot.
* For a UI PR, use empty, loading, error, long text, mobile layout, screen reader, keyboard only.
* For an API PR, use missing, null, wrong type, large payload, rate limit, auth expired.
* For a database PR, use empty table, duplicate key, concurrent write, migration rollback, null, large row.
* For a feature PR, use new user, existing user, empty, error, loading, permission denied, and the already working case.

For type systems, linters, and parsers only, add these cases too:

* The explicit case, where the user writes it out in full. Example: an explicit this receiver, an explicit type argument, an explicit config value.
* The implicit case, where the value is inferred or defaulted.
* The ambient case, where there is no class, no function body, or no runtime code, only a declaration. Example: non-class ambient declarations.
* The static case and the instance case, separately.
* The synthetic case, where the compiler or tool creates a value, versus the declared case, where the user creates it.

If you cannot name a case, you cannot test it. Add it to the list, then test it, or mark it untested in the PR body.

## Step 4. Test each neighbour, by name

1. For each case in step 3, write a small test or a small repro, run it, and record pass or fail.
2. Do not use one test to cover two different cases. A test that passes for the implicit case says nothing about the explicit case.
3. If a case fails, fix it, then re-run the full list, not just the failing case.
4. If a case cannot be tested in this repo, say so in the PR body, by name. Do not hide it.

A common miss is an unconditional skip, or an unconditional early return, that skips a documented case. Search your diff for every conditional, guard, exclusion, or early return, in code, in config, in copy, and in a migration, and ask: what documented case does this skip? For code PRs only, also search for every early return, every skip, and every `if` that returns without a check.

## Step 5. Run tests, lint, and types, on your branch and on base

1. Run the tests for the changed files, and the tests for the neighbouring areas.
2. Run lint and type checks, if the repo has them.
3. If there are no tests, lint, or type checks for this PR type, do the manual equivalent, and name it: read the rendered docs, check every link, run the command by hand, view the UI in the target sizes, run the migration up and down on a copy, and record the result by name.
4. If a test fails, run the same test on the base branch, clean, with no fix. If it fails on base too, it is pre-existing. Record that, with the base commit, and do not claim it as your failure.
5. If a test was never run locally, say so in the PR body. Do not claim it passed. Let CI be the first run, and say that plainly.
6. Record the exact counts: tests passed, tests failed, tests skipped, or, for a manual check, the manual checks passed, failed, or not run, by name.

## Step 6. Changelog, docs, and merge test

1. If the repo needs a changelog entry, add it. If the entry causes a conflict after a rebase, resolve it, then test the merge result, not just the file.
2. If docs, README, or comments describe the old behaviour, update them, or mark them not needed.
3. Before you push a conflict fix, test the merge locally. Check the merged files, not just the commit ids.
4. Compare file content against the remote, not just local commit ids, before you claim a push is pending or complete.
5. Read the full diff, line by line, at the end. Check for stray files, debug code, local paths, machine details, secrets, and wording changes you did not approve.
6. Check the PR title and body against the issue. Title says what changed, body says what it fixes, what it does not fix, and what is untested.

## Step 7. Open the PR, then watch it

1. Open the PR with the exact issue link, the repro, and the neighbouring cases list.
2. Do not claim it is merged, or that it will be merged. Say it is open, and list what is still pending: CI, reviews, bot comments.
3. When a bot or reviewer comments, read the full comment. If it names a second missed case, do a fresh neighbouring pass, do not just fix the one line it names.
4. If CI fails, check if it fails on base too, before you change your code to chase CI.

## What to return

Return a short audit report, in this order:

1. Duplicate check: clean or not, with date.
2. Repro: confirmed on base, with command and output, or not confirmed.
3. Neighbouring cases: list, each with pass, fail, or untested.
4. Tests: counts, and any pre-existing failures, with base proof.
5. Diff review: stray files, secrets, or wording issues found, or none.
6. Verdict: ready to open, or not ready, with the exact missing items.

If the verdict is not ready, list the missing items first. Do not open the PR until they are done, or until the user explicitly says to open it with the gaps named in the body.
