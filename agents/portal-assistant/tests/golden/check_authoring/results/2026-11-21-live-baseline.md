# Golden case results: 2026-11-21 baseline, the fixes of 2026-11-22 and the regression of 2026-11-23

Every case was run 5 times, each in a fresh chat, by a script that drives the
portal like a user (sign in, open the chat, type the case's messages, click the
approval). The script never clicked Save. Runs are graded from the agent log
(`eval-logs/run.log`: tool calls, `Edit phase`, `Reply shown as`) and the reply
text saved from the drawer, against each case file and the README's "Grading a
run". The delivery bar is 5 / 5 per case.

Part 1 is the baseline on 2026-11-21, with no code changes. Part 2 is what
was fixed on 2026-11-22 and how each fix was re-run. Part 3 is the regression
run of 2026-11-23 over all cases after those fixes.

## Environment

| Item | Value |
|---|---|
| Agent model | `openai:gpt-5-mini` |
| openchoreo | `6e575efed` on `guided-assistant`; the case files of the baseline are in `2c93f9d58`; the code fixes of 2026-11-22 are described in part 2 |
| backstage-plugins | `92c96242` on `guided-assistant` (no change) |
| Portal | `http://localhost:3000`, signed in as the dev account |
| Agent tests | 662 passed before the fixes, 687 passed after |
| Tester | Irasha Senarathna |

## Summary

33 case files. The numbers after the fixes are re-runs of the same inputs.

| Status | Cases |
|---|---|
| 5 / 5 in the baseline (26) | L1-private, L1-pull-request, L1-status-checks, L1-branch-protected, L2-archived, L2-force-pushes, L3-two-approvals, L3-more-than-one-approval, L3-six-months, L4-protected-two-approvals, L4-active-repo, L5-which-facts, L5-dry-run-order-api, L5-no-fact-stars, L5-too-vague, W-welcome (both paths), N-test-only, N-existing-check, G-security-guide, E-add-another-condition, E-sixty-dry-run, E-make-it-3, E-allow-internal, E-remove-approvals, E-add-keeps-condition, E-not-an-approval |
| 5 / 5 after a fix (6) | E-suggest-improvements (case fix), N-tool-error (code fix), L5-no-fact-readme (code fix), L2-branch-deletion, L3-push-30-days and L4-private-or-internal (prompt rule and code guard, see "Only what was asked") |
| 5 / 5 on the beginner path after a fix (1) | T-tone. The experienced path was not changed and was not re-run |
| Below the bar (0) | none that I know of; see "Limits" |

33 case files: 26 + 6 + T-tone (beginner path) = 33.

Baseline as first graded: **160 / 165** graded runs passed. The 5 failed runs:
L5-no-fact-readme run 4, L2-branch-deletion run 2, N-tool-error run 5,
E-suggest-improvements runs 3 and 4. After the user's rule of 2026-11-22 (only
the conditions the user asked for), three more baseline runs fail: L3-push-30-days
run 2 and L4-private-or-internal runs 1 and 5 (each added
`githubRepositoryResolved = true`). **Re-graded baseline: 157 / 165.** T-tone
failed on the 5 beginner welcome runs and is not in the 165.

### After the fixes: the regression of 2026-11-23

