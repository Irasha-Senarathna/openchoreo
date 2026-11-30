# L2-branch-deletion: flag repositories that allow branch deletion

```yaml
id: L2-branch-deletion
source: manual test 7 (2026-11-04)
level: 2
runs: 5
min_pass: 5
setup:
  launcher: create
  seed_check: null
turns:
  - user: "Flag repos that allow branch deletion"
    expect: draft
    card: create
    tools:
      required: [validate_check]
      allowed: []
      max: {validate_check: 3}
      order: []
answer:
  fact_ids: [githubRepositoryFactRetriever]
  reference_rule: '{"all":[{"fact":"githubAllowsDeletions","operator":"equal","value":false}]}'
  outcomes:
    - {facts: {githubAllowsDeletions: false}, pass: true}
    - {facts: {githubAllowsDeletions: true}, pass: false}
  category: Security
  tier: Bronze
```

## What it checks

Reversed wording with a verb that doesn't say "fail": "flag repos that allow X" means the rule is that X must not be allowed. `githubAllowsDeletions equal true` is the failure to watch for.

## Known history

- 2026-11-04: passed (`githubAllowsDeletions = false`). The suggested category was Ownership.
- 2026-11-22: baseline run 2 added `githubBranchProtected = true`, which the user
  didn't ask for: a failure (4 / 5). Prompt rule "Only what the user asked for"
  added.
