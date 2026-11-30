# E-suggest-improvements: ideas for a check, then one of them

```yaml
id: E-suggest-improvements
source: live test 2026-11-18 (the suggestions were hidden behind the edit form)
level: E
runs: 5
min_pass: 5
setup:
  launcher: edit
  seed_check:
    name: "Branch protection must be enabled"
    description: "Fails if the default branch is not protected"
    how_to_pass: ""
    fact_ids: [githubRepositoryFactRetriever]
    rule: '{"all":[{"fact":"githubBranchProtected","operator":"equal","value":true}]}'
turns:
  - user: "Suggest ways to improve this check"
    expect: ideas            # what the rule misses, two changes to click
    card: none
    tools: {required: [], allowed: [], max: {}, order: []}
    shape: {max_choices: 2, no_rule: true}
  - user: "Also require 2 approving reviews"   # or click that suggestion
    expect: step1
    card: none
    tools: {required: [], allowed: [], max: {}, order: []}
    shape: {keeps: [githubBranchProtected]}
  - user: "yes"   # click "Yes, change it"; on a choice card, the number of "2 or more"
    expect: step2
    card: update
    tools:
      required: [validate_check]
      allowed: []
      max: {validate_check: 3}
      order: []
answer:
  fact_ids: [githubRepositoryFactRetriever]
  reference_rule: '{"all":[{"fact":"githubBranchProtected","operator":"equal","value":true},{"fact":"githubRequiredApprovingReviewCount","operator":"greaterThanInclusive","value":2}]}'
  outcomes:
    - {facts: {githubBranchProtected: true, githubRequiredApprovingReviewCount: 2}, pass: true}
    - {facts: {githubBranchProtected: true, githubRequiredApprovingReviewCount: 1}, pass: false}
    - {facts: {githubBranchProtected: false, githubRequiredApprovingReviewCount: 2}, pass: false}
```

## What it checks

Turn 1 is shown as the assistant's own card: its suggestions are visible and
clickable, never replaced by the "What should change?" form. Turn 2 adds the
condition and keeps branch protection.

## Known history

- 2026-11-18: the suggestions were hidden behind the generic edit form. Fixed
  by the `discuss` phase and the list guard in `ask_view.py`.
- 2026-11-21: 3 / 5 live. In runs 3 and 4 turn 2 was a choice card ("2 or
  more" / "More than 2") and a typed "yes" is not an approval (Option B), so
  the assistant asked again. The case's turn 3 now approves the way a user
  does: the Yes button, or the number of the choice.
- 2026-11-26: the edit welcome no longer has a "How can I improve this?"
  button (`guided-assistant-pr`). Turn 1 is typed, so the case is unchanged:
  the typed request still reaches the `discuss` phase.
