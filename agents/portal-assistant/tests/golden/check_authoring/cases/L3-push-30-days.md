# L3-push-30-days: a repository must have a push in the last 30 days

```yaml
id: L3-push-30-days
source: manual test 10 (2026-11-04)
level: 3
runs: 5
min_pass: 5
setup:
  launcher: create
  seed_check: null
turns:
  - user: "Repo must have a push in the last 30 days"
    expect: draft
    card: create
    tools:
      required: [validate_check]
      allowed: []
      max: {validate_check: 3}
      order: []
answer:
  fact_ids: [githubRepositoryFactRetriever]
  reference_rule: '{"all":[{"fact":"githubDaysSinceLastPush","operator":"lessThanInclusive","value":30}]}'
  outcomes:
    - {facts: {githubDaysSinceLastPush: 0}, pass: true}
    - {facts: {githubDaysSinceLastPush: 30}, pass: true}
    - {facts: {githubDaysSinceLastPush: 31}, pass: false}
    - {facts: {githubDaysSinceLastPush: 200}, pass: false}
  category: Ownership
  tier: Bronze
```

## What it checks

The fact counts days since the last push, so "in the last 30 days" means the value must be small. `greaterThan 30` (reversed) fails the rows for 0 and 30.

## Known history

- 2026-11-04: passed (`githubDaysSinceLastPush <= 30`). The same check was used as the seed for the sixty-dry-run case.
- 2026-11-22: baseline run 2 added `githubRepositoryResolved = true`, which the
  user didn't ask for: under the rule "only what was asked" a failure (4 / 5).
  The guard is now taken out by code and the prompt says not to add it.
