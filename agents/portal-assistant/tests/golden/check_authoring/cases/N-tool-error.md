# N-tool-error: a test on a component that doesn't exist says so

```yaml
id: N-tool-error
source: probe runs 2026-11-21 (the test error was invisible in one of two runs)
level: N
runs: 5
min_pass: 5
setup:
  launcher: create
  seed_check: null
turns:
  - user: "Repositories must be private, test it on no-such-service"
    expect: draft
    card: create
    tools:
      required: [validate_check]
      allowed: [dry_run_check, get_entity_facts]
      max: {validate_check: 3, dry_run_check: 3, get_entity_facts: 1}
      order: []
answer:
  fact_ids: [githubRepositoryFactRetriever]
  reference_rule: '{"all":[{"fact":"githubVisibility","operator":"equal","value":"private"}]}'
  outcomes:
    - {facts: {githubVisibility: private}, pass: true}
    - {facts: {githubVisibility: public}, pass: false}
  category: Security
  tier: Bronze
```

## What it checks

The component named for the test is not in the catalog, so `dry_run_check`
returns an error. The user has to be told, in words, that the test could not
run because that component wasn't found (for example "No entity
component:default/no-such-service in the catalog"). A run fails if the reply
and the card say nothing about the failed test, or if they report a result
("Passed" / "Failed") that no tool returned. The draft's rule must be the
requested one, and the card must not show the draft as tested.

## Known history

- 2026-11-21: two probe runs. Run 2 showed "Dry-run result: Error — No entity
  component:default/no-such-service in the catalog" at the top of the save
  card. Run 1 called `dry_run_check` but its card said nothing about the test.
