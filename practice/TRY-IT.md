# Try it in 5 minutes

No dependencies, no install, no agent needed. Python 3 only.

## 1. Run the tests

```
cd practice
python3 test_sample.py
```

You will see 5 pass, 2 fail, both single item cases. That is the planted miss.

## 2. Audit it with Loophound

Open `loophound/checklist.md` and work through it in order, or say this to your agent:

Audit this fix with loophound before we open the PR.

Use `sample.py` as the fix, and `test_sample.py` as the tests. There is no real issue link and no real PR here, so skip Step 1, the duplicate check, and start at Step 2.

Step 2, repro on base: the reported case is empty list is 0. That passes. Do not stop there.
Step 3, list the neighbouring cases, before you test: reported case, empty, single, many, SAVE10, SAVE20, unknown code, no code, already working case. Write the list first.
Step 4, test each neighbour by name: run the tests, one case at a time. The single item cases fail.
Step 5, tests: 5 passed, 2 failed, both single item. No lint or type check here, so the manual equivalent is reading the code, and naming that you did it.
Step 6, read the diff: search for every early return and skip. The line `if len(items) < 2: return 0` skips the documented single item case.

Verdict: not ready. The fix is not ready to open.

## 3. Fix it

Change the early return so it only handles the empty case, not the single item case. The fix is one line. Hint: the empty case is `len(items) == 0`, not `len(items) < 2`.

## 4. Re-run the tests

```
python3 test_sample.py
```

You should see 7 of 7 pass. Then check EXPECTED-AUDIT.md to see if your audit matches.

## What this proves

A fix can pass the reported case and the obvious neighbours, and still fail a documented case, because of one early return. That is the miss Loophound is built to catch.
