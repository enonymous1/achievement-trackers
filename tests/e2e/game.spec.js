"use strict";

const { test, expect } = require("@playwright/test");

test("ticking persists across reload and completes the section", async ({ page }) => {
  await page.goto("/games/a-game-about-digging-a-hole/");
  await page.click("#ach-treasure");
  await expect(page.locator("#overallText")).toContainText("1 / 10 achievements");
  await expect(page.locator("#section-first-run")).toHaveClass(/is-complete/);

  await page.reload();
  await expect(page.locator("#ach-treasure")).toHaveAttribute("aria-pressed", "true");
  await expect(page.locator("#overallText")).toContainText("1 / 10 achievements");
});

test("completed section keeps check and chevron on the header row", async ({ page }) => {
  // Regression: the completion check used to be a fourth grid item
  // in a three-column header, wrapping the chevron to row two.
  await page.goto("/games/a-game-about-digging-a-hole/");
  const header = page.locator("#section-first-run .guide-section-button");
  const beforeBox = await header.boundingBox();
  await page.click("#ach-treasure");
  const check = page.locator("#section-first-run .guide-section-check");
  await expect(check).toBeVisible();
  const headerBox = await header.boundingBox();
  const checkBox = await check.boundingBox();
  expect(checkBox.y).toBeGreaterThanOrEqual(headerBox.y);
  expect(checkBox.y + checkBox.height).toBeLessThanOrEqual(
    headerBox.y + headerBox.height + 1);
  // Completing the section must not change the header height.
  expect(Math.abs(headerBox.height - beforeBox.height)).toBeLessThanOrEqual(2);
});

test("search opens matching sections and clearing restores", async ({ page }) => {
  await page.goto("/games/chained-beasts/");
  await page.fill("#search", "jupiter");
  await expect(page.locator("#ach-king-of-the-gods")).toBeVisible();
  await page.fill("#search", "");
  await expect(page.locator("#ach-king-of-the-gods")).toBeHidden();
});

test("theme picker switches and persists the mode", async ({ page }) => {
  await page.goto("/games/chained-beasts/");
  await page.click("#theme-picker");
  await page.click('[data-theme-mode="light"]');
  await expect(page.locator("html")).toHaveAttribute("data-bs-theme", "light");
  await page.reload();
  await expect(page.locator("html")).toHaveAttribute("data-bs-theme", "light");
});

test("source links open in a new tab", async ({ page }) => {
  await page.goto("/games/chained-beasts/");
  const links = page.locator('a[href^="https://"]');
  const count = await links.count();
  expect(count).toBeGreaterThanOrEqual(2);
  for (let i = 0; i < count; i++) {
    await expect(links.nth(i)).toHaveAttribute("target", "_blank");
    await expect(links.nth(i)).toHaveAttribute(
      "rel", "noopener noreferrer");
  }
});
