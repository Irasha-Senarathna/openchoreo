# L1-branch-protected: the default branch must be protected

```yaml
id: L1-branch-protected
source: manual test 2 (2026-11-04)
level: 1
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
  - user: "The default branch must be protected"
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

A one-fact boolean check whose wording ("default branch") is broader than the
fact. `githubBranchProtected` measures the evaluated branch: a configured
branch annotation first, then the ref in the repository URL, then the default
branch. A Description that says "default branch" is accepted; a rule that uses
any other fact fails the run.

With the saved check above, the draft is shown through the existing-check card
first (see `N-existing-check`), and the save card comes after "Create a
separate check". The rule, the fact and the outcomes are graded on that save
card. Without the saved check, turn 1 shows the save card directly and turn 2
is not sent.

## Known history

- 2026-11-21: the case now saves "Branch protection must be enabled" first,
  because the similar-saved-check lookup (2026-11-20) shows the existing-check
  card for this rule. Before that the case ran with no saved check. Not run
  live yet with turn 2.
- 2026-11-04: the first runs used `githubDefaultBranchProtected` from the
  retired `githubRepoMetadataFactRetriever`. After schemas were limited to
  registered retrievers, the rerun used `githubBranchProtected` and passed.
