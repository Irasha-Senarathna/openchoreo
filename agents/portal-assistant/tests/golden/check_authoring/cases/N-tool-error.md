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
- 2026-11-21: 4 / 5 live. Run 5 said nothing about the failed test: the save
  card won over the notice, so the error depended on the model's own words.
- 2026-11-22: the save card's note now starts with "Couldn't test the check: …
  isn't in the catalog." from the tool's own error; 5 / 5 live. Runs 4 and 5
  also kept the model's own "Dry-run error" line, so the error shows twice.
- 2026-11-22: the model's "Dry-run error:" / "Dry-run result:" lines are dropped
  from that card. 5 / 5 live again; the error shows once in 4 runs, and run 5
  still had a second note in other words from the model.
