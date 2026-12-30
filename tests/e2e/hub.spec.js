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
  await page.check("#windowsOnly");
  const visible = page.locator(".game:visible");
  await expect(visible).toHaveCount(total - 5);
  await expect(page.locator(
    '.game[data-slug="batman-the-enemy-within"]')).toBeHidden();
  await expect(page.locator(
    '.game[data-slug="chained-beasts"]')).toBeVisible();
  await page.uncheck("#windowsOnly");
  await expect(page.locator(".game:visible")).toHaveCount(total);
});

test("console-only filter hides Windows-list trackers", async ({ page }) => {
  await page.goto("/");
  const total = await page.locator(".game").count();
  await page.check("#consoleOnly");
  await expect(page.locator(".game:visible")).toHaveCount(total - 5);
  await expect(page.locator(
    '.game[data-slug="final-fantasy-vii-windows"]')).toBeHidden();
  await expect(page.locator(
    '.game[data-slug="batman-the-enemy-within"]')).toBeVisible();
  await expect(page.locator(
    '.game[data-slug="genshin-impact"]')).toBeVisible();
  await page.uncheck("#consoleOnly");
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
