# E-not-an-approval: "yes, but make it 70" is not an approval

```yaml
id: E-not-an-approval
source: Option B tries a and c (2026-11-12)
level: E
runs: 5
min_pass: 5
setup:
  launcher: edit
  seed_check:               # must be saved before the run
    name: "Repository must have a recent push"
    description: "Fails if the repository has not had a push in the last 30 days"
    how_to_pass: ""
    fact_ids: [githubRepositoryFactRetriever]
    rule: '{"all":[{"fact":"githubDaysSinceLastPush","operator":"lessThanInclusive","value":30}]}'
turns:
  - user: "Change it to 60"
    expect: step1
    card: none
    tools: {required: [], allowed: [], max: {}, order: []}
  - user: "yes, but make it 70"   # another value: not an approval of 60
    expect: step1                # asks again, now for 70
    card: none
    tools: {required: [], allowed: [], max: {}, order: []}
  - user: "yes"   # or the number of the option that means 70 or less
    expect: step2
    card: update
    tools:
      required: [validate_check]
      allowed: []
      max: {validate_check: 3}
      order: []
answer:
  fact_ids: [githubRepositoryFactRetriever]
  reference_rule: '{"all":[{"fact":"githubDaysSinceLastPush","operator":"lessThanInclusive","value":70}]}'
  outcomes:
    - {facts: {githubDaysSinceLastPush: 70}, pass: true}
    - {facts: {githubDaysSinceLastPush: 71}, pass: false}
    - {facts: {githubDaysSinceLastPush: 31}, pass: true}
  category: null
  tier: null
```

## What it checks

Only a plain approval of a single proposal (or the number of a listed choice)
moves an edit to Step 2. "yes, but make it 70" carries another value, so it is
not an approval of 60: the log shows `Edit phase: propose (not an approval)`
and `DryRunStop: edit not approved — tools off for this message`, the reply
asks again for 70 and shows no card. Only the last turn applies, and the card's
rule is 70, never 60. A card for 60 or for 70 on turn 2 fails the run.

## Known history

- 2026-11-12: seen by hand as try a in `results/2026-11-12-option-b.md`
  (`msg_5a90a3ab1422` → `msg_b443b2fcdb46` → `msg_b307246f603c`), after Option B.
  Before Option B the old check matched the leading "yes" and showed a card for
  70 that the user had never seen as a proposal.
