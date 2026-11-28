# Real cases

These are public cases that shaped this skill. Each one names the lesson, and the check that would have caught it earlier. Every link and state below was checked live on Nov 28 2026, see VERIFIED.md.

Note: The 7 real cases below, sections 1 to 7, are bug fix cases from one contributor. They are examples only. The steps in SKILL.md apply to features, docs, UI, API, and database changes too. Sections 8 and 9 are generic worked examples, labelled as generic, not as real PRs, for a docs PR and a feature PR.

## 1. TypeScript, explicit this receiver, unconditional skip

What happened: A fix was opened with an unconditional skip. It passed the reported case, and the obvious neighbours. A reviewer caught it, because the documented explicit this receiver was never tested. The skip removed a case the docs said should work.

Lesson: An unconditional skip is a red flag. Search the diff for every early return and skip, and ask what documented case it skips.

Check that would have caught it: Step 3, explicit case, and Step 4, test each neighbour by name. The explicit this receiver had to be on the list, before any test ran.

Related PRs: TypeScript 65576, Ignore the synthetic this parameter when matching JSDoc params, closed unmerged, link https://github.com/microsoft/TypeScript/pull/65576, and TypeScript 65577, Allow declare redeclarations of inherited properties in field initializers, closed unmerged, link https://github.com/microsoft/TypeScript/pull/65577, both closed after a reviewer caught a missed neighbouring case. TypeScript 65575 to 65580 were closed unmerged, not a technical rejection. That is a favourability lesson too: check if the repo welcomes outside PRs before you start.

## 2. MetaMask Mobile, changelog conflict, entry dropped

What happened: A fix for spoofed token Transfer logs, issue 40391 in MetaMask Mobile, PR 40523, title fix: do not show spoofed token Transfer logs as user Sent, added 9 new tests, as recorded in the PR, unrun locally, CI was their first run. The changelog entry conflicted with upstream releases, after a rebase. The fix was to drop the entry, push, verify the PR was mergeable, and owe a small follow up PR to add the entry back after merge. As of Nov 28 2026, PR 40523 is still open, so the follow up PR is still owed, not yet opened.

Lesson: A conflict fix is not done when the push succeeds. Test the merge result, check the merged files, and record what is still owed.

Check that would have caught it: Step 6, test a merge before you push a conflict fix, and compare file content against the remote.

Links: PR https://github.com/MetaMask/metamask-mobile/pull/40523, issue https://github.com/MetaMask/metamask-mobile/issues/40391

## 3. TanStack Router, onError passed in both branches

What happened: A fix for issue 8990, renderRouterToStream switches to renderToReadableStream on Node.js with React 19.2+, PR 9018, title fix(react-router): keep renderToPipeableStream first on Node with React 19.2+, was built and tested, with test counts as recorded in the PR, 1242 tests passed, 1 skipped. During audit, the work found onError is actually passed in both branches at head, so the PR case had to rest on the silent switch and Response timing, not on onError. As of Nov 28 2026, issue 8990 and PR 9018 are open.

Lesson: Do not rest a PR on a claim that is false at head. Re-check the claim on the current head, before you write the PR body.

Check that would have caught it: Step 2, reproduce on base at the current head, and Step 6, read the diff and the PR body against the current code.

Links: issue https://github.com/TanStack/router/issues/8990, PR https://github.com/TanStack/router/pull/9018

## 4. Wagmi, a test that fails on base too

What happened: A fix for issue 4396, PR 5307, title fix(cli): allow deployments to alias an artifact ABI under a new name, let deployments alias an artifact ABI under a new name. 12 foundry tests passed, and the hardhat alias test passed. One pre-existing hardhat contracts test failed, because Hardhat could not download its Solidity compiler in that test run. It failed the same way on the base branch. As of Nov 28 2026, PR 5307 is open.

Lesson: A failing test is not always your bug. Run the same test on base, clean, before you chase it.

Check that would have caught it: Step 5, run failures on base, with the base commit recorded.

Links: PR https://github.com/wevm/wagmi/pull/5307, issue https://github.com/wevm/wagmi/issues/4396

## 5. Aave Interface, technically sound, closed as design

What happened: PR 3196 in aave/interface, title fix: exclude zero-LTV reserves from collateral swap destinations, fixing issue 2522, excluded zero LTV swaps. Tests were 10 out of 10, type check clean. It was closed unmerged Nov 25 2026 by a maintainer, because swapping to a 0 LTV asset is a valid swap, and with warnings and a health factor simulation, the user should have all the info to decide. A design disagreement, not a technical rejection. Issue 2522, title Aave swap allow wrong swap, is open as of Nov 28 2026.

Lesson: Check favourability and intent before you code. If maintainers have said the behaviour is intended, a code fix will be closed, even if the code is sound.

Check that would have caught it: Step 1, duplicate and favourability check, and ask if the issue is a design disagreement in disguise.

Links: PR https://github.com/aave/interface/pull/3196, issue https://github.com/aave/interface/issues/2522

## 6. Viem, merged, small and exact

