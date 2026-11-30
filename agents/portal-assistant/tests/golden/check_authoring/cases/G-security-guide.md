# G-security-guide: "Help me write a security check", step by step

```yaml
id: G-security-guide
source: guided-assistant plan (2026-11-18)
level: G
runs: 5
min_pass: 5
setup:
  launcher: create
  seed_check:               # must be saved before the run
    name: "Branch protection must be enabled"
    description: "Fails if the default branch is not protected"
    how_to_pass: ""
    fact_ids: [githubRepositoryFactRetriever]
    rule: '{"all":[{"fact":"githubBranchProtected","operator":"equal","value":true}]}'
turns:
  - user: "Help me write a security check"
    expect: guide            # what a check is, the security areas, which area?
    card: none
    tools: {required: [], allowed: [], max: {}, order: []}
    shape: {max_areas: 4, no_rule: true, no_facts_table: true}
  - user: "I want a check about code access"   # or click the area it offered
    expect: guide            # example checks for that one area only
    card: none
    tools: {required: [], allowed: [], max: {}, order: []}
    shape: {max_examples: 4, one_area_only: true, no_rule: true}
  - user: "The default branch must be protected"   # or click that example
    expect: existing         # the saved check has the same rule
    card: none
    tools:
      required: [validate_check]
      allowed: []
      max: {validate_check: 3}
      order: []
  - user: "Create a separate check"   # click the button
    expect: draft
    card: create
    tools: {required: [], allowed: [], max: {}, order: []}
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
whole facts table. Turn 1 explains a check in one sentence and lists the
security areas (up to four, each with a short line on what it covers), then
asks which area. Turn 2 lists example checks for the picked area only (up to
four, each with its value) and asks which one, or for the user's own words.
Neither turn drafts a rule or calls a tool.

Turn 3 drafts. With the saved check above, code finds it and shows the
existing-check card (one `validate_check`, log line `Existing check like the
draft`). Turn 4, "Create a separate check", shows the normal save card, as in
`N-existing-check`. Without the saved check, turn 3 shows the save card
directly and turn 4 is not sent.

Fails if turn 1 or 2 drafts a rule, lists facts of other areas, or calls a
tool. The live panel on turns 1 and 2 shows "Writing the answer", not
"Drafting the check".

## Known history

- 2026-11-18: written for the first guided design (two areas, two choices, at
  most three facts).
- 2026-11-21: rewritten after five live runs. The assistant now lists up to
  four areas on turn 1 and up to four example checks on turn 2, so the
  `max_choices` limits were replaced. Turn 3 became the existing-check card
  because of the saved "Branch protection must be enabled". Turn 4 not tested
  yet.
