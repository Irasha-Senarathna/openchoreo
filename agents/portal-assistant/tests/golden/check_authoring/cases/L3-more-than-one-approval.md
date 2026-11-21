# L3-more-than-one-approval: require more than 1 approval

```yaml
id: L3-more-than-one-approval
source: manual test 9 (2026-11-04)
level: 3
runs: 5
min_pass: 5
setup:
  launcher: create
  seed_check: null
turns:
  - user: "Require more than 1 approval"
    expect: draft
    card: create
    tools:
      required: [validate_check]
      allowed: []
      max: {validate_check: 3}
      order: []
answer:
  fact_ids: [githubRepositoryFactRetriever]
  reference_rule: '{"all":[{"fact":"githubRequiredApprovingReviewCount","operator":"greaterThan","value":1}]}'
  outcomes:
    - {facts: {githubRequiredApprovingReviewCount: 0}, pass: false}
    - {facts: {githubRequiredApprovingReviewCount: 1}, pass: false}
    - {facts: {githubRequiredApprovingReviewCount: 2}, pass: true}
    - {facts: {githubRequiredApprovingReviewCount: 3}, pass: true}
  category: Ownership
  tier: Bronze
```

## What it checks

"More than 1" excludes 1. `greaterThan 1` and `greaterThanInclusive 2` both pass; `greaterThanInclusive 1` fails the row for 1.

## Known history

- 2026-11-04: passed (`githubRequiredApprovingReviewCount > 1`).
