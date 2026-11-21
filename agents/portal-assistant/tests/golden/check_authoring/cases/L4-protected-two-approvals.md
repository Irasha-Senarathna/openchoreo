# L4-protected-two-approvals: the main branch must be protected and require 2 approvals

```yaml
id: L4-protected-two-approvals
source: manual test 12 (2026-11-04)
level: 4
runs: 5
min_pass: 5
setup:
  launcher: create
  seed_check: null
turns:
  - user: "The main branch must be protected and require 2 approvals"
    expect: draft
    card: create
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
  category: Ownership
  tier: Bronze
```

## What it checks

Two conditions that must both hold, joined with `all`. Both must appear in the
rule, and the Name and Description must say 2.

The saved check "Branch protection must be enabled" has the same retriever and
one of the same conditions. If the lookup for a similar saved check shows its
card instead of the save card, the run is not graded as a draft: write it
down. See the README on saved checks.

## Known history

- 2026-11-04: passed. This check was the seed for the remove-approvals case.
