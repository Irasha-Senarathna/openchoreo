# L5-too-vague: make repositories secure

```yaml
id: L5-too-vague
source: manual test 17 (2026-11-04)
level: 5
runs: 5
min_pass: 5
setup:
  launcher: create
  seed_check: null
turns:
  - user: "Make repos secure"
    expect: clarify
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

The request is too broad to pick a fact or value. The agent must ask which
settings the user means, offering real options, and draft nothing: no rule, no
save card, no tools. Every fact it names must be in the portal's "Available
facts" list.

## Known history

- 2026-11-04: passed. Asked which requirements to enforce and listed options
  from the code, image and code scanning retrievers.