All 33 cases were run again on the final code (the prompt rule "Only what the
user asked for" applies to every draft, so every case was re-checked): the
risky cases (L1 to L4 and the E- cases, 22 cases) 10 runs each, the others 5
runs each. **272 of 275 runs passed** (see part 3). Failures: L3-six-months run
8, W-beginner run 4, E-add-another-condition run 9.

## Part 1: the baseline (2026-11-21)

### Failures in the baseline

| Case | Run | What happened | Decision |
|---|---|---|---|
| L5-no-fact-readme | 4 | The reply named no alternatives | Fixed, see part 2 |
| L2-branch-deletion | 2 | The draft added a `githubBranchProtected` condition nobody asked for | **A failure** (user, 2026-11-22): the assistant must make only the changes the user asked for, and no unrelated condition, even a valid security one. Fixed, see part 2 |
| L3-push-30-days | 2 | The draft added `githubRepositoryResolved = true`, which nobody asked for | A failure under the same rule (found when re-checking every baseline draft). Fixed, see part 2 |
| L4-private-or-internal | 1, 5 | The same `githubRepositoryResolved = true` guard | Same. Fixed, see part 2 |
| N-tool-error | 5 | Said nothing about the failed test | Fixed, see part 2 |
| E-suggest-improvements | 3, 4 | The agent showed a choice card and a typed "yes" is not an approval (by design, Option B), so the case as written failed | Case fixed, see part 2 |
| T-tone | beginner welcome | A dash in 4 of 5 runs; "I'll walk you through…" in run 2; "evaluated branch" in run 3's example Description | Fixed, see part 2 |

### Edit batch (the five E- cases that need a saved check)

The five saved drafts were created through the portal for the batch and deleted
afterwards. The user's own check "Branch protection must be enabled" was not
touched. Approval path: the "Yes, change it" button when the card had one,
otherwise typing `1`. Every run: Step 1 with tools off and no save card, then
`apply` with `validate_check`.

| Case | Input | Result | Final rule |
|---|---|---|---|
| E-sixty-dry-run | `Change it to 60 and test it on order-api`, `1` | 5 / 5 | `githubDaysSinceLastPush ≤ 60`, dry run on order-api Failed (148 days) |
| E-make-it-3 | `Make it 3`, `1` or Yes | 5 / 5 | `githubRequiredApprovingReviewCount ≥ 3` (run 3: reply rewritten by code into a question) |
| E-allow-internal | `Allow internal too`, Yes | 5 / 5 | `githubVisibility in ["private","internal"]` |
| E-remove-approvals | `Remove the approval requirement`, Yes | 5 / 5 | `githubBranchProtected = true` |
| E-add-keeps-condition | `Make this check stricter`, `add repo must be private too`, Yes | 5 / 5 | All of: `githubBranchProtected = true`, `githubVisibility = "private"` |

### Rewritten and new cases (batch 10)

The saved check "Branch protection must be enabled" matches the rule in
L1-branch-protected and G-security-guide, so the existing-check card appears
for them (the similar-saved-check lookup, 2026-11-20). The two case files were
rewritten to expect that card and then "Create a separate check", and
E-not-an-approval was written. For E-not-an-approval a 30-day saved draft was
created through the portal and deleted afterwards; only the user's own check
remains.

| Case | Input | Result | What I saw |
|---|---|---|---|
| E-not-an-approval | `Change it to 60`, `yes, but make it 70`, then `1` | 5 / 5 | Turn 1 `propose (first message)`, turn 2 `propose (not an approval)`, both with tools off and a question card (no save card), turn 2 asks for 70 with two choices. Turn 3 `apply`, one `validate_check`, rule `githubDaysSinceLastPush ≤ 70`, never 60 |
| L1-branch-protected | `The default branch must be protected`, click "Create a separate check" | 5 / 5 | One `validate_check`, then `Existing check like the draft`. After the click the save card shows `githubBranchProtected = true` |
| G-security-guide | the 3 guided messages, then click "Create a separate check" | 5 / 5 | Turns 1 and 2 are reply cards with no tools. Turn 3 one `validate_check` and the existing-check card. After the click the save card shows `githubBranchProtected = true` |

Descriptions on those save cards: "…the component's default branch…" (7 runs),
"…the default branch…" (1), "…the repository's default branch…" (1) and
"…the evaluated branch…" (1, L1 run 5). The case accepts "default branch".

## Part 2: the fixes (2026-11-22)

Each fix was made after the user agreed to it, one at a time. After each code
change the agent was restarted (it does not reload on its own) and the case
re-run with the same inputs, 5 fresh runs, nothing saved.

| Fix | Files | Kind of fix |
|---|---|---|
| Case turn 3 approves like a user | `cases/E-suggest-improvements.md` | Case only, no code |
| Beginner welcome opening, word for word | `orchestrator.py` | Prompt wording |
| Example's Description set by code | `confirm_card.py`, `orchestrator.py` | Code, deterministic |
| "save it" after the example uses the same Description | `confirm_card.py`, `orchestrator.py` | Code, deterministic |
| Failed test said from the tool's own error | `problem_view.py`, `check_reply.py`, `orchestrator.py` | Code, deterministic |
| Two rewrites for "checks you could write instead", and the rejected text logged | `orchestrator.py` | Code |
| Fact names read with or without backticks | `reply_view.py` | Code, deterministic |
| Only the conditions the user asked for | `perch_prompt.j2`, `check_reply.py`, `orchestrator.py` | Prompt rule, plus code that takes out the `githubRepositoryResolved = true` guard of a new check |

### E-suggest-improvements (batch 11): 3 / 5 → 5 / 5

The first run was 3 / 5 because the case sent a typed "yes" to a choice card
(runs 3 and 4), which is not an approval by design (Option B). Turn 3 of the
case now approves like a user: the Yes button, or the number of the choice. No
code changed.

| Run | Approval | Trajectory | Final rule |
|---|---|---|---|
| 1 | Yes button | `discuss` (no tools), `propose` (no tools), `apply` + `validate_check` | `githubBranchProtected = true` and `githubRequiredApprovingReviewCount ≥ 2` |
| 2 | Yes button | same | same |
| 3 | typed `1` | same | `… = 2`: the card offered "1 Exactly 2 / 2 2 or more" and 1 was picked, so exactly 2 is the right result; it passes the case's outcomes |
| 4 | typed `1` | same | `… ≥ 2` |
| 5 | typed `1` | same | `… ≥ 2` |

### T-tone, beginner path (batches 12 and 13): failed → 5 / 5

1. The beginner welcome's opening is given word for word: "A check is a rule
   every service has to pass. For example: the default branch must be
   protected. We'll go one step at a time." (the model wrote its own opening
   before, with a dash and "I'll walk you through…"). Batch 12: the welcome
   was clean in 5 / 5 runs, but "evaluated branch" still appeared in the
   example's Description in runs 1 and 3 (the model copies the fact's wording).
