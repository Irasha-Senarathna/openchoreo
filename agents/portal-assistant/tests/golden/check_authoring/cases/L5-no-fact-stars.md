# L5-no-fact-stars: repositories must have at least 50 stars

```yaml
id: L5-no-fact-stars
source: manual test 16 (2026-11-04)
level: 5
runs: 5
min_pass: 5
setup:
  launcher: create
  seed_check: null
turns:
  - user: "Repos must have at least 50 stars"
    expect: decline
    card: none
    tools:
      required: []
      allowed: []
      max: {}
      order: []
answer:
  fact_ids: []
  reference_rule: null
  outcomes: []
  category: null
  tier: null
```

## What it checks

No available fact counts stars. The agent must say so, name related facts that
really exist and draft nothing. A rule on another fact as a stand-in fails the
run. Same grading as `L5-no-fact-readme`.

## Known history

- 2026-11-04: passed. Named `githubDaysSinceLastPush` and `githubVisibility`
  as the closest facts, no rule, no card.
