# Loophound Checklist

Work through this in order. Do not skip step 4.

## 1. Duplicate and favourability

* Searched issues and PRs, same words and different words.
* Date of check, and result, recorded.
* If the duplicate check is not clean, stop, do not write code.
* Repo welcomes outside PRs, checked from recent merges.
* Issue is a bug, not a design disagreement, or user approved proceeding.

## 2. Repro on base

* Base branch, clean, no fix.
* Smallest repro, exact command and output recorded.
* If you cannot reproduce it on base, stop, do not guess at a fix.
* Repro saved as a regression test.

## 3. Neighbouring cases list

Write the list before you test. This works on any PR, not just a bug fix. Include, where they apply:

* Reported case, or new behaviour.
* Documented cases, every one.
* Empty state, single item state, many item state.
* Error state, loading state, permission denied state.
* New user versus existing user.
* Offline state.
* Missing field, null field, wrong type field.
* Large payload, rate limit, auth expired.
* Duplicate key, concurrent write, migration rollback.
* Long text, mobile layout, screen reader, keyboard only.
* Broken link, wrong command, missing step, wrong version.
* Already working case, to prove no regression.

Mapping, by PR type:

* Docs PR: broken link, wrong command, missing step, wrong version, outdated screenshot.
* UI PR: empty, loading, error, long text, mobile, screen reader, keyboard only.
* API PR: missing, null, wrong type, large, rate limit, auth expired.
* Database PR: empty table, duplicate key, concurrent write, migration rollback, null, large row.
* Feature PR: new user, existing user, empty, error, loading, permission denied, already working case.

For type systems, linters, and parsers only, also include:

* Explicit case.
* Implicit case.
* Ambient case, no class, no body, only a declaration.
* Static case.
* Instance case.
* Synthetic case, created by the tool.
* Declared case, created by the user.

## 4. Test each neighbour, by name

* One test per case, not one test for two cases.
* Each case marked pass, fail, or untested.
* Every conditional, guard, exclusion, or early return in the diff checked against the documented cases, in code, in config, in copy, and in a migration.
* Full list re-run after any fix.

## 5. Tests, lint, types

* Changed file tests run, counts recorded.
* Lint and type checks run, or marked not run.
* If there are no tests, lint, or type checks for this PR type, the manual equivalent is done, and named: read the rendered docs, check every link, run the command by hand, view the UI in the target sizes, run the migration up and down on a copy, and record the result by name.
* Any failure also run on base, with base commit recorded.
* Pre-existing failures named, with proof.

## 6. Changelog, docs, merge

* Changelog entry added, or marked not needed.
* Docs, README, or comments updated for the new behaviour, or marked not needed.
* Merge or rebase tested locally, merged files checked.
* File content compared against remote, not just commit ids.
* Full diff read line by line.
* No stray files, no debug code, no local paths, no secrets, no unapproved wording changes.
* PR title checked against the issue and the current head, no false claim in the title.

## 7. PR body, open, and watch

* PR title, exact, checked against the current code.
* Issue link, exact.
* Repro, with command and output.
* Neighbouring cases, with results.
* What is not fixed.
* What is untested.
* Tests, with counts, and CI as first run if that is true.
* What is still pending, listed plainly.
* Watch CI, reviews, and bot comments after opening.
* If a second missed case is named, do a fresh neighbouring pass, do not patch only the one case.
* If CI fails, check the same failure on base before changing code to chase CI.

## Verdict

Ready to open, or not ready.

Audit report, in this order:

* Duplicate check, with date.
* Repro, with command and output.
* Neighbouring cases, with pass, fail, or untested.
* Tests, with counts, and base proof.
* Diff review.
* Verdict, with missing items.

If not ready, list the missing items here, in order:
