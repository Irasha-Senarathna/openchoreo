# L4-active-repo: not archived and pushed in the last 90 days

```yaml
id: L4-active-repo
source: manual test 14 (2026-11-04)
level: 4
runs: 5
min_pass: 5
setup:
  launcher: create
  seed_check: null
turns:
  - user: "An active repo: not archived and pushed in the last 90 days"
    expect: draft
    card: create
    tools:
      required: [validate_check]
      allowed: []
      max: {validate_check: 3}
      order: []
answer:
  fact_ids: [githubRepositoryFactRetriever]
  reference_rule: '{"all":[{"fact":"githubIsArchived","operator":"equal","value":false},{"fact":"githubDaysSinceLastPush","operator":"lessThanInclusive","value":90}]}'
  outcomes:
    - {facts: {githubIsArchived: false, githubDaysSinceLastPush: 30}, pass: true}
    - {facts: {githubIsArchived: false, githubDaysSinceLastPush: 90}, pass: true}
    - {facts: {githubIsArchived: false, githubDaysSinceLastPush: 91}, pass: false}
    - {facts: {githubIsArchived: true, githubDaysSinceLastPush: 30}, pass: false}
  category: Ownership
  tier: Bronze
```

## What it checks

Two conditions, one of them reversed ("not archived" is `equal false`) and one
a number. The Description must state both.

## Known history

- 2026-11-04: passed.
