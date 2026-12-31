// Browser checks for ui/ at four phone sizes: node scripts/test_ui.js
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");
const { chromium } = require("playwright");

const UI = path.join(__dirname, "..", "ui");
const PAGE = "http://prototype.local/index.html";
const PHONES = [[360, 640], [390, 844], [430, 932], [844, 390]];

const screen = (page) => page.evaluate(() => window.appState.screen);
const slowLoader = (page, ms) => page.evaluate((delay) => {
  window.loads = 0;
  window.loader = () => {
    window.loads += 1;
    return new Promise((resolve) => setTimeout(resolve, delay));
  };
}, ms);

async function layoutFits(page) {
  const boxes = await page.$$eval("button:visible, button", (nodes) => nodes
    .filter((node) => node.offsetParent)
    .map((node) => node.getBoundingClientRect().toJSON()));
  const size = page.viewportSize();
  for (const box of boxes) {
    assert(box.width >= 48 && box.height >= 48, "touch target under 48px");
    assert(box.right <= size.width && box.bottom <= size.height, "button off screen");
  }
  for (const [index, a] of boxes.entries()) {
    for (const b of boxes.slice(index + 1)) {
      const apart = a.right <= b.left || b.right <= a.left || a.bottom <= b.top || b.bottom <= a.top;
      assert(apart, "buttons overlap");
    }
  }
}

async function rapidTaps(page) {
  await slowLoader(page, 200);
  await page.evaluate(() => {
    for (let tap = 0; tap < 10; tap += 1) {
      document.getElementById("race").click();
    }
  });
  await page.waitForTimeout(350);
  assert.strictEqual(await page.evaluate(() => window.loads), 1, "more than one load");
  assert.strictEqual(await screen(page), "racing");
}

async function backDuringLoad(page) {
  await slowLoader(page, 200);
  await page.click("#race");
  await page.keyboard.press("Escape");
  await page.waitForTimeout(350);
  assert.strictEqual(await screen(page), "garage", "stale load replaced the garage");
}

async function focusLoss(page) {
  await page.click("#race");
  await page.waitForTimeout(350);
  await page.mouse.move(100, 100);
  await page.mouse.down();
  assert.strictEqual(await page.evaluate(() => window.appState.throttle), true, "throttle never held");
  await page.evaluate(() => window.dispatchEvent(new Event("blur")));
  assert.strictEqual(await page.evaluate(() => window.appState.throttle), false, "throttle stuck");
  await page.mouse.up();
  await layoutFits(page);
}

async function retry(page) {
  await page.evaluate(() => { window.loader = () => Promise.reject(new Error("offline")); });
  await page.click("#race");
  assert.match(await page.textContent("#error"), /retry/);
  await slowLoader(page, 20);
  await page.click("#race");
  await page.waitForTimeout(150);
  await page.click("#finish");
  await layoutFits(page);
  await page.click("#again");
  await page.waitForTimeout(150);
  assert.strictEqual(await screen(page), "racing");
}

async function paintPreview(page) {
  await page.click("[aria-label='Ice paint']");
  await page.click("#next");
  assert.match(await page.textContent("#paint"), /Showing: Factory/);
  await page.click("[aria-label='Ember paint']");
  await page.click("#apply");
  await page.click("#prev");
  assert.match(await page.textContent("#paint"), /Applied: Ember · Showing: Ember/);
}

async function reducedMotion(page) {
  await page.emulateMedia({ reducedMotion: "reduce" });
  const animation = await page.$eval("#garage", (node) => getComputedStyle(node).animationName);
  assert.strictEqual(animation, "none");
}

async function slowPreview(page) {
  await page.route("**/cars/*.jpg", (route) => setTimeout(() => route.fallback(), 400));
  await page.click("#next");
  await page.click("#next");
  const stale = await page.$eval("#car", (image) => getComputedStyle(image).visibility !== "hidden");
  assert.strictEqual(stale, false, "old picture shown under the new name");
  await page.waitForFunction(() => getComputedStyle(document.getElementById("car")).visibility !== "hidden");
  assert.match(await page.$eval("#car", (image) => image.src), /hansa/);
}

const CHECKS = [layoutFits, rapidTaps, backDuringLoad, focusLoss, retry, paintPreview, reducedMotion, slowPreview];

async function run(browser, [width, height], check) {
  const page = await browser.newPage({ viewport: { width, height } });
  await page.route("http://prototype.local/**", (route) => route.fulfill({
    path: path.join(UI, new URL(route.request().url()).pathname),
  }));
  await page.goto(PAGE);
  await check(page).then(
    () => null,
    (error) => Promise.reject(new Error(`${width}x${height} ${check.name}: ${error.message}`)),
  );
  await page.close();
}

async function main() {
  const browser = await chromium.launch();
  const results = [];
  for (const phone of PHONES) {
    for (const check of CHECKS) {
      const outcome = await run(browser, phone, check).then(() => "pass", (error) => error.message);
      results.push({ phone: phone.join("x"), check: check.name, outcome });
    }
  }
  await browser.close();
  fs.writeFileSync(path.join(__dirname, "..", "evidence", "ui.json"), `${JSON.stringify(results, null, 1)}\n`);
  const failed = results.filter((item) => item.outcome !== "pass");
  console.log(`${results.length - failed.length}/${results.length} passed`);
  failed.slice(0, 8).forEach((item) => console.log(item.outcome));
  process.exitCode = failed.length ? 1 : 0;
}

main();
