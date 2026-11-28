# Verified, Nov 28 2026

Every example in examples.md was checked live on Nov 28 2026, through the GitHub API. States below are as of that date. If a PR changes after that date, the link will show the new state.

Note on test counts: the GitHub API gives title, state, and merged status, not test counts. Test counts in examples.md, such as 9 new tests, 1242 tests passed, and 10 out of 10, are from the author's PR notes, not from the API, and are recorded in examples.md as recorded in the PR.

## TypeScript

* PR 65576, microsoft/TypeScript, title Ignore the synthetic this parameter when matching JSDoc params, state closed, merged false. Link https://github.com/microsoft/TypeScript/pull/65576
* PR 65577, microsoft/TypeScript, title Allow declare redeclarations of inherited properties in field initializers, state closed, merged false. Link https://github.com/microsoft/TypeScript/pull/65577
* PR 65575, microsoft/TypeScript, title Fix contextual typing loss for computed string keys under circular mapped-type key constraints, state closed, merged false. Link https://github.com/microsoft/TypeScript/pull/65575
* PR 65578, microsoft/TypeScript, title Fix object-rest lowering for statements directly in a for-of body, state closed, merged false. Link https://github.com/microsoft/TypeScript/pull/65578
* PR 65579, microsoft/TypeScript, title Preserve U+FEFF when Wtf8Decoder reads payload text, state closed, merged false. Link https://github.com/microsoft/TypeScript/pull/65579
* PR 65580, microsoft/TypeScript, title Resolve JSDoc '#' links to instance members, state closed, merged false. Link https://github.com/microsoft/TypeScript/pull/65580

## MetaMask Mobile

* PR 40523, MetaMask/metamask-mobile, title fix: do not show spoofed token Transfer logs as user Sent, state open, merged false. Link https://github.com/MetaMask/metamask-mobile/pull/40523
* Issue 40391, MetaMask/metamask-mobile, title BUG: Mobile Activity shows fake scam-token Transfer logs as Sent, state open as of Nov 28 2026, link https://github.com/MetaMask/metamask-mobile/issues/40391
* Note: an earlier check against MetaMask/metamask-extension PR 40523 gave a different title, about a time dependent mock. That was the wrong repo. The correct repo is metamask-mobile, verified above.

## TanStack Router

* Issue 8990, TanStack/router, title renderRouterToStream switches to renderToReadableStream on Node.js with React 19.2+, state open. Link https://github.com/TanStack/router/issues/8990
* PR 9018, TanStack/router, title fix(react-router): keep renderToPipeableStream first on Node with React 19.2+, state open. Link https://github.com/TanStack/router/pull/9018

## Wagmi

* PR 5307, wevm/wagmi, title fix(cli): allow deployments to alias an artifact ABI under a new name, state open, merged false. Link https://github.com/wevm/wagmi/pull/5307

## Aave Interface

* PR 3196, aave/interface, title fix: exclude zero-LTV reserves from collateral swap destinations, state closed, merged false. Link https://github.com/aave/interface/pull/3196
* Issue 2522, aave/interface, title Aave swap allow wrong swap, state open. Link https://github.com/aave/interface/issues/2522

## Viem

* PR 5578, wevm/viem, title fix: reject empty HTTP 200 RPC replies instead of resolving undefined, state closed, merged true. Link https://github.com/wevm/viem/pull/5578

## LangChain JS

* PR 12317, langchain-ai/langchainjs, title fix(agents): answer invalid tool calls before the next model call, state open, merged false. Link https://github.com/langchain-ai/langchainjs/pull/12317
* Issue 12313, langchain-ai/langchainjs, title createAgent: invalid_tool_calls never get a ToolMessage, so a resumed thread can be rejected, state open as of Nov 28 2026. Link https://github.com/langchain-ai/langchainjs/issues/12313

## Flop Labs Yellowpaper

* Issue 263, flop-labs/yellowpaper, title challenge: enforcement is not payoff-neutral, state open. Link https://github.com/flop-labs/yellowpaper/issues/263
* Issue 281, flop-labs/yellowpaper, title challenge: the Labs/Foundation subsidy is liquid from block 1 and outside the airdrop lock architecture, state open. Link https://github.com/flop-labs/yellowpaper/issues/281
* Issue 286, flop-labs/yellowpaper, title challenge: free genesis bonds plus no forced rotation entrenches the first validator set, state open. Link https://github.com/flop-labs/yellowpaper/issues/286
* Issue 287, flop-labs/yellowpaper, title challenge: validators get paid in full for empty blocks, so a dead chain still inflates, state open. Link https://github.com/flop-labs/yellowpaper/issues/287
* Note: an earlier check against flop-labs/flop gave no result. The correct repo is flop-labs/yellowpaper, verified above.
