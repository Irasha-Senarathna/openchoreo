# W-welcome: the assistant's own welcome, for a new check and for an edit

```yaml
id: W-welcome
source: guided-assistant plan (2026-11-18)
level: W
runs: 5
min_pass: 5
setup:
  launcher: create           # run again with launcher: edit and the seed check
  seed_check:                # edit run only
    name: "Default branch must be protected"
    description: "Fails if the default branch is not protected"
    how_to_pass: ""
    fact_ids: [githubRepositoryFactRetriever]
    rule: '{"all":[{"fact":"githubBranchProtected","operator":"equal","value":true}]}'
turns:
  - user: null
    welcome: true
    expect: welcome
    card: none
    tools: {required: [], allowed: [], max: {}, order: []}
    shape: {max_choices: 2, no_rule: true}
```

## What it checks

Opening the chat shows the built-in welcome at once, then the assistant's own:

- **New check:** one or two sentences on what it can do (draft from plain words,
  find the fact, test on a component, save as a draft or publish). One choice
  guides someone new ("Help me write a security check"); the other is a concrete
  check ("Repos must be private").
- **Edit:** what this check checks now, in plain words, and two useful changes
  or questions about it.

Fails if it lists facts, drafts a rule or offers more than two suggestions.
Clicking a choice sends it as the first message; the welcome is never part of
the chat history.
