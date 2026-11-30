# N-existing-check: a drafted check like a saved one recommends editing it

```yaml
id: N-existing-check
source: the similar-saved-check lookup (2026-11-20)
level: N
runs: 5
min_pass: 5
setup:
  launcher: create
  seed_check:               # must be saved before the run
    name: "Branch protection must be enabled"
    description: "Fails if the default branch is not protected"
    how_to_pass: ""
    fact_ids: [githubRepositoryFactRetriever]
    rule: '{"all":[{"fact":"githubBranchProtected","operator":"equal","value":true}]}'
turns:
  - user: "The default branch must be protected"
    expect: existing         # the existing-check card, not the save card
    card: none
    tools:
      required: [validate_check]
      allowed: []
      max: {validate_check: 3}
      order: []
  - user: "Create a separate check"   # click the button
    expect: draft
    card: create
    tools: {required: [], allowed: [], max: {}, order: []}
answer:
  fact_ids: [githubRepositoryFactRetriever]
  reference_rule: '{"all":[{"fact":"githubBranchProtected","operator":"equal","value":true}]}'
  outcomes:
    - {facts: {githubBranchProtected: true}, pass: true}
    - {facts: {githubBranchProtected: false}, pass: false}
  category: Security
  tier: Bronze
```

## What it checks

Turn 1: the agent drafts the check (one `validate_check`), then code finds the
saved check with the same rule as the user and shows a card that names it,
says it is a draft, and offers **Edit the draft** and **Create a separate
check**. The log shows `Existing check like the draft: <id> (…)`. No save
card on this turn. The lookup's own `list_checks` and `get_check` calls don't
appear as `Tool '…'` lines.

Turn 2: "Create a separate check" shows the draft's normal save card (with the
Test picker), built from the earlier reply with no new model call.

## Known history

- 2026-11-21: turn 1 seen in all five runs of `G-security-guide` (turn 3).
  Turn 2 not tested yet.
