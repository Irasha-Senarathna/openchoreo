// The saved drafts the edit cases (E-*) start from, created and removed through
// the portal's own checks API (the one the Scorecards page uses).
//
//   node seeds.js create    create the 5 seed drafts (skips any that exist)
//   node seeds.js remove    delete the seed drafts, and only those
//   node seeds.js status    list which seed drafts exist
//
// Safety: a seed has a fixed id (golden-seed-N). `remove` deletes exactly those
// ids, and only when the saved name is still the seed's name, so it cannot touch
// any other check, published or draft. Needs GOLDEN_USER and GOLDEN_PASSWORD.

const { chromium } = require('playwright');
const { signIn } = require('./signin');

const URL = (process.env.PORTAL_URL || 'http://localhost:3000').replace(/\/$/, '');
const API = (process.env.BACKEND_URL || 'http://localhost:7007') + '/api/tech-insights/dynamic-checks';

const retriever = 'githubRepositoryFactRetriever';
const SEEDS = [
  ['Repository must have a recent push', 'Fails if the repository has not had a push in the last 30 days',
    [{ fact: 'githubDaysSinceLastPush', operator: 'lessThanInclusive', value: 30 }]],
  ['Require at least 2 approving reviews', 'Fails if the evaluated branch requires fewer than 2 approving reviews',
    [{ fact: 'githubRequiredApprovingReviewCount', operator: 'greaterThanInclusive', value: 2 }]],
  ['Repository visibility must be private', 'Fails if the repository visibility is not private',
    [{ fact: 'githubVisibility', operator: 'equal', value: 'private' }]],
  ['Main branch must be protected and require 2 approvals',
    'Fails if the evaluated branch is not protected or requires fewer than 2 approving reviews',
    [{ fact: 'githubBranchProtected', operator: 'equal', value: true },
      { fact: 'githubRequiredApprovingReviewCount', operator: 'greaterThanInclusive', value: 2 }]],
  ['Default branch must be protected', 'Fails if the default branch is not protected',
    [{ fact: 'githubBranchProtected', operator: 'equal', value: true }]],
].map(([name, description, all], i) => ({
  id: `golden-seed-${i + 1}`,
  name,
  description,
  factIds: [retriever],
  rule: { conditions: { all } },
  metadata: { category: 'Security', rank: 1 },
  filter: { kind: ['component'] },
}));

async function token(page) {
  let found = null;
  page.on('request', r => {
    const a = r.headers().authorization;
    if (a && a.startsWith('Bearer ') && r.url().includes(':7007/api/')) found = a.slice(7);
  });
  await signIn(page, { url: URL, user: process.env.GOLDEN_USER, password: process.env.GOLDEN_PASSWORD });
  await page.goto(`${URL}/scorecards`, { waitUntil: 'networkidle' });
  await page.waitForTimeout(2000);
  if (!found) throw new Error('no Backstage token seen');
  return found;
}

async function main() {
  const cmd = process.argv[2];
  if (!['create', 'remove', 'status'].includes(cmd)) throw new Error('usage: seeds.js create|remove|status');
  if (!process.env.GOLDEN_USER || !process.env.GOLDEN_PASSWORD) throw new Error('set GOLDEN_USER and GOLDEN_PASSWORD');
  const browser = await chromium.launch({ headless: true });
  try {
    const page = await (await browser.newContext()).newPage();
    const headers = { Authorization: `Bearer ${await token(page)}`, 'Content-Type': 'application/json' };
    const existing = await (await fetch(API, { headers })).json();
    for (const seed of SEEDS) {
      const have = existing.find(c => c.id === seed.id);
      if (cmd === 'status') {
        console.log(`${have ? 'present' : 'absent '} ${seed.id} ${seed.name}`);
      } else if (cmd === 'create' && !have) {
        // Never overwrite a check the user saved under the same name.
        if (existing.some(c => c.name === seed.name)) throw new Error(`a check named "${seed.name}" already exists`);
        const r = await fetch(API, { method: 'POST', headers, body: JSON.stringify(seed) });
        if (r.status !== 201) throw new Error(`create ${seed.id}: HTTP ${r.status}`);
        console.log(`created ${seed.id} ${seed.name}`);
      } else if (cmd === 'remove' && have) {
        if (have.name !== seed.name) throw new Error(`${seed.id} is named "${have.name}", not the seed; left alone`);
        const r = await fetch(`${API}/${seed.id}`, { method: 'DELETE', headers });
        if (r.status >= 300) throw new Error(`delete ${seed.id}: HTTP ${r.status}`);
        console.log(`deleted ${seed.id} ${seed.name}`);
      }
    }
    console.log(`DONE ${cmd}`);
  } finally {
    await browser.close();
  }
}

main().catch(e => {
  console.log(`FAIL ${String(e.message).split('\n')[0].slice(0, 200)}`);
  process.exit(1);
});
