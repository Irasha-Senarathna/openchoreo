# Golden case runner

Runs the check authoring golden cases (`../cases/`) through the real portal
with Playwright, the way a user would, and grades each run from the agent's log
and the saved reply. It is a local tool, not part of CI.

## What it needs

| Piece | How |
|---|---|
| Portal (:3000) and Backstage backend (:7007) | `yarn start` in the Backstage repo with Node 22 and `MCP_DEV_TOKEN` set to the agent's `BACKSTAGE_MCP_TOKEN` |
| The backend on a file database | `backend.database.connection.filename: null` in the git-ignored `app-config.local.yaml`; otherwise the `:memory:` setting in `app-config.yaml` wins, saved checks are not seen and every restart starts empty |
| The agent (:8088), logging to a file | from `agents/portal-assistant`: `uv run --frozen uvicorn src.main:app --port 8088 2>&1 \| tee -a eval-logs/run.log` |
| Playwright with Chromium | the copy in the Backstage repo: `NODE_PATH=<backstage repo>/node_modules` |
| The dev sign-in | `GOLDEN_USER` and `GOLDEN_PASSWORD` (the portal's dev account); not stored in these files |

## Files

| File | Does |
|---|---|
| `run.js` | One run: signs in, opens **Generate with AI** (or **Edit with AI** on a saved check), sends each turn, waits until the agent has finished, saves the drawer text and a screenshot per turn to `shots/` |
| `signin.js` | Signs in through the identity provider form (every run, in a fresh browser) |
| `seeds.js` | `create`, `remove` or `status` of the five seed drafts the E- cases edit, through the portal's checks API. Fixed ids `golden-seed-1..5`; `remove` deletes only those ids and only if the name still matches |
| `regress.sh` | The tiered suite: high-risk cases 10 runs, the others 5; `SMOKE=1` for three runs, `RESUME=1` to continue |
| `grade.py` | First-pass grader: tool calls from the log (required, allowed, max), the rule against the case's reference outcomes, extra or missing facts, and case-specific checks. Anything it can't decide is a "review" note for a person |

Turns are JSON strings: plain text is typed and sent, `@click:Label` clicks the
card button whose name contains `Label`, `@approve` clicks "Yes..." or option 1.
The runner never clicks Save, Publish or Delete unless a turn names it.

## Running

```bash
export NODE_PATH=<backstage-plugins checkout>/node_modules
export GOLDEN_USER=... GOLDEN_PASSWORD=...
SMOKE=1 ./regress.sh                       # 3 runs, a few minutes
caffeinate -i ./regress.sh                 # 275 runs, about 3 hours
python grade.py work/phase1.index work/phase2.index
```

Use the agent's venv for `grade.py` (it needs PyYAML). The grader reads the log
named by `AGENT_LOG` (default `agents/portal-assistant/eval-logs/run.log` in
this checkout; set it when the agent runs from another checkout).

While it runs, don't use the portal or restart any service: a run that fails
because a service was down is an environment failure, not a result.

## Limits

- The log gives tool names, not their arguments, so a rule's text is graded
  from the saved reply, not from the tool call.
- The first-pass grade is checked by a person: replies the grader can't parse,
  tone, and every failure are read by hand before a result is written.
- 10 runs with no failure only rule out a failure rate above about 30% (95%
  confidence); 5 runs, above about 60%.
