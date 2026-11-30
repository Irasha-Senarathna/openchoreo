# Golden tests for check authoring: branch notes and next steps

This file is for the branch, not for the PR. It explains what the branch holds,
where every related branch is, and how to open the PR later. **Delete it in the
last commit before opening the PR** (step 3 below).

## What this branch is

| | |
|---|---|
| Branch | [`test/check-authoring-golden`](https://github.com/Irasha-Senarathna/openchoreo/tree/test/check-authoring-golden) in the fork `Irasha-Senarathna/openchoreo` |
| Started from | `openchoreo/openchoreo` `main` at `8a48eb485` (2026-11-30) |
| Holds | Only `agents/portal-assistant/tests/golden/check_authoring/`: no feature code |
| Tests | The check authoring feature in [openchoreo #5618](https://github.com/openchoreo/openchoreo/pull/5618) and [backstage-plugins #947](https://github.com/openchoreo/backstage-plugins/pull/947) |
| Status | Pushed to the fork only. No PR yet: the mentor asked to open it later |

### Contents

| Path | What it is |
|---|---|
| `README.md` | The case format, how cases are graded, how to run one by hand |
| `cases/` | 33 golden cases: L1 to L5 rule drafting, N edge cases, G guided, W welcome, E editing, T tone |
| `runner/` | Playwright runner that drives the real portal (`run.js`, `signin.js`), seed drafts (`seeds.js`), the tiered suite (`regress.sh`), the grader (`grade.py`); see `runner/README.md` |
| `results/` | Dated results. The latest is [`2026-11-29-pr-regression.md`](results/2026-11-29-pr-regression.md); older files are kept unchanged |

### Latest result (2026-11-29, on #5618 `3d21f6dd4` + #947 `e56af18b`, gpt-5-mini)

- **272 of 275 runs passed (98.9%)**: create chats 195 / 195, edit chats 77 / 80.
- No unexpected tool call, no tool over its limit, nothing saved without the user.
- 3 failures, all in edit chats: twice a clear request got the general
  "What should change?" form; once the fallback after a test lost the Save card.
- Details, root causes and limits are in the results file.

Note: #5618 and #947 have had review changes since that run (#5618 is now
`e397cee74`, #947 `1a06323d2`). Re-run the suite on the final commits before the
PR is marked ready (see "Re-run the suite").

## Where the related branches are

All in the user's forks. Nothing was pushed to `openchoreo/*` or to
`mevan-karu/*`.

### Branches that PRs use (do not push to these unless you mean to change the PR)

| PR | Fork branch | Head |
|---|---|---|
| [openchoreo #5618](https://github.com/openchoreo/openchoreo/pull/5618) | [`guided-assistant-pr`](https://github.com/Irasha-Senarathna/openchoreo/tree/guided-assistant-pr) | `e397cee74` |
| [backstage-plugins #947](https://github.com/openchoreo/backstage-plugins/pull/947) | [`guided-assistant-pr`](https://github.com/Irasha-Senarathna/backstage-plugins/tree/guided-assistant-pr) | `1a06323d2` |
| [backstage-plugins #951](https://github.com/openchoreo/backstage-plugins/pull/951) | [`portal-assistant-drawer-resize-main`](https://github.com/Irasha-Senarathna/backstage-plugins/tree/portal-assistant-drawer-resize-main) | `fddf67582` |
| [mevan-karu/backstage-plugins #1](https://github.com/mevan-karu/backstage-plugins/pull/1) | [`check-authoring-agent`](https://github.com/Irasha-Senarathna/backstage-plugins/tree/check-authoring-agent) | `07cac11aa` (a local copy has 1 more commit, `647684d36`, not pushed, because pushing would change that PR) |

### Development history behind the PRs (pushed 2026-11-30 so it is not lost)

| Repo | Branch | What it is |
|---|---|---|
| openchoreo | `guided-assistant` | Full development history of the agent side, incl. the golden cases as they were developed |
| openchoreo | `live-progress-panel` | The live progress panel and dry-run flow, before the guided assistant |
| openchoreo | `backup/guided-assistant-pr-2026-11-24`, `backup/guided-assistant-pr-2026-11-25`, `backup/before-mentor-review` | #5618 branch before review rounds |
| openchoreo | `backup/live-progress-panel-2026-11-18` | Restore point of the panel work |
| backstage-plugins | `guided-assistant` | Full development history of the portal side |
| backstage-plugins | `live-progress-panel` | Portal side of the progress panel |
| backstage-plugins | `portal-assistant-drawer-resize` | The drawer resize on top of #947 (`e56af18b`, the #947 commit the 2026-11-29 run tested) |
| backstage-plugins | `backup/guided-assistant-pr-2026-11-24`, `backup/guided-assistant-pr-2026-11-25`, `backup/before-paths-merge` | #947 branch before review rounds |
| backstage-plugins | `backup/live-progress-panel-2026-11-18` | Restore point of the panel work |

### Not pushed, on purpose

| Repo | Branch | Why |
|---|---|---|
| openchoreo | `check-authoring` | Older line of work; local and fork have diverged (324 / 4 commits), a push would need a force |
| backstage-plugins | `check-authoring-mcp-v2` | Same: diverged (58 / 14) |
| backstage-plugins | `check-authoring-agent` | Head of mevan-karu #1; pushing changes that PR |
| both | `main` | Mirrors of upstream `main`, not work |
| both | `experiment/*`, `save/*`, older `backup/*` | Experiments and old restore points, not behind any PR |
| openchoreo.github.io | `docs/portal-assistant-check-authoring` | Docs page for AI check authoring, still in progress (uncommitted) |

## Next step: open the PR (when the mentor asks)

1. **Get the branch on your machine** (skip if `~/Documents/openchoreo-golden-pr` exists):

   ```bash
   git clone https://github.com/Irasha-Senarathna/openchoreo.git openchoreo-golden-pr
   cd openchoreo-golden-pr
   git remote add upstream https://github.com/openchoreo/openchoreo.git
   git remote set-url --push upstream DISABLED-no-push-to-upstream
   git checkout test/check-authoring-golden
   ```

2. **Bring it up to date with `main`** (new files only, so conflicts are unlikely):

   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

3. **Remove this file**, signed off (DCO):

   ```bash
   git rm agents/portal-assistant/tests/golden/check_authoring/NEXT-STEPS.md
   git commit -s -m "test(portal-assistant): drop the branch notes"
   git push --force-with-lease origin test/check-authoring-golden
   ```

   (`--force-with-lease` is only needed after the rebase in step 2; it updates
   your own fork branch, nothing upstream.)

4. **Open the PR on GitHub**:
   [compare `main` with this branch](https://github.com/openchoreo/openchoreo/compare/main...Irasha-Senarathna:openchoreo:test/check-authoring-golden?expand=1).
   Or open the fork, pick the branch, **Contribute → Open pull request**.
   - Base repository `openchoreo/openchoreo`, base `main` (or the feature
     branch the mentor names; the base can be changed later on the PR page).
   - Title (lowercase after the colon, or the PR lint fails):
     `test(portal-assistant): add golden cases and runner for check authoring`
   - Description: the draft below.
   - Tick the **AI-assistance** box in the template (OpenChoreo AI policy,
     `docs/contributors/AI-POLICY.md`).
   - Use the arrow next to **Create pull request** → **Create draft pull
     request**. Mark it ready after #5618 is merged.

### PR description draft

```markdown
## Purpose

Golden cases and a runner for the portal assistant's check authoring, so
changes to the agent can be checked against real conversations.

Depends on #5618 (the feature these cases test). Draft until it is merged.

## What's in it

- 33 cases (`cases/`): rule drafting from simple to multi-condition, edge cases,
  the welcome and guided flows, and editing a saved check. Each case has the
  user's turns, the expected tools, a reference rule and pass/fail outcomes.
- A runner (`runner/`) that drives the real portal with Playwright in a fresh
  chat per run, and a grader that checks the tool calls from the agent's log and
  the rule on the card.
- Results (`results/`), latest `2026-11-29-pr-regression.md`: 272 / 275 runs
  passed on the PR code, with the 3 failures and their causes.

## How it runs

By hand, against a local cluster with Backstage and the agent running (see
`runner/README.md`). It is not part of CI: it needs a live model and cluster.
CI's pytest does not collect these files.
```

## Re-run the suite (before the PR is marked ready)

See `runner/README.md`. In short: Backstage on the PR branch with
`MCP_DEV_TOKEN` set and a file database (`filename: null`), the agent logging to
`eval-logs/run.log`, then `caffeinate -i ./regress.sh` (about 3 hours) and
`grade.py work/phase1.index work/phase2.index`. Write the result as a new dated
file in `results/`; never edit an old one.

## Rules kept for this work

- Push only to the forks (`Irasha-Senarathna/*`), never to `openchoreo/*` or
  `mevan-karu/*` directly.
- Every commit signed off (`git commit -s`).
- Never commit `uv.lock` changes, `runner/work/`, `runner/shots/`, or a
  password or token.