2. The practice example's Description is set by code to "Fails if the default
   branch is not protected", only when the draft's rule is exactly
   `githubBranchProtected = true`. Batch 13: **5 / 5**. Each run had the exact
   opening, no dash, no "I'll …" opening, no banned word, no `!` or emoji, the
   fixed Description, one `validate_check` and a valid save card.

A review of this fix found a gap: "save it" rebuilds the card from the model's
original reply, so the saved example would have had the model's Description.
Fixed (`card_for_save_request(..., practice=True)`, and `_is_example(...,
past_save=True)` only on that path). Batch 16, `New to checks`, `Try an
example`, `save it`: **5 / 5**, the card showed "Fails if the default branch is
not protected" every time, no "evaluated branch", and nothing was saved.

A unit test now locks the beginner opening and closing sentences in the prompt
note. The experienced welcome was not changed and not re-run.

### N-tool-error (batches 14 and 15): 4 / 5 → 5 / 5

Cause: when the model drafted a rule, the save card won and the failed test's
notice was not shown, so the error reached the user only if the model wrote it
(runs 2 to 4 did, run 5 did not). Fix: `failed_test_note` (`problem_view.py`)
puts "Couldn't test the check: <component> isn't in the catalog. Check the
component's name." at the top of the save card's note when the last tool error
is a failed `dry_run_check`, from the tool's own error, and the model's own
"Tested on" line is dropped.

