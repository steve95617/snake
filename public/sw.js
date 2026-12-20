// 貪食蛇 service worker: network-first so new versions arrive on the next
// open, with the cache as the offline fallback. Bump VERSION when the file
// list changes.
const VERSION = "v3";
const CACHE = "snake-" + VERSION;
const FILES = [
  "./", // the page itself; hosts may redirect /index.html to /, so never cache that path
  "manifest.webmanifest",
  "fonts/barlow-semi-condensed-500-latin.woff2",
  "fonts/barlow-semi-condensed-700-latin.woff2",
  "fonts/snake-hk-500.woff",
  "fonts/snake-hk-700.woff",
  "icons/icon-192.png",
  "icons/icon-512.png",
  "icons/icon-maskable-512.png",
  "icons/apple-touch-icon.png",
];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(FILES)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k.startsWith("snake-") && k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET" || new URL(req.url).origin !== self.location.origin) return;
  e.respondWith(
    fetch(req, { cache: "no-cache" })
      .then((res) => {
        if (res.ok && !res.redirected) {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(req, copy));
        }
        return res;
      })
      .catch(() =>
        caches.match(req, { ignoreSearch: true }).then((hit) =>
          hit || (req.mode === "navigate" ? caches.match("./") : undefined)
        )
      )
  );
});
