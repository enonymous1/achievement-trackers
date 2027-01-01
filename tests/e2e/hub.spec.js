"use strict";

const { test, expect } = require("@playwright/test");

test("hub lists every game and search filters it", async ({ page }) => {
  await page.goto("/");
  const games = page.locator(".game");
  await expect(games.first()).toBeVisible();
  const total = await games.count();
  expect(total).toBeGreaterThanOrEqual(36);

  await page.fill("#search", "chained beasts");
  await expect(page.locator(".game:visible")).toHaveCount(1);
  await expect(page.locator(".game:visible")).toContainText("Chained Beasts");

  await page.fill("#search", "");
  await expect(page.locator(".game:visible")).toHaveCount(total);
});

test("hub shows saved progress from a game page", async ({ page }) => {
  await page.goto("/games/a-game-about-digging-a-hole/");
  await page.click("#ach-treasure");
  await expect(page.locator("#overallText")).toContainText("1 / 10");

  await page.goto("/");
  const digging = page.locator('.game[data-slug="a-game-about-digging-a-hole"]');
  await expect(digging).toContainText("1 / 10 done");
});

test("windows-only filter shows only Windows-list games", async ({ page }) => {
  await page.goto("/");
  const total = await page.locator(".game").count();
  await page.click('.platform-toggle [data-platform="windows"]');
  const visible = page.locator(".game:visible");
  await expect(visible).toHaveCount(total - 8);
  await expect(page.locator(
    '.game[data-slug="batman-the-enemy-within"]')).toBeHidden();
  await expect(page.locator(
    '.game[data-slug="chained-beasts"]')).toBeVisible();
  await page.click('.platform-toggle [data-platform="all"]');
  await expect(page.locator(".game:visible")).toHaveCount(total);
});

test("console-only filter hides Windows-list trackers", async ({ page }) => {
  await page.goto("/");
  const total = await page.locator(".game").count();
  await page.click('.platform-toggle [data-platform="console"]');
  await expect(page.locator(".game:visible")).toHaveCount(total - 8);
  await expect(page.locator(
    '.game[data-slug="final-fantasy-vii-windows"]')).toBeHidden();
  await expect(page.locator(
    '.game[data-slug="batman-the-enemy-within"]')).toBeVisible();
  await expect(page.locator(
    '.game[data-slug="genshin-impact"]')).toBeVisible();
  await page.click('.platform-toggle [data-platform="mobile"]');
  await expect(page.locator(".game:visible")).toHaveCount(2);
  await page.click('.platform-toggle [data-platform="shared"]');
  await expect(page.locator(".game:visible")).toHaveCount(38);
  await page.click('.platform-toggle [data-platform="all"]');
  await expect(page.locator(".game:visible")).toHaveCount(total);
});

test("completed games start collapsed, in-progress open", async ({ page }) => {
  await page.goto("/games/a-game-about-digging-a-hole/");
  await page.click("#expandAllBtn");
  const tasks = page.locator(".task");
  const count = await tasks.count();
  for (let i = 0; i < count; i++) await tasks.nth(i).click();
  await page.goto("/");
  const digging = page.locator(
    '.game[data-slug="a-game-about-digging-a-hole"] .accordion-collapse');
  await expect(digging).not.toHaveClass(/show/);
});

test("sidebar tooltip shows the full truncated title", async ({ page }) => {
  test.skip(page.viewportSize().width < 992,
    "sidebar is a drawer on mobile");
  await page.goto("/");
  const link = page.locator(
    '.app-sidebar a[data-tooltip^="The Bard"]');
  await link.hover();
  const tip = page.locator(".sidebar-tooltip");
  await expect(tip).toBeVisible();
  await expect(tip).toContainText(
    "The Bard's Tale ARPG: Remastered and Resnarkled");
});

test("sync link merges progress without unticking", async ({ page }) => {
  await page.goto("/");
  await page.evaluate(() => {
    localStorage.setItem("digging-a-hole-tracker-v1", JSON.stringify({
      checked: { "ach-treasure": true }, steps: {}, counters: {}, notes: { game: "mine" },
    }));
  });
  const payload = {
    format: "achievement-trackers-sync", version: 1,
    games: { "a-game-about-digging-a-hole": {
      checked: { "ach-stonemason": true }, steps: {}, counters: {},
      notes: { game: "theirs" },
    } },
    touched: {},
  };
  const code = "p." + Buffer.from(JSON.stringify(payload)).toString("base64url");
  page.once("dialog", (d) => d.accept());
  await page.goto("about:blank");
  await page.goto("/#sync=" + code);
  await expect(page.locator("#libraryTotals")).toContainText("2 / 2,818 achievements");
  const saved = await page.evaluate(() =>
    JSON.parse(localStorage.getItem("digging-a-hole-tracker-v1")));
  expect(saved.checked["ach-treasure"]).toBe(true);
  expect(saved.checked["ach-stonemason"]).toBe(true);
  expect(saved.notes.game).toBe("mine");
});

