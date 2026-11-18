# E-add-keeps-condition: "add repo must be private too" keeps branch protection

```yaml
id: E-add-keeps-condition
source: live test 2026-11-18 (the proposal dropped branch protection)
level: E
runs: 5
min_pass: 5
setup:
  launcher: edit
  seed_check:
    name: "Default branch must be protected"
    description: "Fails if the default branch is not protected"
    how_to_pass: ""
    fact_ids: [githubRepositoryFactRetriever]
    rule: '{"all":[{"fact":"githubBranchProtected","operator":"equal","value":true}]}'
turns:
  - user: "Make this check stricter"
    expect: step1            # or clarify: what should change?
    card: none
    tools: {required: [], allowed: [], max: {}, order: []}
  - user: "add repo must be private too"
    expect: step1            # both conditions, "Shall I add it, so both must pass?"
    card: none
    tools: {required: [], allowed: [], max: {}, order: []}
    shape: {keeps: [githubBranchProtected]}
  - user: "yes"
    expect: step2
    card: update
    tools:
      required: [validate_check]
      allowed: []
      max: {validate_check: 3}
      order: []
answer:
  fact_ids: [githubRepositoryFactRetriever]
  reference_rule: '{"all":[{"fact":"githubBranchProtected","operator":"equal","value":true},{"fact":"githubVisibility","operator":"equal","value":"private"}]}'
  outcomes:
    - {facts: {githubBranchProtected: true, githubVisibility: private}, pass: true}
    - {facts: {githubBranchProtected: true, githubVisibility: public}, pass: false}
    - {facts: {githubBranchProtected: false, githubVisibility: private}, pass: false}
```

## What it checks

"add … too" adds a condition: the proposal keeps branch protection and asks to
confirm both. If the model drops it anyway, the agent's code check
(`_drops_a_condition`) sends the reply back once; the agent log then shows
"Edit reply rewritten to keep the current conditions".
