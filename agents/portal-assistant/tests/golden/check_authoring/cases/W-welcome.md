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
    shape: {max_choices: 2, no_rule: true}   # edit run: exactly the 3 options below
```

## What it checks

A check authoring chat first asks how the user wants to work (New to checks /
I know what I want / Expert), unless a level was picked before. After the
pick, the built-in welcome shows at once, then the assistant's own, written
for that level (`scope.experience`). Run it once per level.

- **New check:** one or two sentences on what it can do (draft from plain words,
  find the fact, test on a component, save as a draft or publish).
  - Beginner: says what a check is; choices "Help me write a security check"
    and "What is a check?".
  - Intermediate: short; one guiding choice and one concrete check
    ("Repos must be private").
  - Expert: one sentence; two concrete checks.
- **Edit:** what this check checks now, in plain words, and always the same
  three options, set by code: "Explain what this check tests", "Make this
  check stricter or add a condition", "Suggest ways to improve this check".

Fails if it lists facts, drafts a rule, or offers more than two suggestions
for a new check. Ticking options and pressing Send sends them as the first
message; the welcome is never part of the chat history.

## Known history

- 2026-11-18: the assistant's welcome never showed: the model wrote it only in
  `card`, left `message` empty, and the agent sent an error, so the drawer
  kept the built-in welcome. Fixed: a check authoring card stands in for an
  empty message.
