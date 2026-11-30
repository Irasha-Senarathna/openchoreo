# Golden regression on the PR code, 2026-11-29

The full golden suite, run through the real portal against the code of the two
open pull requests. Earlier results files are unchanged; this is a new run.

## System under test

| Repo | PR | Branch | Commit |
|---|---|---|---|
| openchoreo (agent) | #5618 | `guided-assistant-pr` | `3d21f6dd4029ca481c8760a0e38fc6062e9aee80` |
| backstage-plugins (portal) | #947 | `guided-assistant-pr` | `e56af18b29c5f1416a8c41c0354e4955626e51bd` |

- Model: `openai:gpt-5-mini` (the agent's configured model).
- Agent started from the PR folder with `uv run --frozen`, logging to `eval-logs/run.log`.
- Backstage started with `yarn start` on #947 (Node 22), `MCP_DEV_TOKEN` set.
- Local k3d cluster, signed in as the dev admin account; test entity `order-api`.
- Window: 2026-11-29 20:30:55 to 23:11:32 (phase 1 create cases to 22:10:45, then phase 2 edit cases).
- The golden cases and the runner are in a separate working copy
  (`openchoreo-golden`, branch `guided-assistant`). Nothing in either PR was
  changed, committed or pushed (see "PR safety").

## Method

- Each run is a fresh browser and a fresh conversation, driven by
  `runner/run.js` the way a user would: open **Generate with AI** (or **Edit
  with AI** on a saved check), type or click each turn, wait until the agent has
  finished, save the drawer text and a screenshot.
- High-risk cases (L1 to L4 rule drafting, all E edit cases) ran 10 times; the
  rest (L5, N, G, W) 5 times. 33 cases, 275 runs.
- Edit cases ran on five seed drafts (`golden-seed-1..5`) created by
  `runner/seeds.js` before phase 2 and deleted after it; two edit cases opened
  the user's own draft "Branch protection must be enabled" but never saved it.
- Grading, per run:
  - **Trajectory**: tool calls read from the agent log for the run's time
    window, against each case's required, allowed and maximum tools.
  - **Final response**: the rule on the card parsed and evaluated against the
    case's reference outcomes (pass/fail for given fact values), extra or
    missing facts, "Rule is valid", and case-specific checks (exact beginner
    opening, areas card, no rule for a question, declines with alternatives,
    failed-test sentence, no card for a non-approval).
  - `runner/grade.py` gives a first-pass grade; every failure and review note
    was then read by hand from the saved reply and the log.

## Results

**272 of 275 runs passed (98.9%).** This counts the two L3 cases from their
re-run with the case updated to the current UI (20 runs, 23:26 to 23:38), see
"L3 cases: updated and re-run". All three failures are in edit chats.

| Group | Runs measured | Passed |
|---|---|---|
| Create cases (L1 to L5, N, G, W) | 195 | 195 (100%) |
| Edit cases (E) | 80 | 77 (96.3%) |
| 10-run cases | 220 | 217 |
| 5-run cases | 55 | 55 |

| Case | Runs | Passed | Note |
|---|---|---|---|
| L1-private | 10 | 10 | |
| L1-pull-request | 10 | 10 | |
| L1-status-checks | 10 | 10 | |
| L1-branch-protected | 10 | 10 | |
| L2-archived | 10 | 10 | |
| L2-force-pushes | 10 | 10 | |
| L2-branch-deletion | 10 | 10 | no unrequested condition (failed before 2026-11-22) |
| L3-two-approvals | 10 | 10 | re-run with the updated case, see below |
| L3-more-than-one-approval | 10 | 10 | re-run with the updated case, see below |
| L3-push-30-days | 10 | 10 | |
| L3-six-months | 10 | 10 | |
| L4-protected-two-approvals | 10 | 10 | |
| L4-private-or-internal | 10 | 10 | |
| L4-active-repo | 10 | 10 | |
| L5-which-facts | 5 | 5 | |
| L5-dry-run-order-api | 5 | 5 | |
| L5-no-fact-readme | 5 | 5 | |
| L5-no-fact-stars | 5 | 5 | |
| L5-too-vague | 5 | 5 | |
| N-test-only | 5 | 5 | graded by hand, see below |
| N-existing-check | 5 | 5 | |
| N-tool-error | 5 | 5 | |
| G-security-guide | 5 | 5 | |
| W-beginner | 5 | 5 | exact opening, no tone flags |
| W-experienced | 5 | 5 | areas card shown |
| E-sixty-dry-run | 10 | 8 | runs 3, 4 failed |
| E-not-an-approval | 10 | 10 | |
| E-make-it-3 | 10 | 10 | |
| E-allow-internal | 10 | 10 | |
| E-remove-approvals | 10 | 9 | run 8 failed |
| E-add-keeps-condition | 10 | 10 | |
| E-suggest-improvements | 10 | 10 | |
| E-add-another-condition | 10 | 10 | graded by hand, see below |

### Trajectory

- No unexpected tool call and no tool over its limit in any of the 275 runs.
- In every edit run the first message ran with tools off ("edit not approved —
  tools off"); validate and dry-run ran only after the user approved.
- No run saved, published or deleted a check: the database after the run is
  identical to the one before it.
- The two "required tool not called" results are explained below (N-test-only:
  the test now runs in code; E-remove-approvals run 8: no approval was given).

## Failures (3, all genuine, all in edit cases)

| Run | What happened | Root cause | Class |
|---|---|---|---|
| E-sixty-dry-run 3 | After the user picked "60 or less", the check was validated and tested (Failed on order-api, 157 days), but no update card with the new rule and Save buttons was shown | The model's structured reply failed validation after the test (log: "Structured output validation failed"); the fallback "No reply after a test; showing the test's result" shows only the result | Feature robustness: the fallback loses the update card. The user has to ask again |
| E-sixty-dry-run 4 | "Change it to 60 and test it on order-api" got the generic "What should change?" form instead of a proposal; with no Yes or option button the runner stopped at turn 2 | The model replied as an AskCard instead of a ChangeCard for a clear request | Model variability (the user can still fill the form) |
| E-remove-approvals 8 | "Remove the approval requirement" got the same generic form | Same as above | Model variability |

So clear edit requests became the form in 2 of 80 edit runs, and the
fallback after a test lost the card in 1 of 80. With 3 failures in 80 runs, the
true rate of these issues is between about 1% and 11% (95% interval).

## Not a feature failure (corrected by hand)

The first-pass grader reported 237/275. These differences were checked run by
run; no expected result was changed.

| Case | Grader said | What the runs show | Class |
|---|---|---|---|
| E-add-another-condition (10) | "no rule card" | The case ends at Step 1 (`card: none`). All 10 runs kept "Branch protected" and proposed adding approving reviews "2 or more" (3 as Yes/No, 7 as a choice that includes "2 or more"). Same reading as the 2026-11-21 baseline | Grader gap: it asks for a rule card whenever a case has a reference rule |
| N-test-only (5) | "dry_run_check not called" | All 5 tested on order-api and showed the result and Save buttons. The PR runs a test the user asks for in code (log: "Test run by code (no model call)"), so no tool call is logged | Grader gap from a PR design change (deterministic test, not a model tool call) |

## L3 cases: updated and re-run

**L3-two-approvals and L3-more-than-one-approval.** The portal now
has nine published starter checks (added 2026-11-26), including "Requires an
approving review" (1 or more). In all 20 runs the agent found it and showed the
"A similar check exists" card with the right values (now 1 or more, new rule
2 or more / more than 1) and "Change it to my rule / Create a separate check".
That is the PR's existing-check feature working as designed (as in
N-existing-check), but these two cases assumed no similar check exists, so
their rule drafting was not reached in the main run; those 20 runs are not
counted.

The cases were updated to the current UI, the same way as N-existing-check:
turn 1 expects the existing-check card, turn 2 clicks **Create a separate
check** and must give the rule. The rule, its outcomes and the tool limits are
unchanged. Re-run on the same PR code (23:26 to 23:38): **20 / 20**. Every run
showed the existing-check card, then a valid rule: L3-two-approvals 8 x `≥ 2`
and 2 x `> 1` (the same for a whole count), L3-more-than-one-approval 10 x
`> 1`. Run names `L3-*-r1..10`, index `runner/work/l3-rerun.index`.

## Review notes (not failures)

- "evaluated branch" appeared in 72 runs' text, mostly in Descriptions carried
  over from the saved check ("Fails if the evaluated branch is not protected",
  which is the user's own draft) or from seed Descriptions. Known since
  2026-11-21.
- The "Step 1 —" heading leak: 0 runs.
- Edit proposals often ask "60 or less / Less than 60" or "Exactly 2 / 2 or
  more" for a single number. Accepted by the cases, but it is one extra click.
  One run offered "More than 2" for "require 2".

## Environment notes

- The Backstage backend was using an in-memory database (`app-config.yaml`
  `filename: ':memory:'` wins over `directory`), so saved checks were not seen.
  `filename: null` was added to the git-ignored `app-config.local.yaml` (user
  approved, 2026-11-26). Not part of either PR.
- #947 needs `MCP_DEV_TOKEN` set before `yarn start`, otherwise the backend
  stops on `backend.auth.externalAccess[0].options.token`.
- #5618 names Backstage tools by namespaced action (`tech-insights__validate-check`);
  `grade.py` maps them back to the case names.
- The observability MCP server was unreachable during the run (warnings in the
  log); check authoring does not use it.
- One runner stop (E-sixty-dry-run 4) is counted above as a genuine failure,
  because its cause was the agent's reply, not the runner.

## Limitations

- One model (gpt-5-mini), one evening, one environment, one test entity and one
  admin user. Restricted users and other days were not tested.
- 10 runs with no failure rule out a failure rate above about 30%; 5 runs above
  about 60% (95% confidence). Rare issues can still exist.
- The log has tool names, not arguments; rules are graded from the reply card.
- The two L3 cases count from a separate re-run 15 minutes after the main run,
  with Backstage and the agent restarted on the same commits.
- The two grader gaps above were first corrected by hand, then fixed in
  `grade.py` (a Step 1 ending is graded as a Step 1 proposal, and a test run in
  code counts as the dry run only when the reply shows "Tested on"). The fixed
  grader gives the same 252 / 275 on the main run, and 20 / 20 on the L3 re-run.

## PR safety

- Before and after the run, both repos were recorded: checkout, HEAD, status,
  stashes and every branch tip, the check rows, the hash of the user's check
  and of the local config. The two records are identical.
- openchoreo stayed on `guided-assistant-pr` `3d21f6dd4`, clean, 3 stashes.
- backstage-plugins was switched to #947 for the run and back to
  `portal-assistant-drawer-resize-main` `da80fb88` (#951) after it, then
  `yarn install`. Only the untracked `result.sarif` before and after; 2 stashes.
- Seed drafts were deleted; 10 check rows before and after; the user's draft is
  byte-for-byte unchanged.
- The same comparison after the L3 re-run (Backstage switched to #947 and back
  to #951 again, then `yarn install`): identical to the baseline.
