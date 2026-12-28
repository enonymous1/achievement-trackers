// Playwright end-to-end tests. The site is static files, so the
// test server is Python's http.server over the repo root, the
// same way local preview works (see README).
"use strict";

const { defineConfig } = require("@playwright/test");

module.exports = defineConfig({
  testDir: "tests/e2e",
  timeout: 30_000,
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 1 : 0,
  reporter: process.env.CI ? "github" : "list",
  use: {
    // PW_CHROMIUM_PATH lets a machine with a preinstalled Chromium
    // skip the Playwright browser download; CI leaves it unset.
    launchOptions: process.env.PW_CHROMIUM_PATH
      ? { executablePath: process.env.PW_CHROMIUM_PATH }
      : {},
    baseURL: "http://127.0.0.1:8932",
    trace: "retain-on-failure",
  },
  webServer: {
    command: "python3 -m http.server 8932 --bind 127.0.0.1",
    url: "http://127.0.0.1:8932/",
    reuseExistingServer: !process.env.CI,
    timeout: 30_000,
  },
  projects: [
    { name: "desktop", use: { viewport: { width: 1280, height: 900 } } },
    { name: "mobile", use: { viewport: { width: 390, height: 844 } } },
  ],
});
