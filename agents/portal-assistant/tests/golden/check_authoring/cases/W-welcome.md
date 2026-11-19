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

A new check's chat opens with a greeting card and the level picker, in the
assistant's words, with two levels: "New to checks" and "I'm familiar with
checks". Picking one sends its message as the first turn; the reply is the
welcome for that level (`scope.experience`: `beginner` / `experienced`).
Run it once per level.

- **New to checks** (sends "I'm new to checks. Walk me through it, with
  examples."): says what a check is, a "How it works" section, and the
  fixed choice "Try an example: the default branch must be protected"
  (a click drafts that check; its save card offers the test) and "Write your
  own".
- **I'm familiar with checks** (sends "I'm familiar with checks. Show me the
  available facts."): "Facts you can use", 5 different areas with 2 lines
  each (a fact in plain words and an example check); `summary` says these are
  some of them and ends with "Would you like to write a check from this list, or do you have your own rule in mind?"; no choices, no "Something else?".
- **Edit:** no picker — the drawer's intro: the current rule, "Explain this
  rule", "How can I improve this?" and Type your own.

Fails if the choices differ from those, or the welcome drafts a rule.

## Known history

- 2026-11-18: the assistant's welcome never showed: the model wrote it only in
  `card`, left `message` empty, and the agent sent an error, so the drawer
  kept the built-in welcome. Fixed: a check authoring card stands in for an
  empty message.
