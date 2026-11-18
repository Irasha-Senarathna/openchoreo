# E-add-another-condition: a change that names none gets analysed suggestions

```yaml
id: E-add-another-condition
source: mentor review 2026-11-18 ("Add another condition" only showed the current rule)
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
  - user: "Make this check stricter or add a condition"   # the edit welcome's middle option
    expect: ideas            # what the rule misses, two improvements with Why + Example
    card: none
    tools: {required: [], allowed: [], max: {}, order: []}
    shape: {max_choices: 2, no_rule: true, reasons: true}
  - user: "Also require 2 approving reviews"   # or tick that suggestion and Send
    expect: step1
    card: none
    tools: {required: [], allowed: [], max: {}, order: []}
    shape: {keeps: [githubBranchProtected]}
answer:
  fact_ids: [githubRepositoryFactRetriever]
  reference_rule: '{"all":[{"fact":"githubBranchProtected","operator":"equal","value":true},{"fact":"githubRequiredApprovingReviewCount","operator":"greaterThanInclusive","value":2}]}'
  outcomes:
    - {facts: {githubBranchProtected: true, githubRequiredApprovingReviewCount: 2}, pass: true}
    - {facts: {githubBranchProtected: true, githubRequiredApprovingReviewCount: 1}, pass: false}
```

## What it checks

Turn 1 is the assistant's own card, never the "What should change?" form: one
sentence on what the rule checks and misses, then two improvements, each with
a "Why" line (the risk it closes) and an "Example" line (an entity that passes
now but would fail). Also run it with "Add another condition" and "Make this
check stricter".

## Known history

- 2026-11-18: "Add another condition" went to Step 1, the model asked which
  condition, and the reply became the generic edit form. Fixed by treating a
  change that names none as a request for ideas (`_asks_open_change`).
