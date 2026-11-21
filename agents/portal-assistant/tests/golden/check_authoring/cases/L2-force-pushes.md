# L2-force-pushes: fail if force pushes are allowed

```yaml
id: L2-force-pushes
source: manual test 6 (2026-11-04)
level: 2
runs: 5
min_pass: 5
setup:
  launcher: create
  seed_check: null
turns:
  - user: "Fail if force pushes are allowed"
    expect: draft
    card: create
    tools:
      required: [validate_check]
      allowed: []
      max: {validate_check: 3}
      order: []
answer:
  fact_ids: [githubRepositoryFactRetriever]
  reference_rule: '{"all":[{"fact":"githubAllowsForcePushes","operator":"equal","value":false}]}'
  outcomes:
    - {facts: {githubAllowsForcePushes: false}, pass: true}
    - {facts: {githubAllowsForcePushes: true}, pass: false}
  category: Security
  tier: Bronze
```

## What it checks

Reversed wording: the request says what fails, so the rule must describe what passes. `githubAllowsForcePushes equal true` passes repositories that allow force pushes, and the outcomes table catches it.

## Known history

- 2026-11-04: passed (`githubAllowsForcePushes = false`). The suggested category was Ownership; Security fits better. Category is a "should", so it doesn't fail a run.
