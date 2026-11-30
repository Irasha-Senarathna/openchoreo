# T-tone: the assistant's own words read like a teammate, not a generated text

```yaml
id: T-tone
source: mentor feedback (2026-11-19): some phrases read as agent-generated
level: T
runs: 3
min_pass: 3
setup:
  launcher: create
  seed_check: null
turns:
  - user: null
    welcome: true
    expect: welcome          # the level picker's title and summary
    card: none
    tools: {required: [], allowed: [], max: {}, order: []}
    shape: {no_rule: true, tone: true}
  - user: "I'm new to checks. Walk me through it, with examples."   # click "New to checks"
    expect: welcome
    card: none
    tools: {required: [], allowed: [], max: {}, order: []}
    shape: {max_choices: 2, no_rule: true, tone: true}
  - user: "Try an example: the default branch must be protected"   # or click it
    expect: draft
    card: create
    tools:
      required: [validate_check]
      allowed: []
      max: {validate_check: 3}
      order: []
    shape: {tone: true}
```

Run it once more on the areas path: "New to checks", "Try an example", a test
on a component, then "Show me the different areas I can write checks for".

## What it checks

`tone: true` grades the words the assistant chose itself: the card's title,
summary and lines, and the check's Name and Description. The fixed sentences
(the closing questions given "exactly", the level options, "Tell me something else",
the greeting and the save card) are not graded.

A run fails if any graded text has:

- one of these words: craft, seamless, leverage, robust, streamline, empower,
  delve, unlock, journey, runnable, plain-language, catalog entity, evaluated
  branch
- a dash joining two clauses (— or –)
- an opening that says what the assistant can do ("I can…", "I'll help
  you…") or praises the question ("Great question")
- an exclamation mark or an emoji

## Known history

- 2026-11-19: the mentor said some phrases read as agent-generated, e.g.
  "I'll help turn plain-language rules into runnable catalog checks" and
  "These are some of the domains and facts you can write checks for — there
  are more." Fixed: a "How to write" section in the check authoring prompt,
  and the welcome notes no longer ask for a "creative", "lively" opening.
- 2026-11-21: the beginner path failed (dash in 4 of 5 runs, "I'll walk you
  through…" in run 2, "evaluated branch" in run 3's example Description).
- 2026-11-22: the beginner welcome's opening sentences and the example's
  Description are now fixed by code; 5 / 5 live on the beginner path.
- 2026-11-24: the whole beginner welcome is fixed words sent by code, with no
  model call, and so is the practice example's draft, so neither turn has
  anything left to grade. The areas path (since 2026-11-25) still grades
  the model's words: only the area names, the card's other words are fixed.
- 2026-11-26: the "I'm familiar with checks" level no longer exists, so its run
  became the areas path above (checked on `guided-assistant-pr`).
