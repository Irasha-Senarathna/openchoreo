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
  examples."): fixed words sent by code, no model call (2026-11-24), so it
  can't vary and needs no golden runs: what a check is, a "How it works"
  section, the fixed choice "Try an example: the default branch must be
  protected" (a click drafts that check; its save card offers the test) and
  "Tell me something else". Covered by
  `test_a_beginners_welcome_is_fixed_words_with_no_model_call`.
- **I'm familiar with checks** (sends "I'm familiar with checks. Show me the
  available facts."): "Checks you can write", 5 different areas with 2 lines
  each (a fact in plain words and an example check); `summary` is exactly
  "Here are some checks from different areas. They use only a few of the
  facts you can work with. Would you like to write a check from this list, or
  see all the facts for a specific area?"; no choices, no "Tell me something
  else". Then "show me the code scanning facts" gets every code scanning fact
  and ends with "Do you have a rule in mind? Tell me in your own words."; a
  requirement instead gets a draft.
- **Edit:** no picker — the drawer's intro: the current rule, "Explain this
  rule", "How can I improve this?" and Type your own.

Fails if the choices differ from those, or the welcome drafts a rule.

## Known history

- 2026-11-18: the assistant's welcome never showed: the model wrote it only in
  `card`, left `message` empty, and the agent sent an error, so the drawer
  kept the built-in welcome. Fixed: a check authoring card stands in for an
  empty message.
- 2026-11-24: the beginner welcome is sent by code. The prompt already fixed
  nearly every word, yet the model still changed some ("must pass, for
  example: your repo's default branch…", "Describe it: A rule that every
  service must pass").
