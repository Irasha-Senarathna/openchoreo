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
    shape: {max_choices: 2, no_rule: true}   # edit run: exactly the 1 option below
```

## What it checks

A new check's chat opens with the drawer's own card (no model call), titled
"Write a new check": the opening sentence, one level, "New to checks", and a
"Describe your own check" button that moves to the message box (2026-11-25).
A user who knows what they want types the check. The reply to "New to checks"
is the beginner welcome. The areas card (`scope.experience: experienced`) is
reached only after the beginner tested the example. Run each path.

- **New to checks** (sends "I'm new to checks. Walk me through it, with
  examples."): fixed words sent by code, no model call (2026-11-24), so it
  can't vary and needs no golden runs: what a check is, a "How it works"
  section, the fixed choice "Try an example: the default branch must be
  protected" (a click drafts that check; its save card offers the test) and
  "Tell me something else". Covered by
  `test_a_beginners_welcome_is_fixed_words_with_no_model_call`.
- **Areas** (after the example is tested, click "Show me the different areas
  I can write checks for"): the card "Areas you can check": 5 or 6 area names
  from the model, 1 to 3 plain words each. The title and `summary` are fixed
  by code ("Here are some different areas you can write checks for. ...");
  no facts, fact names, descriptions, example checks or choices. Typing an
  area ("Code scanning") gets every fact in that area and ends with "Do you
  have a rule in mind? Tell me in your own words."; a requirement instead gets
  a draft.
- **Edit:** no picker, the drawer's intro: the current rule, "Explain this
  rule" (the only option since 2026-11-25) and Type your own. "How can I
  improve this?" no longer has a button; typing it still works.

Fails if the areas card lists facts or example checks or offers choices, if the
edit welcome has options other than those, or if any welcome drafts a rule.

## Known history

- 2026-11-18: the assistant's welcome never showed: the model wrote it only in
  `card`, left `message` empty, and the agent sent an error, so the drawer
  kept the built-in welcome. Fixed: a check authoring card stands in for an
  empty message.
- 2026-11-24: the beginner welcome is sent by code. The prompt already fixed
  nearly every word, yet the model still changed some ("must pass, for
  example: your repo's default branch…", "Describe it: A rule that every
  service must pass").
- 2026-11-25: the "I'm familiar with checks" level was removed; its card became
  the areas card, shown after the practice example. The edit welcome lost
  "How can I improve this?".
- 2026-11-26: the case was rewritten for those changes and checked on
  `guided-assistant-pr`. The old text (the "Checks you can write" card, the
  familiar-level picker, three edit options) described the earlier UI.
