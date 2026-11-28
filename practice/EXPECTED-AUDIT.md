# Expected audit, practice fix

This is what a good Loophound audit finds here. Check your audit against this, after you try it yourself.

## Duplicate check

Skipped in this practice run. There is no real issue link and no real PR here.

## Repro

Reported case, empty list is 0, command `python3 test_sample.py`, output PASS, reported case, empty list is 0.

## Neighbouring cases

* Reported case, empty list: pass.
* Documented case, single item, no code: fail, got 0, want 100.
* Documented case, single item, SAVE10: fail, got 0, want 90.
* Documented case, many items, no code: pass.
* Documented case, many items, SAVE20: pass.
* Documented case, unknown code, no discount: pass.
* Already working case, many items, no code: pass.

## Tests

7 tests, 5 passed, 2 failed. No lint or type check in this practice run. Manual equivalent done: read `sample.py` line by line, and named that in the audit.

## Diff review

One early return in the diff: `if len(items) < 2: return 0`. That line skips the documented single item case. It was written to fix the empty list case, and it overreached by one. The correct guard is `if len(items) == 0: return 0`.

## Verdict

Not ready to open. Missing items: fix the early return, re-run the full list, and record 7 of 7 pass.

## After the fix

Change the guard to `if len(items) == 0: return 0`, re-run `python3 test_sample.py`, expected result 7 of 7 pass, exit code 0. That fix was verified Nov 28 2026.
