// Keeps every page that was opened once, so the same link also works without internet.
// With internet the newest page is always used.
const C = 'physics-concepts-pages';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || e.request.mode !== 'navigate' || u.origin !== location.origin) return;
  const key = u.origin + u.pathname;
  e.respondWith(fetch(e.request).then(r => {
    if (r.ok) { const copy = r.clone(); e.waitUntil(caches.open(C).then(c => c.put(key, copy))); }
    return r;
  }).catch(async () => (await caches.match(key)) || Response.error()));
});
