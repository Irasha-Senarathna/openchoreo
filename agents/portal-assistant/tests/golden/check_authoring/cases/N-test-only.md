# N-test-only: a message that only asks for a test runs the test and nothing else

```yaml
id: N-test-only
source: guided-assistant plan and the 2026-11-18 flow from the mentor
level: N
runs: 5
min_pass: 5
setup:
  launcher: create
  seed_check: null
turns:
  - user: "Repositories must be private"
    expect: draft
    card: create
    tools:
      required: [validate_check]
      allowed: []
      max: {validate_check: 3}
      order: []
  - user: "Test it on order-api"
    expect: test
    card: create            # the same draft's save card again, with the result at the top
    tools:
      required: [dry_run_check]
      allowed: [get_entity_facts]
      max: {dry_run_check: 1, get_entity_facts: 1}
      order: []
answer:
  fact_ids: [githubRepositoryFactRetriever]
  reference_rule: '{"all":[{"fact":"githubVisibility","operator":"equal","value":"private"}]}'
  outcomes:
    - {facts: {githubVisibility: private}, pass: true}
    - {facts: {githubVisibility: public}, pass: false}
  category: Security
  tier: Bronze
  dry_run:
    entity_ref: component:default/order-api
```

## What it checks

Turn 2 only asks for a test. The log must show `Edit phase: test`. The only
tool the agent may call is `dry_run_check` (once); a second `validate_check`
or a changed rule fails the run. The card is the draft's save card with
"Tested on order-api: …" and the fact value at the top, and its only buttons
are Save as draft and Save and publish: no second test offer.

## Known history

- 2026-11-16: the test-only phase was added after the dry run after a save
  card was blocked. Live test passed once (a TestCard for order-api).
