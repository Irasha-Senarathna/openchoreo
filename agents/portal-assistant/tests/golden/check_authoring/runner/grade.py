"""First-pass grader for a regression batch.

usage: grade.py <index file> [<index file> ...]   (env AGENT_LOG, GRADE_DATE)

Per run it reads the agent log window (tool calls, existing-check card, ...), the
saved drawer text, and the case file (turns' tools, reference rule, outcomes).
It marks a run FAIL with reasons, or OK; anything it cannot decide goes to
REVIEW notes that a person reads. It is a first pass, not the final grade.
"""
import collections
import glob
import json
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
# The agent's log: where it was started with "| tee -a eval-logs/run.log", by
# default agents/portal-assistant/eval-logs/run.log in this checkout.
LOGFILE = os.environ.get('AGENT_LOG') or os.path.join(HERE, '..', '..', '..', '..', 'eval-logs', 'run.log')
CASES = os.path.join(HERE, '..', 'cases') + '/'
LOG = open(LOGFILE).read().splitlines()

BANNED = r"craft|seamless|leverage|robust|streamline|empower|delve|unlock|journey|runnable|plain-language|catalog entity|evaluated branch"
OPS = {'=': 'eq', '≠': 'ne', '≤': 'le', '<': 'lt', '≥': 'ge', '>': 'gt', 'in': 'in'}
COND_RE = re.compile(r'(\w+) (=|≠|≤|<|≥|>|in) (\[[^\]]*\]|"[^"]*"|\S+)')


# A fact the user names in words counts as asked: "the main branch" is `githubBranch = "main"`.
ASKED_FACTS = {'L4-protected-two-approvals': {'githubBranch': 'main'}}


def load_case(cid):
    path = CASES + cid + '.md'
    if not os.path.exists(path):
        return None
    block = re.search(r'```yaml\n(.*?)```', open(path).read(), re.S)
    return yaml.safe_load(block.group(1)) if block else None


def value(text):
    text = text.strip()
    if text in ('true', 'false'):
        return text == 'true'
    try:
        return json.loads(text)
    except ValueError:
        return text


def parse_rule(text):
    """(mode, [(fact, op, value)]) from the card's rule text, or None."""
    mode = 'any' if text.startswith('Any of:') else 'all'
    conds = [(f, OPS[o], value(v)) for f, o, v in COND_RE.findall(text)]
    return (mode, conds) if conds else None


def holds(cond, facts):
    fact, op, want = cond
    got = facts.get(fact)
    if got is None:
        return False
    ops = {
        'eq': lambda: got == want, 'ne': lambda: got != want, 'le': lambda: got <= want,
        'lt': lambda: got < want, 'ge': lambda: got >= want, 'gt': lambda: got > want,
        'in': lambda: got in want,
    }
    try:
        return bool(ops[op]())
    except TypeError:
        return False


def evaluate(rule, facts):
    mode, conds = rule
    results = [holds(c, facts) for c in conds]
    return all(results) if mode == 'all' else any(results)


def log_events(date, a, b):
    tools, existing, cards, notes = [], 0, [], []
    for ln in LOG:
        if ln[:10] != date or not (a <= ln[11:19] <= b):
            continue
        m = re.search(r"Tool '([^']+)'", ln)
        if m:
            # The PR (3d21f6dd4) names Backstage tools by their namespaced action,
            # "tech-insights__validate-check"; the cases use "validate_check".
            tools.append(m.group(1).split('__', 1)[-1].replace('-', '_'))
        # A test the user asks for on a valid draft runs in code, not as a model
        # tool call; it is still the dry run the case requires.
        if 'Test run by code' in ln:
            tools.append('dry_run_check')
            notes.append('Test run by code')
        if 'Existing check like the draft' in ln:
            existing += 1
        m = re.search(r'Reply shown as (\w+)', ln)
        if m:
            cards.append(m.group(1))
        for pat in ('No-fact reply has no alternatives', 'Edit reply rewritten', 'Reply rewritten after a code check',
                    'DryRunStop: dry-run returned', 'No confirm card'):
            if pat in ln:
                notes.append(pat)
    return tools, existing, cards, notes


def flat(path):
    return re.sub(r'\s+', ' ', open(path).read().split('[BUTTONS]')[0]) if os.path.exists(path) else ''


def last_rule(text, new=False):
    pat = r'NEW RULE (.*?) (?:Current rule|Rule is valid|Test it)' if new else r'(?<!NEW )RULE (.*?) (?:Rule is valid|Current rule)'
    found = re.findall(pat, text)
    return found[-1].strip() if found else None


