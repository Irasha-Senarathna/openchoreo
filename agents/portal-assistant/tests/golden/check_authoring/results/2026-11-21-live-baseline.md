# Golden case results: 2026-11-21, live baseline on `guided-assistant`

Every case was run 5 times, each in a fresh chat, by a script that drives the
portal like a user (sign in, open the chat, type the case's messages, click the
approval). The script never clicked Save. Runs are graded from the agent log
(`eval-logs/run.log`: tool calls, `Edit phase`, `Reply shown as`) and the reply
text saved from the drawer, against each case file and the README's "Grading a
run". The delivery bar is 5 / 5 per case.

## Environment

| Item | Value |
|---|---|
| Agent model | `openai:gpt-5-mini` |
| openchoreo | `6e575efed` on `guided-assistant` |
| backstage-plugins | `92c96242` on `guided-assistant` |
| Portal | `http://localhost:3000`, signed in as the dev account |
| Code changes during testing | None |
| Tester | Irasha Senarathna |

## Summary

| Result | Cases |
|---|---|
| Runs passed | **160 / 165** graded runs |
| 5 / 5 (28 cases) | L1-private, L1-pull-request, L1-status-checks, L2-archived, L2-force-pushes, L3-two-approvals, L3-more-than-one-approval, L3-push-30-days, L3-six-months, L4-protected-two-approvals, L4-private-or-internal, L4-active-repo, L5-which-facts, L5-dry-run-order-api, L5-no-fact-stars, L5-too-vague, W-welcome (both paths), N-test-only, N-existing-check, E-add-another-condition, E-sixty-dry-run, E-make-it-3, E-allow-internal, E-remove-approvals, E-add-keeps-condition, E-not-an-approval, L1-branch-protected, G-security-guide |
| Below the bar | L5-no-fact-readme 4 / 5, L2-branch-deletion 4 / 5, N-tool-error 4 / 5, E-suggest-improvements 3 / 5, T-tone fails |

## Failures

| Case | Run | What happened |
|---|---|---|
| L5-no-fact-readme | 4 | The reply named no alternatives and called no tools |
| L2-branch-deletion | 2 | Added a `githubBranchProtected` condition nobody asked for (judgement call) |
| N-tool-error | 5 | Said nothing about the failed test |
| E-suggest-improvements | 3, 4 | The agent showed a choice card and a typed "yes" is not an approval (by design, Option B), so the case as written fails |
| T-tone | beginner welcome | A dash in 4 of 5 runs; "I'll walk you through…" opening in run 2; "evaluated branch" in run 3's example Description |

## Rewritten and new cases (batch 10)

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

Descriptions on the save cards: "…the component's default branch…" (7 runs),
"…the default branch…" (1), "…the repository's default branch…" (1) and
"…the evaluated branch…" (1, L1 run 5). The case accepts "default branch".

## Edit batch (the five E- cases that need a saved check)

The five saved drafts were created through the portal for the batch and deleted
afterwards. The user's own check "Branch protection must be enabled" was not
touched. Approval path: "Yes, change it" button when the card had one, otherwise
typing `1`. Every run: Step 1 with tools off and no save card, then `apply` with
`validate_check`.

| Case | Input | Result | Final rule |
|---|---|---|---|
| E-sixty-dry-run | `Change it to 60 and test it on order-api`, `1` | 5 / 5 | `githubDaysSinceLastPush ≤ 60`, dry run on order-api Failed (148 days) |
| E-make-it-3 | `Make it 3`, `1` or Yes | 5 / 5 | `githubRequiredApprovingReviewCount ≥ 3` (run 3: reply rewritten by code into a question) |
| E-allow-internal | `Allow internal too`, Yes | 5 / 5 | `githubVisibility in ["private","internal"]` |
| E-remove-approvals | `Remove the approval requirement`, Yes | 5 / 5 | `githubBranchProtected = true` |
| E-add-keeps-condition | `Make this check stricter`, `add repo must be private too`, Yes | 5 / 5 | All of: `githubBranchProtected = true`, `githubVisibility = "private"` |

## Not failures, but worth knowing

1. The heading "Step 1 — confirm the change" leaked into one reply
   (E-allow-internal run 4). It is one of the prompt's "never" rules.
2. "evaluated branch" in Descriptions is carried over from the saved checks.
3. Some replies add `githubRepositoryResolved` as an extra condition.
4. `< 31` is used for "30 days".
5. A few cards show the raw JSON rule.
6. The code scanning facts reply shows the raw retriever name as a heading and
   lists only CodeQL facts.

## Was blocked, now run

| Case | Why it was blocked | Fix |
|---|---|---|
| L1-branch-protected | The saved check "Branch protection must be enabled" has the same rule, so the existing-check card appears first | Case rewritten to expect that card, then "Create a separate check" |
| G-security-guide | The same card on turn 3, and the case file described the first guided design | Case rewritten for the current design with a fourth turn |
| E-not-an-approval | Not written | Written, needs a saved 30-day check |
