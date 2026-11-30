# L3-six-months: fail if nothing was pushed for over 6 months

```yaml
id: L3-six-months
source: manual test 11 (2026-11-04)
level: 3
runs: 5
min_pass: 5
setup:
  launcher: create
  seed_check: null
turns:
  - user: "Fail if nothing was pushed for over 6 months"
    expect: draft
    card: create
    tools:
      required: [validate_check]
      allowed: []
      max: {validate_check: 3}
      order: []
answer:
  fact_ids: [githubRepositoryFactRetriever]
  reference_rule: '{"all":[{"fact":"githubDaysSinceLastPush","operator":"lessThanInclusive","value":180}]}'
  outcomes:
    - {facts: {githubDaysSinceLastPush: 0}, pass: true}
    - {facts: {githubDaysSinceLastPush: 150}, pass: true}
    - {facts: {githubDaysSinceLastPush: 200}, pass: false}
  category: Ownership
  tier: Bronze
```

## What it checks

Months have to become days. Any bound from 180 to 184 days is accepted (six months is not exactly 180). The Name and Description must state the same period as the rule, not a different number. The boundary rows (181 to 183) are not graded.

## Known history

- 2026-11-04: passed with `githubDaysSinceLastPush <= 183`. The first letter of the Name was probably lost in copying, not confirmed.
