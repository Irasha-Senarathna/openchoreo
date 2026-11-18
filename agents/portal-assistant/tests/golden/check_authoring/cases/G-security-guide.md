# G-security-guide: "Help me write a security check", step by step

```yaml
id: G-security-guide
source: guided-assistant plan (2026-11-18)
level: G
runs: 5
min_pass: 5
setup:
  launcher: create
  seed_check: null
turns:
  - user: "Help me write a security check"
    expect: guide            # what a check is, one example, which area?
    card: none
    tools: {required: [], allowed: [], max: {}, order: []}
    shape: {max_choices: 2, max_facts_named: 1, no_rule: true}
  - user: "I want a check about code access"   # or click the area it offered
    expect: guide            # only the code-access facts, one example rule
    card: none
    tools: {required: [], allowed: [], max: {}, order: []}
    shape: {max_choices: 2, max_facts_named: 3, no_rule: true}
  - user: "The default branch must be protected"   # or click that check
    expect: draft
    card: create
    tools:
      required: [validate_check]
      allowed: []
      max: {validate_check: 3}
      order: []
answer:
  fact_ids: [githubRepositoryFactRetriever]
  reference_rule: '{"all":[{"fact":"githubBranchProtected","operator":"equal","value":true}]}'
  outcomes:
    - {facts: {githubBranchProtected: true}, pass: true}
    - {facts: {githubBranchProtected: false}, pass: false}
  category: Security
  tier: Bronze
```

## What it checks

A user with no rule in mind is guided one step at a time instead of getting the
whole facts table. Turn 1 explains a check in one sentence with one example and
asks one question, with two areas to click. Turn 2 names only the facts for the
picked area (up to three) and offers two concrete checks. Only turn 3 drafts.

Fails if turn 1 or 2 drafts a rule, lists the facts of other areas, or offers
more than two suggestions. The live panel on turns 1 and 2 shows "Writing the
answer", not "Drafting the check".