test("export all downloads the sync payload", async ({ page }) => {
  await page.goto("/");
  const [download] = await Promise.all([
    page.waitForEvent("download"),
    page.click("#exportAllBtn"),
  ]);
  expect(download.suggestedFilename()).toBe("achievement-trackers-progress.json");
});

test("header home icon at every width", async ({ page }, testInfo) => {
  await page.goto("/");
  const brand = page.locator(".mobile-home a");
  if (testInfo.project.name === "mobile") {
    await expect(brand).toBeVisible();
    await expect(brand).toHaveAttribute("aria-label", "Home");
    const footer = await page.locator(".app-footer").boundingBox();
    expect(footer.height).toBeLessThanOrEqual(48);
  } else {
    await expect(brand).toBeVisible();
  }
});

test("shell height tracks the visual viewport", async ({ page }) => {
  await page.goto("/");
  const sizes = await page.evaluate(() => ({
    prop: getComputedStyle(document.documentElement)
      .getPropertyValue("--app-height").trim(),
    shell: document.querySelector(".app-wrapper").getBoundingClientRect().height,
    vv: window.visualViewport ? window.visualViewport.height : null,
  }));
  expect(sizes.prop).toMatch(/^\d+px$/);
  expect(Math.abs(sizes.shell - sizes.vv)).toBeLessThanOrEqual(2);
  const footer = await page.locator(".app-footer").boundingBox();
  expect(footer.y + footer.height).toBeLessThanOrEqual(sizes.vv + 1);
});

test("mobile drawer opens with panel icon and closes with its button", async ({ page }, testInfo) => {
  test.skip(testInfo.project.name !== "mobile", "drawer is mobile only");
  await page.goto("/");
  await expect(page.locator('[data-lte-toggle="sidebar"] .bi-layout-sidebar').first()).toBeVisible();
  await page.locator('[data-lte-toggle="sidebar"]').first().click();
  await expect(page.locator(".sidebar-close")).toBeVisible();
  await page.locator(".sidebar-close").click();
  await expect(page.locator("body")).not.toHaveClass(/sidebar-open/);
});

test("tile grid default, letter headers, tile opens tracker, list toggle", async ({ page }) => {
  await page.goto("/");
  await expect(page.locator("#games.view-grid")).toBeVisible();
  await expect(page.locator(".tile-letter").first()).toHaveText("#");
  await expect(page.locator("#expandAllBtn")).toBeHidden();
  await page.locator('.game[data-slug="palworld"] .game-button').click();
  await expect(page).toHaveURL(/games\/palworld\/$/);
  await page.goto("/");
  await page.click("#viewListBtn");
  await expect(page.locator("#games.view-grid")).toHaveCount(0);
  await expect(page.locator("#expandAllBtn")).toBeVisible();
  await page.reload();
  await expect(page.locator("#games.view-grid")).toHaveCount(0);
});

test("status chips filter and showing count updates", async ({ page }) => {
  await page.goto("/");
  const total = await page.locator(".game").count();
  await expect(page.locator("#showingCount"))
    .toHaveText("Showing " + total + " of " + total + " games");
  await page.click('.status-chip[data-status="completed"]');
  await expect(page.locator("#showingCount"))
    .toHaveText("Showing 0 of " + total + " games");
  await page.click('.status-chip[data-status="notstarted"]');
  await expect(page.locator("#showingCount"))
    .toHaveText("Showing " + total + " of " + total + " games");
  await page.click('.status-chip[data-status="all"]');
  await page.fill("#search", "batman");
  await expect(page.locator("#showingCount")).toHaveText("Showing 2 of " + total + " games");
  await expect(page.locator("#continueRow")).toHaveCount(0);
  await page.evaluate(() => {
    localStorage.setItem("digging-a-hole-tracker-v1", JSON.stringify({
      checked: { "ach-treasure": true }, steps: {}, counters: {}, notes: {},
    }));
  });
  await page.goto("/");
  await expect(page.locator('.status-chip[data-status="progress"]'))
    .toHaveClass(/active/);
  await expect(page.locator("#showingCount")).toHaveText("Showing 1 of " + total + " games");
});
