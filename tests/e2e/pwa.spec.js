"use strict";

const { test, expect } = require("@playwright/test");

test("manifest is linked and valid, service worker registers", async ({ page }) => {
  await page.goto("/");
  const href = await page.getAttribute('link[rel="manifest"]', "href");
  expect(href).toContain("manifest.webmanifest");
  const manifest = await page.evaluate(async (url) => {
    const response = await fetch(url);
    return { ok: response.ok, body: await response.json() };
  }, href);
  expect(manifest.ok).toBe(true);
  expect(manifest.body.name).toBe("Achievement Trackers");
  expect(manifest.body.icons.length).toBeGreaterThanOrEqual(2);

  const registered = await page.evaluate(async () => {
    const registration = await navigator.serviceWorker.ready;
    return Boolean(registration.active || registration.installing ||
                   registration.waiting);
  });
  expect(registered).toBe(true);
});
