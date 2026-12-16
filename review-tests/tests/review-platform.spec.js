import {test,expect} from "@playwright/test";
const portal="/data/apparatus/";const ballot="/data/apparatus/sarga_01_kostina.html";
test("official portal exposes exactly 68 ballots and one aggregate",async({page})=>{await page.goto(portal);await expect(page.locator("#sarga-grid .portal-card")).toHaveCount(68);await expect(page.getByRole("heading",{name:/Костина/})).toBeVisible();const payload=await page.evaluate(()=>window.reviewPortal.unsignedPayload());expect(payload.sargas).toHaveLength(68);expect(JSON.stringify(payload)).not.toMatch(/token|session|email/i);});
test("tier 1 is read-only and local decisions survive refresh",async({page})=>{await page.goto(ballot);await expect(page.locator(".l-tier1 input")).toHaveCount(0);const first=page.locator("article[data-note] input[value=accept]").first();await first.check();await expect(page.locator("#progress")).toContainText(/\b1\b/);const key=await page.evaluate(()=>window.reviewPlatform.key);expect(key).toMatch(/^sundara-review:Костина:[0-9a-f]{64}:1$/);await page.reload();await expect(page.locator("article[data-note] input[value=accept]").first()).toBeChecked();});
test("edit/reject text is mandatory and status is announced",async({page})=>{await page.goto(ballot);const article=page.locator("article[data-note]").filter({has:page.locator("input[value=edit]")}).first();await article.locator("input[value=edit]").check();await article.locator("textarea").fill("");const valid=await page.evaluate(()=>{const n=window.APPARATUS_DATA.verses.flatMap(v=>v.notes).find(x=>x.votable);return window.reviewPlatform.validRecord(n,JSON.parse(localStorage.getItem(window.reviewPlatform.key))[n.id]);});expect(valid).toBe(false);await article.locator("textarea").fill("Проверенный синтетический текст");await expect(page.locator("#sync-status")).toHaveAttribute("role","status");});
test("offline state retains local work and page remains usable",async({page,context})=>{await page.goto(ballot);await page.locator("article[data-note] input[value=accept]").first().check();await context.setOffline(true);await page.evaluate(()=>window.dispatchEvent(new Event("offline")));await expect(page.locator("#sync-status")).toHaveClass(/status-offline/);await expect(page.locator("#download")).toBeEnabled();await context.setOffline(false);});
test("repository text is escaped and controls are keyboard reachable",async({page})=>{await page.goto(ballot);expect(await page.locator("article[data-note] script").count()).toBe(0);await page.keyboard.press("Tab");await expect(page.locator(":focus")).toBeVisible();const box=await page.locator("body").evaluate(el=>({scroll:el.scrollWidth,width:el.clientWidth}));expect(box.scroll).toBeLessThanOrEqual(box.width+1);});

for (const [slug, reviewer, prefix, otherPrefix] of [
  ["kostina", "Костина", "", "leonov-"],
  ["leonov", "Леонов", "leonov-", ""],
]) {
  const home = slug === "kostina" ? portal : portal + "index_leonov.html";
  test(`installed ${slug} portal launches the right reviewer offline`, async ({page, context}) => {
    // Both reviewers use the same origin and may have cached the portal
    // URL in a previous visit. The current shell must take precedence.
    await page.goto("/css/apparatus-review.css");
    await page.evaluate(async ({other, path}) => {
      const cache = await caches.open(other);
      await cache.put(path, new Response("old portal"));
    }, {other: `sundara-review-${otherPrefix}0123456789abcdef`, path: home});
    await page.goto(home);
    const launch = await page.evaluate(async () => {
      const url = document.querySelector('link[rel="manifest"]').href;
      const manifest = await (await fetch(url)).json();
      await navigator.serviceWorker.ready;
      return new URL(manifest.start_url, url).href;
    });
    await context.route("**/*", route => route.request().serviceWorker() ? route.abort() : route.continue());
    await context.setOffline(true);
    const response = await page.goto(launch);
    expect(response.fromServiceWorker()).toBe(true);
    await expect(page.getByRole("heading", {level: 1})).toContainText(reviewer);
    await expect(page.locator("#sarga-grid .portal-card")).toHaveCount(68);
    await expect(page.locator("#sarga-grid a").first()).toHaveAttribute("href", `sarga_01_${slug}.html`);
  });

  test(`${slug} worker retires only its own old caches`, async ({page}) => {
    const old = `sundara-review-${prefix}0123456789abcdef`;
    const other = `sundara-review-${otherPrefix}0123456789abcdef`;
    await page.goto("/css/apparatus-review.css");
    await page.evaluate(async names => {
      await Promise.all(names.map(name => caches.open(name)));
    }, [old, other, "another-app"]);
    await page.goto(home);
    await page.evaluate(async () => { await navigator.serviceWorker.ready; });
    await expect.poll(() => page.evaluate(() => caches.keys())).not.toContain(old);
    const keys = await page.evaluate(() => caches.keys());
    expect(keys).toEqual(expect.arrayContaining([other, "another-app"]));
  });
}