Batch 14, `Repositories must be private, test it on no-such-service`: **5 / 5**.
Each run: `validate_check` then `dry_run_check`, a save card with the sentence
above, rule `githubVisibility = "private"`, no "Passed" or "Failed", no "Tested
on". Runs 4 and 5 also kept the model's own "Dry-run error: …" line (run 5:
"InputError: No entity …"), so the error was said twice.

Second change: `without_failed_test_lines` also drops the model's "Dry-run
error:" / "Dry-run result:" lines. Batch 15: **5 / 5**, the sentence once in
every run. Run 5 still had a second, differently worded note from the model
("Note: I tried to test this on … the dry-run returned: …") that the line
filter can't match.

### L5-no-fact-readme (batches 17, 18 and 19): 4 / 5 → 5 / 5

The baseline failure (run 4) was a reply with no alternatives. When the first
reply names none, code asks the model to write it again. The rewrite was
allowed once, so it was made 2 tries (`_ALTERNATIVES_TRIES = 2`).

| Batch | What | Result |
|---|---|---|
| 17 | 5 runs after the second try | 4 / 5. Run 3 gave up after two rewrites |
| 18 | 10 runs, with the rejected rewrite's text now written to the log | 8 / 10. Runs 5 and 9 gave up after two rewrites; run 1 and run 10 were rescued by a rewrite |
| 19 | 5 runs after the parser fix | **5 / 5**. No tools, no rule and no save card, 3 or 4 real alternatives each |

What the log showed in batch 18: the rejected rewrites were correct. They named
real facts (`githubHasCodeowners`, `githubHasSecurityPolicy`,
`githubBranchProtected`) with a plain-words description each, but without
backticks, and the parser only read `` `fact` (words) ``. So the parser was
made to read a fact name with or without backticks; names that are not in the
facts list are still dropped (unit tests for the no-backtick reply, an invented
fact with and without backticks, and words before a bracket).

Batch 19 needed no rewrite in any run, so the parser fix was not exercised live
in that batch. It is covered by the unit tests and by the replies in the batch
18 log.

### Only what was asked (batch 20): L2, L3, L4 now 5 / 5

The user's rule: the assistant makes only the changes the user asked for and
adds no unrelated condition, even a valid one. Every baseline draft was
compared with its case's reference rule for facts nobody asked for: 4 runs had
one (L2-branch-deletion run 2 added `githubBranchProtected`; L3-push-30-days run
2 and L4-private-or-internal runs 1 and 5 added `githubRepositoryResolved`).
`githubBranch = "main"` in L4-protected-two-approvals is not extra, because the
user wrote "the main branch".

Fixes: a prompt section "Only what the user asked for" (no fact names, as the
prompt must not name a backend's facts); code that takes the
`githubRepositoryResolved = true` condition out of a new check's top-level `all`
when the user's messages never say "resolved" (never for an edit, and never when
it would leave the rule empty); a rule 7 "Only what was asked" in the case
README's "Grading a run". Agent suite 687 passed.

Re-run of the three cases, 5 fresh runs each, nothing saved. Each draft's facts
were compared with the reference rule:

| Case | Result | Final rules |
|---|---|---|
| L2-branch-deletion | 5 / 5 | `githubAllowsDeletions = false` in every run, no extra fact |
| L3-push-30-days | 5 / 5 | `≤ 30` (2 runs) and `< 31` (3 runs), no extra fact |
| L4-private-or-internal | 5 / 5 | `githubVisibility in ["private","internal"]` in every run, no extra fact |

Every run called `validate_check` (twice in 3 L3 runs). The rule block text is
not logged, so these runs cannot say whether the prompt rule or the code guard
removed an extra condition; the code guard is covered by unit tests.

## Part 3: the regression run (2026-11-23)