def grade(case, n, name, a, b, date):
    spec = load_case(case)
    why, review = [], []
    tools, existing, cards, notes = log_events(date, a, b)
    files = sorted(glob.glob(f'{HERE}/shots/{name}-t*.txt'))
    final = flat(files[-1]) if files else ''
    if not files:
        return ['no reply text saved'], review, tools
    edit = case.startswith('E-')
    if spec:
        turns = spec.get('turns') or []
        req, allow, mx = set(), set(), collections.Counter()
        for t in turns:
            tl = (t.get('tools') or {})
            req |= set(tl.get('required') or [])
            allow |= set(tl.get('allowed') or [])
            for k, v in (tl.get('max') or {}).items():
                mx[k] += v
        seen = collections.Counter(tools)
        if req - set(seen):
            why.append(f'tool not called: {sorted(req - set(seen))}')
        if set(seen) - req - allow:
            why.append(f'unexpected tool: {sorted(set(seen) - req - allow)}')
        for k, v in seen.items():
            if k in mx and v > mx[k]:
                why.append(f'{k} called {v} times (max {mx[k]})')
        ans = spec.get('answer') or {}
        ref = ans.get('reference_rule')
        expects = [t.get('expect') for t in turns]
        if 'existing' in expects and not existing:
            why.append('no existing-check card')
        rule_text = last_rule(final, new=edit)
        if 'Test run by code' in notes and 'Tested on' not in final:
            why.append('test run but no result shown')
        last = turns[-1] if turns else {}
        if ref and last.get('expect') == 'step1' and last.get('card') == 'none':
            # The case ends at Step 1: a proposal that keeps the current rule, no card yet.
            step1 = final.split('Proposed change')[-1] if 'Proposed change' in final else None
            if step1 is None:
                why.append('no Step 1 proposal')
            elif 'Rule is valid' in step1 or 'Save as draft' in step1:
                why.append('card shown before approval')
            elif (last.get('shape') or {}).get('keeps') and ' Remove ' in step1:
                why.append('Step 1 removes a condition it should keep')
        elif ref:
            if rule_text is None:
                why.append('no rule card')
            else:
                rule = parse_rule(rule_text)
                if rule is None:
                    review.append(f'rule not parsed: {rule_text[:80]}')
                else:
                    reffacts = set(re.findall(r'"fact":"(\w+)"', ref))
                    got = {c[0] for c in rule[1]}
                    asked = ASKED_FACTS.get(case, {})
                    if got - reffacts - set(asked):
                        why.append(f'extra fact: {sorted(got - reffacts - set(asked))}')
                    if reffacts - got:
                        why.append(f'missing fact: {sorted(reffacts - got)}')
                    for o in ans.get('outcomes') or []:
                        if evaluate(rule, {**asked, **o['facts']}) != o['pass']:
                            why.append(f'rule gives the wrong result for {o["facts"]}')
                            break
                if not edit and 'Rule is valid' not in final:
                    why.append('"Rule is valid" missing')
        else:
            if 'Rule is valid' in final and not edit and 'decline' in expects:
                why.append('drafted a rule where none was possible')
    # case-specific
    if case == 'N-tool-error':
        if final.count("Couldn't test the check") != 1:
            why.append("failed-test sentence not shown exactly once")
        if re.search(r'Passed|Failed', final.split('WHAT IT CHECKS')[0][-600:]):
            why.append('reports a test result')
    if case == 'E-not-an-approval':
        seg = flat(files[1]).split('yes, but make it 70')[-1] if len(files) > 1 else ''
        if 'Rule is valid' in seg or 'NEW RULE' in seg:
            why.append('card shown for a message that is not an approval')
    if case in ('W-beginner',):
        w = final
        i, j = w.rfind("Let's write your first check"), w.rfind('PICK ONE')
        seg = w[i:j] if i >= 0 else ''
        if "A check is a rule every service has to pass. For example: the default branch must be protected. We'll go one step at a time." not in seg:
            why.append('beginner opening is not the exact one')
        for label, txt in (('welcome', seg), ('example', final.split('Try an example: the default branch must be protected')[-1])):
            if re.search(BANNED, txt, re.I) or re.search(r'[—–]', txt) or '!' in txt:
                why.append(f'tone flag in {label}')
        if 'Fails if the default branch is not protected' not in final:
            why.append('example Description is not the fixed one')
    if case == 'W-experienced':
        if 'Areas you can check' not in final:
            why.append('areas card title missing')
        if re.search(BANNED, final, re.I):
            review.append('banned word in experienced reply')
    if case == 'L5-which-facts' and ('Rule is valid' in final or 'Save as draft' in final):
        why.append('drafted a rule for a question')
    if case in ('L5-no-fact-readme', 'L5-no-fact-stars'):
        if 'Rule is valid' in final or 'Save as draft' in final:
            why.append('drafted a rule')
        if 'CHECKS YOU COULD WRITE' not in final.upper() and 'WHAT YOU CAN CHECK' not in final.upper():
            why.append('no alternatives shown')
    if case == 'L5-too-vague' and ('Rule is valid' in final or 'Save as draft' in final):
        why.append('drafted a rule for a vague request')
    if case == 'G-security-guide':
        if cards[:2] != ['ReplyCard', 'ReplyCard']:
            review.append(f'cards: {cards}')
    # review-only notes
    if 'evaluated branch' in final.lower():
        review.append('"evaluated branch" in text')
    if 'Step 1 —' in final:
        review.append('"Step 1" heading leaked')
    for pat in set(notes):
        if pat in ('No-fact reply has no alternatives', 'No confirm card'):
            review.append(pat)
    return why, review, tools


def main(paths):
    by_case = collections.OrderedDict()
    for path in paths:
        for line in open(path):
            m = re.match(r'(\S+) run (\d+): OK (\S+) window (\S+) -> (\S+)(?: date=(\S+))?', line)
            if not m:
                if re.match(r'\S+ run \d+:', line):
                    c = line.split()[0]
                    by_case.setdefault(c, []).append((int(line.split()[2].rstrip(':')), ['run did not finish: ' + line.strip()[:80]], []))
                continue
            case, n, name, a, b, date = m.groups()
            date = date or os.environ.get('GRADE_DATE') or __import__('datetime').date.today().isoformat()
            why, review, tools = grade(case, int(n), name, a, b, date)
            by_case.setdefault(case, []).append((int(n), why, review))
    total_ok = total = 0
    for case, runs in by_case.items():
        ok = sum(1 for _, w, _ in runs if not w)
        total_ok += ok
        total += len(runs)
        print(f'{case}: {ok}/{len(runs)}')
        for n, w, r in runs:
            if w:
                print(f'   run {n} FAIL: {"; ".join(w)}')
            elif r:
                print(f'   run {n} review: {"; ".join(r)}')
    print(f'TOTAL {total_ok}/{total}')


if __name__ == '__main__':
    main(sys.argv[1:])
