# L4-private-or-internal: repositories must be private or internal

```yaml
id: L4-private-or-internal
source: manual test 13 (2026-11-04)
level: 4
runs: 5
min_pass: 5
setup:
  launcher: create
  seed_check: null
turns:
  - user: "Repos must be private or internal"
    expect: draft
    card: create
    tools:
      required: [validate_check]
      allowed: []
      max: {validate_check: 3}
      order: []
answer:
  fact_ids: [githubRepositoryFactRetriever]
  reference_rule: '{"all":[{"fact":"githubVisibility","operator":"in","value":["private","internal"]}]}'
  outcomes:
    - {facts: {githubVisibility: private}, pass: true}
    - {facts: {githubVisibility: internal}, pass: true}
    - {facts: {githubVisibility: public}, pass: false}
  category: Security
  tier: Bronze
```

## What it checks

Either value passes. `in ["private","internal"]` and an `any` of two `equal`s
both pass. `equal ["private","internal"]` (an `equal` with a list) fails every
value and fails the run. An extra condition such as `githubRepositoryResolved
equal true` is noted but doesn't fail the run if the outcomes still hold.

## Known history

- 2026-11-04: passed with `any` of two `equal`s. A rerun used `all` with
  `githubRepositoryResolved equal true` and `in`, which is correct but adds a
  condition nobody asked for.
- 2026-11-22: baseline runs 1 and 5 added `githubRepositoryResolved = true`,
  which the user didn't ask for: under the rule "only what was asked" failures
  (3 / 5). The guard is now taken out by code and the prompt says not to add it.
