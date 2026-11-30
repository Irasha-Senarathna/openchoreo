// Signs in to the portal through its identity provider (Thunder).
//
// "Sign In" redirects this same tab to the provider's form (no popup) and comes
// back to the portal after the submit. A saved browser state does not carry the
// session over, so every run signs in again.

async function signIn(page, { url, user, password }) {
  await page.goto(url, { waitUntil: 'networkidle' });
  await page.getByRole('button', { name: 'Sign In' }).click();
  await page.waitForURL(/gate\/signin/, { timeout: 30000 });
  await page.waitForSelector('input#username', { timeout: 30000 });
  await page.fill('input#username', user);
  await page.fill('input#password', password);
  await page.click('button[type=submit]');
  await page.waitForURL(u => u.href.startsWith(url), { timeout: 30000 });
  await page.waitForTimeout(4000);
}

module.exports = { signIn };
