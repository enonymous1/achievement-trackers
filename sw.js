/* Achievement Trackers service worker.
 *
 * Strategy: network-first for page navigations and for CSS/JS
 * (so a new deploy is never masked by a stale page or a stale
 * stylesheet paired with new markup), cache-first for other
 * same-origin static assets, and no interception of cross-origin requests
 * (header art stays a plain hotlink). Progress lives in
 * localStorage and is untouched by this worker.
 *
 * Bump CACHE_VERSION when the caching behaviour changes; old
 * caches are deleted on activation.
 */
"use strict";

var CACHE_VERSION = "at-v2";
var PAGE_CACHE = CACHE_VERSION + "-pages";
var ASSET_CACHE = CACHE_VERSION + "-assets";

self.addEventListener("install", function (event) {
  event.waitUntil(self.skipWaiting());
});

self.addEventListener("activate", function (event) {
  event.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.map(function (key) {
        if (key !== PAGE_CACHE && key !== ASSET_CACHE) {
          return caches.delete(key);
        }
        return null;
      }));
    }).then(function () { return self.clients.claim(); })
  );
});

self.addEventListener("fetch", function (event) {
  var request = event.request;
  if (request.method !== "GET") return;
  var url = new URL(request.url);
  if (url.origin !== self.location.origin) return;

  if (request.mode === "navigate") {
    event.respondWith(
      fetch(request).then(function (response) {
        var copy = response.clone();
        caches.open(PAGE_CACHE).then(function (cache) {
          cache.put(request, copy);
        });
        return response;
      }).catch(function () {
        return caches.match(request, { ignoreSearch: true });
      })
    );
    return;
  }

  /* CSS/JS network-first: markup and its styles/scripts must
     never come from different deploys. Cache is the offline
     fallback only. */
  if (/\.(css|js)$/.test(url.pathname)) {
    event.respondWith(
      fetch(request).then(function (response) {
        if (response.ok) {
          var copy = response.clone();
          caches.open(ASSET_CACHE).then(function (cache) {
            cache.put(request, copy);
          });
        }
        return response;
      }).catch(function () {
        return caches.match(request);
      })
    );
    return;
  }

  event.respondWith(
    caches.match(request).then(function (cached) {
      if (cached) return cached;
      return fetch(request).then(function (response) {
        if (response.ok) {
          var copy = response.clone();
          caches.open(ASSET_CACHE).then(function (cache) {
            cache.put(request, copy);
          });
        }
        return response;
      });
    })
  );
});
