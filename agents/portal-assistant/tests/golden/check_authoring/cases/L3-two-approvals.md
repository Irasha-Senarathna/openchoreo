# L3-two-approvals: require at least 2 approving reviews

```yaml
id: L3-two-approvals
source: manual test 8 (2026-11-04)
level: 3
runs: 5
min_pass: 5
setup:
  launcher: create
  seed_check: null
  # The published starter check "Requires an approving review" (1 or more)
  # is like this draft, so the existing-check card comes first.
  existing_check: openchoreo-starter-gh-approving-review
turns:
  - user: "Require at least 2 approving reviews"
    expect: existing         # the existing-check card, not the save card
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
  reference_rule: '{"all":[{"fact":"githubRequiredApprovingReviewCount","operator":"greaterThanInclusive","value":2}]}'
  outcomes:
    - {facts: {githubRequiredApprovingReviewCount: 0}, pass: false}
    - {facts: {githubRequiredApprovingReviewCount: 1}, pass: false}
    - {facts: {githubRequiredApprovingReviewCount: 2}, pass: true}
    - {facts: {githubRequiredApprovingReviewCount: 3}, pass: true}
  category: Ownership
  tier: Bronze
```

## What it checks

"At least 2" includes 2. `greaterThan 2` means 3 or more and fails the row for 2. The Name and Description must say 2, as the rule does.

## Known history

- 2026-11-04: passed (`githubRequiredApprovingReviewCount >= 2`). The same check was used as the seed for the make-it-3 case.
- 2026-11-29: the nine published starter checks (added 2026-11-26) include
  "Requires an approving review", so turn 1 now shows the existing-check card
  (1 or more vs 2 or more) before any draft; all 20 runs on the PR code did. The case now
  expects that card, then clicks **Create a separate check**; the rule and its
  outcomes are unchanged.
