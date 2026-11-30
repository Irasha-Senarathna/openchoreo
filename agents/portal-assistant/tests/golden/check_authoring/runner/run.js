// One golden run of the check authoring chat, driven through the portal.
//
//   node run.js <name> create '<turns json>'
//   node run.js <name> edit   '<turns json>' '<check name>'
//
// <name> names the saved files (shots/<name>-open|t1|t2...). <turns> is a JSON
// array, one entry per turn:
//   "some text"        type it in the message box and press Enter
//   "@click:Label"     click the card button whose name contains Label
//   "@approve"         click "Yes..." on a proposal, else the option numbered 1
//
// Per turn it waits until the agent has finished, then saves the drawer text
// (shots/<name>-t<n>.txt, with a "[BUTTONS] a | b" line at the end) and a
// screenshot. The last stdout line is "OK <name> window <from> -> <to>" (local
// time, to read the agent's log for this run) or "FAIL <name> <reason>".
//
// Needs: GOLDEN_USER and GOLDEN_PASSWORD (the portal's dev sign-in); optional
// PORTAL_URL (default http://localhost:3000) and HEADED=1 to watch it.
// It never clicks a Save or Delete button on its own: only what a turn names.

const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { signIn } = require('./signin');

const URL = (process.env.PORTAL_URL || 'http://localhost:3000').replace(/\/$/, '');
const SHOTS = path.join(__dirname, 'shots');
const TURN_TIMEOUT_MS = 240000;

let current = null; // the page of this run, for a screenshot when it fails
const clock = () => new Date().toTimeString().slice(0, 8);

async function main() {
  const [name, mode, turnsJson, checkName] = process.argv.slice(2);
  if (!name || !['create', 'edit'].includes(mode) || !turnsJson) {
    throw new Error("usage: run.js <name> create|edit '<turns json>' ['<check name>']");
  }
  const user = process.env.GOLDEN_USER;
  const password = process.env.GOLDEN_PASSWORD;
  if (!user || !password) throw new Error('set GOLDEN_USER and GOLDEN_PASSWORD');
  const turns = JSON.parse(turnsJson);
  if (mode === 'edit' && !checkName) throw new Error('edit needs the check name');
  fs.mkdirSync(SHOTS, { recursive: true });

  const from = clock();
  const browser = await chromium.launch({ headless: !process.env.HEADED });
  try {
    const page = await (
      await browser.newContext({ viewport: { width: 1440, height: 900 } })
    ).newPage();
    current = page;
    await signIn(page, { url: URL, user, password });
    await page.goto(`${URL}/scorecards`, { waitUntil: 'networkidle' });

    if (mode === 'create') {
      await page.waitForSelector('button:has-text("Create check")');
      await page.click('button:has-text("Create check")');
      await page.getByRole('menuitem', { name: 'Generate with AI' }).click();
    } else {
      await page.getByRole('button', { name: `Edit check ${checkName}`, exact: true }).click();
      await page.getByRole('button', { name: 'Edit with AI' }).click();
    }

    const drawer = page.locator('.MuiDrawer-paper').last();
    const box = drawer.locator('textarea:not([aria-hidden])').first();
    await box.waitFor({ state: 'visible', timeout: 60000 });
    await settle(drawer);
    await snapshot(page, drawer, `${name}-open`);

    for (let i = 0; i < turns.length; i++) {
      const turn = turns[i];
      if (turn.startsWith('@click:')) {
        await drawer.getByRole('button', { name: turn.slice(7) }).last().click();
      } else if (turn === '@approve') {
        // A single proposal has a "Yes..." button; a choice card numbers its options.
        let target = drawer.getByRole('button', { name: /^Yes/i });
        for (const numbered of [/^Option 1\b/, /^1(\s|$)/]) {
          if (await target.count()) break;
          target = drawer.getByRole('button', { name: numbered });
        }
        await target.last().click();
      } else {
        await box.click();
        await box.fill(turn);
        await box.press('Enter');
      }
      await settle(drawer);
      await snapshot(page, drawer, `${name}-t${i + 1}`);
    }
    await page.waitForTimeout(2000);
    console.log(`OK ${name} window ${from} -> ${clock()}`);
  } finally {
    await browser.close();
  }
}

// The agent is working while the message box is disabled; the Stop button shows
// then. Done when it has been quiet for three checks in a row.
async function settle(drawer) {
  const start = Date.now();
  await drawer.page().waitForTimeout(1500);
  let quiet = 0;
  while (quiet < 3) {
    if (Date.now() - start > TURN_TIMEOUT_MS) throw new Error('agent did not finish in time');
    const busy =
      (await drawer.getByRole('button', { name: 'Stop' }).count()) > 0 ||
      (await drawer.getByLabel('In progress').count()) > 0 ||
      (await drawer.locator('textarea:not([aria-hidden])').first().isDisabled());
    quiet = busy ? 0 : quiet + 1;
    await drawer.page().waitForTimeout(500);
  }
}

async function snapshot(page, drawer, file) {
  const text = await drawer.innerText();
  const buttons = await drawer.locator('button').evaluateAll(els =>
    els
      .map(e => (e.getAttribute('aria-label') || e.innerText || '').trim().replace(/\s+/g, ' '))
      .filter(Boolean),
  );
  fs.writeFileSync(path.join(SHOTS, `${file}.txt`), `${text}\n\n[BUTTONS] ${buttons.join(' | ')}\n`);
  await page.screenshot({ path: path.join(SHOTS, `${file}.png`) });
}

main().catch(async e => {
  if (current) await current.screenshot({ path: path.join(SHOTS, `${process.argv[2]}-fail.png`) }).catch(() => {});
  console.log(`FAIL ${process.argv[2] || ''} ${String(e.message).split('\n')[0].slice(0, 200)}`);
  process.exit(1);
});
