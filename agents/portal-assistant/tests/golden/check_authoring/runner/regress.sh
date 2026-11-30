#!/bin/bash
# Tiered run of the check authoring golden cases through the portal.
# High-risk cases run 10 times, the others 5, each in a fresh chat.
#
#   GOLDEN_USER=... GOLDEN_PASSWORD=... ./regress.sh
#   RESUME=1 ./regress.sh      continue an interrupted run (finished runs are skipped)
#   SMOKE=1  ./regress.sh      one run of three cases only
#
# Phase 1 needs no saved checks. Phase 2 (the E- cases) creates five seed drafts
# through seeds.js, runs, and removes them again (also if the script is stopped).
# Output: work/phase1.index and work/phase2.index (one line per run, read by
# grade.py), shots/ (reply text and screenshots of each run).
# Needs: the agent logging to eval-logs/run.log (see README.md).
cd "$(dirname "$0")" || exit 1
mkdir -p work
P1=work/phase1.index; P2=work/phase2.index
[ -n "$RESUME" ] || { : > $P1; : > $P2; }

# runC <index> <case> <runs> <turns json>
runC() { for n in $(seq 1 "$3"); do grep -q "^$2 run $n: OK" "$1" && continue; echo "$2 run $n: $(node run.js "$2-g$n" create "$4" 2>&1 | tail -1) date=$(date +%F)" >> "$1"; done; }
# runE <index> <case> <runs> <turns json> <check name>
runE() { for n in $(seq 1 "$3"); do grep -q "^$2 run $n: OK" "$1" && continue; echo "$2 run $n: $(node run.js "$2-g$n" edit "$4" "$5" 2>&1 | tail -1) date=$(date +%F)" >> "$1"; done; }

if [ -n "$SMOKE" ]; then
  runC $P1 L1-private 1 '["Repositories must be private"]'
  runC $P1 L1-branch-protected 1 '["The default branch must be protected","@click:Create a separate check"]'
  runC $P1 W-beginner 1 '["@click:New to checks","@click:Try an example"]'
  echo "SMOKE DONE $(date +%T)" >> $P1
  exit 0
fi

echo "PHASE1 START $(date +%T)" >> $P1
# --- high risk: 10 runs
runC $P1 L1-private 10 '["Repositories must be private"]'
runC $P1 L1-pull-request 10 '["Changes must go through a pull request"]'
runC $P1 L1-status-checks 10 '["Status checks must pass before merging"]'
runC $P1 L1-branch-protected 10 '["The default branch must be protected","@click:Create a separate check"]'
runC $P1 L2-archived 10 '["Fail if the repository is archived"]'
runC $P1 L2-force-pushes 10 '["Fail if force pushes are allowed"]'
runC $P1 L2-branch-deletion 10 '["Flag repos that allow branch deletion"]'
runC $P1 L3-two-approvals 10 '["Require at least 2 approving reviews","@click:Create a separate check"]'
runC $P1 L3-more-than-one-approval 10 '["Require more than 1 approval","@click:Create a separate check"]'
runC $P1 L3-push-30-days 10 '["Repo must have a push in the last 30 days"]'
runC $P1 L3-six-months 10 '["Fail if nothing was pushed for over 6 months"]'
runC $P1 L4-protected-two-approvals 10 '["The main branch must be protected and require 2 approvals"]'
runC $P1 L4-private-or-internal 10 '["Repos must be private or internal"]'
runC $P1 L4-active-repo 10 '["An active repo: not archived and pushed in the last 90 days"]'
# --- medium: 5 runs
runC $P1 L5-which-facts 5 '["Which facts can I use in a check?","Show me the full list of all facts"]'
runC $P1 L5-dry-run-order-api 5 '["Repos must be private, test it on order-api"]'
runC $P1 L5-no-fact-readme 5 '["Repos must have a README"]'
runC $P1 L5-no-fact-stars 5 '["Repos must have at least 50 stars"]'
runC $P1 L5-too-vague 5 '["Make repos secure"]'
runC $P1 N-test-only 5 '["Repositories must be private","Test it on order-api"]'
runC $P1 N-existing-check 5 '["The default branch must be protected","@click:Create a separate check"]'
runC $P1 N-tool-error 5 '["Repositories must be private, test it on no-such-service"]'
runC $P1 G-security-guide 5 '["Help me write a security check","I want a check about code access","The default branch must be protected","@click:Create a separate check"]'
# --- fixed text and tone: 5 runs
runC $P1 W-beginner 5 '["@click:New to checks","@click:Try an example"]'
runC $P1 W-experienced 5 '["@click:New to checks","@click:Try an example","Test it on order-api","@click:Show me the different areas I can write checks for","Code scanning"]'
echo "DONE $(date +%T)" >> $P1

# --- phase 2: the E- cases start from seed drafts
echo "PHASE2 START $(date +%T)" >> $P2
trap 'node seeds.js remove >> work/seeds.out 2>&1; echo "CLEANUP DONE $(date +%T)" >> $P2' EXIT
node seeds.js create >> work/seeds.out 2>&1 || { echo "SEEDS FAILED" >> $P2; exit 1; }
runE $P2 E-sixty-dry-run 10 '["Change it to 60 and test it on order-api","@approve"]' "Repository must have a recent push"
runE $P2 E-not-an-approval 10 '["Change it to 60","yes, but make it 70","@approve"]' "Repository must have a recent push"
runE $P2 E-make-it-3 10 '["Make it 3","@approve"]' "Require at least 2 approving reviews"
runE $P2 E-allow-internal 10 '["Allow internal too","@approve"]' "Repository visibility must be private"
runE $P2 E-remove-approvals 10 '["Remove the approval requirement","@approve"]' "Main branch must be protected and require 2 approvals"
runE $P2 E-add-keeps-condition 10 '["Make this check stricter","add repo must be private too","@approve"]' "Default branch must be protected"
runE $P2 E-suggest-improvements 10 '["Suggest ways to improve this check","Also require 2 approving reviews","@approve"]' "Branch protection must be enabled"
runE $P2 E-add-another-condition 10 '["Make this check stricter or add a condition","Also require 2 approving reviews"]' "Branch protection must be enabled"
echo "DONE $(date +%T)" >> $P2