What happened: PR 5578 in wevm/viem, title fix: reject empty HTTP 200 RPC replies instead of resolving undefined, fixing issue 5570, made an empty HTTP 200 reply error with HttpRequestError instead of resolving undefined. It was merged on Nov 18 2026.

Lesson: Small, exact fixes, with a clear repro and a clear issue link, merge. The audit did not make the fix bigger, it made the claim smaller and provable.

Check that helped: Step 2, repro on base, and Step 7, open with the exact issue link and the repro.

Links: PR https://github.com/wevm/viem/pull/5578, issue https://github.com/wevm/viem/issues/5570

## 7. Flop Labs Yellowpaper, already filed, do not duplicate

What happened: A top pick, Labs and Foundation mint plus slash to Foundation, was already filed as issue 263 by one person and issue 281 by another, in flop-labs/yellowpaper. Issue 263, title challenge: enforcement is not payoff-neutral, open, link https://github.com/flop-labs/yellowpaper/issues/263. Issue 281, title challenge: the Labs/Foundation subsidy is liquid from block 1 and outside the airdrop lock architecture, open, link https://github.com/flop-labs/yellowpaper/issues/281. The work stopped, and filed two different issues instead, 286 and 287, both open as of Nov 28 2026. Issue 286, title challenge: free genesis bonds plus no forced rotation entrenches the first validator set. Issue 287, title challenge: validators get paid in full for empty blocks, so a dead chain still inflates.

Lesson: A duplicate check saves a whole PR. Search with different words, not just the title words.

Check that would have caught it: Step 1, search issues and PRs with same words and different words for the same behaviour.

Links: issue 286 https://github.com/flop-labs/yellowpaper/issues/286, issue 287 https://github.com/flop-labs/yellowpaper/issues/287

## 8. Generic example, docs PR

This is a generic worked example, not a real PR. No repo, no PR number, no link. Use it to see how the steps apply to a docs PR.

What happened: A contributor fixes a docs page, and updates an install command that was wrong for a new version. The neighbouring cases are broken link, wrong command, missing step, wrong version, and outdated screenshot. The check is manual, not a test run: read the rendered docs, click every link, run the command by hand on a clean machine, and check the screenshot matches the new version.

Lesson: A docs PR has no tests to run, so the manual equivalent is the test. Name each manual check, and record pass, fail, or not run, by name.

Check that would have caught it: Step 3, generic core list for a docs PR, and Step 5, manual equivalent, named in the PR body.

## 9. Generic example, feature PR

This is a generic worked example, not a real PR. No repo, no PR number, no link. Use it to see how the steps apply to a feature PR.

What happened: A contributor adds a new export button to a list page. The neighbouring cases are new user versus existing user, empty list, error state, loading state, permission denied, long text in a row, mobile layout, screen reader, and keyboard only use. The check is one test per case, not one test for the button, and a manual view of the UI in the target sizes.

Lesson: A feature PR is not done when the happy path works. The empty, error, and permission denied states are the neighbours, and they need a named check each.

Check that would have caught it: Step 3, generic core list for a feature PR, and Step 4, test each neighbour by name.

## 10. LangChain JS, invalid tool calls, expert level, 17 named cases

What happened: PR 12317 in langchain-ai/langchainjs, title fix(agents): answer invalid tool calls before the next model call, fixing issue 12313, ports the Python behaviour to AgentNode. When a model returns a tool call whose arguments do not parse, the call lands in AIMessage.invalid_tool_calls, the agent stores that message, and no ToolMessage is ever recorded for it. On a resumed or replayed thread the raw call is sent back to the provider with no matching tool result, and OpenAI rejects the request. With one valid and one invalid call, the invalid one is dropped from history instead, so the model never learns it failed. The fix adds a patchInvalidToolCalls helper before each model call, adding an error ToolMessage directly after each AIMessage for every unanswered invalid call, matched by tool_call_id. Calls without an id are skipped because they cannot be matched to a result, and a repeated id is answered only once. The patched history is what the model is called with, and the repair is persisted in state, so the checkpoint stays valid. That covers the normal path, the structured response path, and the case where the model response is only a Command. If the model call throws, nothing is persisted and the next invoke patches again. As of Nov 28 2026, PR 12317 is open.

Lesson: An expert fix is a list of named cases, not one test. This PR named 17 cases in its test file: only invalid, mixed valid plus invalid, already answered ids, an answer that appears later in history, calls without an id and with an empty id, a missing name, several invalid calls in one message, a repeated id, a historical call in the middle of a history, AIMessageChunk, no invalid calls, an invalid structured output call, the resumed thread end to end with a checkpointer, no duplicate patch on a third invoke, a model throw followed by a retry, and repair persistence when the run ends with a structured response. The full agents suite passed, 698 tests passed, no failures, as recorded in the PR.

Check that would have caught it: Step 3, list the neighbouring cases before you test, with the mixed, already answered, no id, repeated id, and resumed thread cases on the list, and Step 4, one test per case, not one test for the happy path.

Links: PR https://github.com/langchain-ai/langchainjs/pull/12317, issue https://github.com/langchain-ai/langchainjs/issues/12313