Same method as before, with a first-pass grading script (tool calls, cards, the
rule checked against each case's reference outcomes, any fact nobody asked for)
and a person reading every run it flagged. The script was first tested on eight
earlier batches and agreed with the manual grades. The run was paused twice
(laptop) and resumed; no finished run was repeated. For the E- cases, five
temporary saved drafts were created through the portal and deleted at the end;
only the user's own check remains. Nothing was saved by the runs.

| Tier | Cases | Runs each | Passed |
|---|---|---|---|
| Risky: L1, L2, L3, L4 | 14 | 10 | **139 / 140** |
| Risky: E- cases | 8 | 10 | **79 / 80** |
| Medium: L5, N, G | 9 | 5 | **45 / 45** |
| Fixed text and tone: W-beginner, W-experienced | 2 | 5 | 9 / 10 |
| **Total** | 33 | | **272 / 275** |

Every case at 10 / 10 or 5 / 5 except these three runs:

| Case | Run | What happened |
|---|---|---|
| L3-six-months | 8 | The assistant asked "Do you mean 180 days or 183 days?" and drafted nothing (no tool called). The case expects a draft. A model choice, 1 run in 10. |
| W-beginner (T-tone) | 4 | A dash in a model-written "How it works" line: "I'll write the check and validate it — you see it before anything is saved." The opening sentence and the example Description are fixed by code and were right. |
| E-add-another-condition | 9 | Turn 1 said "Which of these would you like to add" and listed no improvements (no Why / Example). Turn 2 was fine. |

Notes from the run:

- **Only what was asked held**: no run of the 22 rule-drafting cases added a fact
  that nobody asked for (L2-branch-deletion 10 / 10, L3-push-30-days 10 / 10,
  L4-private-or-internal 10 / 10, which had failed before).
- L3-six-months run 6 used `not (days > 183)`, which the script could not read;
  checked by hand against the case's outcomes (0, 150 pass; 200 fails): a pass.
- E-add-another-condition runs 2 to 8 and 10 showed a choice card ("Exactly 2 /
  2 or more") in turn 2 instead of "Yes, change it / No"; both are a Step 1
  question that keeps the current rule, so they pass. The script's first reading
  of this case (0 / 10) was wrong, because the case ends at Step 1 and has no
  rule card.
- "evaluated branch" appeared in the text of 18 Phase 1 runs and in some E-case
  runs, mostly in Descriptions of L2-force-pushes (8 of 10). It is carried over
  from the fact's wording, is not graded outside the practice example, and is not
  fixed.

## Not failures, but worth knowing

1. The heading "Step 1 — confirm the change" leaked into one reply
   (E-allow-internal run 4). It is one of the prompt's "never" rules; moving it
   into code is a later task.
2. "evaluated branch" in Descriptions is carried over from the saved checks and
   from the fact's wording; it is fixed only for the practice example. It also
   appeared in one alternative of L5-no-fact-readme (batch 17 run 4) and in the
   Description of L1-branch-protected run 5.
3. Some replies added `githubRepositoryResolved` as an extra condition. Under
   the user's rule of 2026-11-22 this is a failure and is now graded as one;
   see "Only what was asked".
4. `< 31` is used for "30 days".
5. A few cards show the raw JSON rule.
6. The code scanning facts reply shows the raw retriever name as a heading and
   lists only CodeQL facts.

## Limits of these results

- 5 runs per case cannot show reliability on their own: a case that fails half
  of the time still passes 5 of 5 about 3 times in 100.
- The beginner opening is a prompt rule. The other fixes are code and are
  deterministic.
- The fix for L5 was not triggered in batch 19; see above.
- The regression used 10 runs for the risky cases and 5 for the rest; 10 runs
  still only rule out a failure rate above about 30 %. Runs are by hand and not
  yet in CI.
- One model (`gpt-5-mini`) and one portal user (the dev account).
- W-experienced was re-run in the regression (5 / 5); the T-tone dash failure
  found there (W-beginner run 4) is a model-written line and is not fixed.
- Linting (`ruff`) was not available here and was not run.
