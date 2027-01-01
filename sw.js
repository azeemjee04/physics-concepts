// Makes the website an app that also opens without internet. tools/publish.py fills in the two lists.
// Each file is stored only if its sha-256 is exactly the published one, so a broken or changed download is never kept.
const C = 'physics-concepts-pages';
const CORE = {
 "": "4a522c56867d8bed553ca3f31cab2ef1",
 "offline.html": "66107458f5699d2dc9bffbd8d343b0f5",
 "lectures/": "e9b5626d347ecaf9166a5e9588f6a085",
 "entry-test/": "8b1ac5757ab5e419fddcb543b3c0844f",
 "entry-test/trial/": "8544bed1741c3926a37888e123182e20",
 "physics-lab/": "72f471055287cb0f5b40bc632a6011b1",
 "admissions/": "b25d2cba1bbac41fdf1c8e373ed75fe9",
 "admissions/criteria/": "f03c9b3e3dd2940abc1472209809e1a2",
 "manifest.webmanifest": "d03f4f948e2be8807519c78703839205",
 "offline-simulations/Scattering_Lab_Offline.html": "31460f2f598cafa0e87a949f0ec3b1c4",
 "offline-simulations/Reflection_of_Light_Offline.html": "ad576aeeebf0d0e4949e16cc2f0975ec",
 "offline-simulations/Mirage_Offline.html": "f1631058ba5d78e2f6c55ade2cdf43a9",
 "offline-simulations/Why_Objects_Have_Colour_Offline.html": "dba521b2356c8399af88dfc177ee078c",
 "site/azeem-small.jpg": "38e0e12060145fac69a6a4515f4f3584",
 "site/azeem.jpg": "7db234a0f1e0248843656111c97b5593",
 "site/baloo-2-latin-600-normal.woff2": "5012d32bca63970f862fd019cf4787bb",
 "site/baloo-2-latin-700-normal.woff2": "3ae9044d8d24b73bdddc1572035866e1",
 "site/bench-off-s.jpg": "6de449df8592b451ee1e36258c2cd36c",
 "site/bench-off.jpg": "f6841f6f7607bad0208ac1913bd34b9c",
 "site/bench-on-s.jpg": "6d1c90d04d007a25e4a0de07758a20cd",
 "site/bench-on.jpg": "401a14faa64f4c1f6920ad21d32c7f86",
 "site/icon-192.png": "a717c79203c055e0f20ddca2f934c07d",
 "site/icon-apple.png": "e7e13afbd07905c57d4de525bd219a90",
 "site/kalam-latin-400-normal.woff2": "30379ca08c8e9c8da42bf22d0ead184c",
 "site/kalam-latin-700-normal.woff2": "0572280c066933c815dd49a2abe113fb",
 "site/lab-colour.jpg": "e36c7b18401d373bddf9f574fb203109",
 "site/lab-mirage.jpg": "968ab2a4dab1e8478ad3dc5a15c4d057",
 "site/lab-reflection.jpg": "9b3ea6765850294aa7dd304b73f87885",
 "site/lab-scattering.jpg": "2960821f31a18ae1591cf252f3105646",
 "site/level-1.webp": "4dc0a0f24d32d0bc6b5d2fa8f4b06b9d",
 "site/level-2.webp": "34633d4f18fa879825af11977a149139",
 "site/level-3.webp": "de3de2ea97fc1200e2cb694288c30b9a",
 "site/level-4.webp": "35adcf27d544cd060c750ae2a6b13c7c",
 "site/lexend-latin-400-normal.woff2": "0601e0a909219a542cdd581e3f8f1ff8",
 "site/lexend-latin-500-normal.woff2": "7c71bd8cb48d3fba75640f88f6a1c2c8",
 "site/lexend-latin-700-normal.woff2": "52dcdaa127bac4a5ea4c39ee17a3f454",
 "site/share-home.jpg": "bc97729bef2c1633d3f066a62c7fc35b",
 "site/short-1.jpg": "c1c093f37479cd4cc035c04388266d3b",
 "site/short-2.jpg": "8ea33ea71d6d24ce53558a43f77568df",
 "site/short-3.jpg": "22d34e9132d8b2182ad6a8199dc03754",
 "site/short-4.jpg": "605c9676e4aa9b8e9308a67575da6f4d",
 "site/video-1.jpg": "342d8660f4a1c10ffbd662538d7838b7",
 "site/video-2.jpg": "6f18ca11cf22e309b78b52efc64ee93b",
 "site/video-3.jpg": "661f7086b965de95ec16fe562566455c",
 "site/wood.jpg": "7f80901d2bb530d1b35283ea77256b3f"
};
const MORE = {
 "worksheets/How_Light_Is_Scattered_Worksheet.html": "57a0296636132c1f15592d2f1f560547",
 "worksheets/How_the_Heart_Pumps_Blood_Worksheet.html": "7306eea5d80f4fe54ca47b6fe75dfcf7",
 "worksheets/Mirage_Worksheet.html": "901c1afb5e405e5ff80a41b9292d770a",
 "worksheets/Object_Colours_Worksheet.html": "7f471b0945914a6063697ee1f8a7909c",
 "worksheets/Red_Sun_at_Sunset_Worksheet.html": "47183fb57235bff4e1a19260bb0b270f",
 "worksheets/Reflection_of_Light_Worksheet.html": "e823c5c9dfcf2716285c244c7e453fe9",
 "worksheets/Scattering_Lab_Worksheet.html": "8fb007eaa9fd508e93bf2e9b4f11e53d",
 "worksheets/Scattering_of_Light_Worksheet.html": "cb0665fab1d8ab0fbb9174d5f2152d4f",
 "worksheets/Sky_Clouds_and_Red_Sun_Worksheet.html": "40476de7444c21e72259058e47225f1a",
 "worksheets/What_Is_Scattering_Worksheet.html": "fb41021054ab1ddf5977dbbe376c345f"
};
const B = new URL('./', self.location).href;
const hex = async b => [...new Uint8Array(await crypto.subtle.digest('SHA-256', b))].map(x => x.toString(16).padStart(2, '0')).join('').slice(0, 32);
const good = async (r, h) => !!r && await hex(await r.arrayBuffer()) === h;

// Brings the stored copy of every listed file up to date. onlyHeld: leave files that this phone never stored.
async function sync(list, onlyHeld, tell = () => {}) {
  const c = await caches.open(C), all = Object.entries(list);
  let done = 0, ok = 0;
  for (const [p, h] of all) {
    const u = B + p;
    try {
      const old = await c.match(u);
      if (await good(old, h) || (!old && onlyHeld)) ok++;
      else {
        const r = await fetch(u, { cache: 'reload' });
        if (r.ok && await good(r.clone(), h)) { await c.put(u, r); ok++; }
      }
    } catch { /* no internet or no space: tried again next time */ }
    tell(++done, all.length);
  }
  return ok === all.length;
}
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(sync(CORE)); });
self.addEventListener('activate', e => { e.waitUntil(self.clients.claim().then(() => sync(MORE, true))); });
self.addEventListener('message', e => {
  if (e.data !== 'save-all' || !e.source) return;
  const s = e.source, n = Object.keys(CORE).length + Object.keys(MORE).length;
  e.waitUntil((async () => {
    const a = await sync(CORE, false, d => s.postMessage({ saved: d, of: n }));
    const b = await sync(MORE, false, d => s.postMessage({ saved: Object.keys(CORE).length + d, of: n }));
    s.postMessage({ finished: a && b });
  })());
});
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin || !u.href.startsWith(B) || e.request.headers.has('range')) return;
  const key = u.origin + u.pathname.replace(/index\.html$/, '');
  // Pages: the newest one with internet. If the internet is slow (4 s) or missing, the stored one opens.
  if (e.request.mode === 'navigate') {
    const net = fetch(e.request).then(r => {
      if (r.ok && !r.redirected) { const copy = r.clone(); e.waitUntil(caches.open(C).then(c => c.put(key, copy)).catch(() => {})); }
      return r;
    });
    e.respondWith((async () => {
      const held = await caches.match(key);
      if (!held) return net.catch(async () => (await caches.match(B + 'offline.html')) || Response.error());
      return Promise.race([net.then(r => r.ok ? r : held).catch(() => held), new Promise(f => setTimeout(f, 4000, held))]);
    })());
    e.waitUntil(net.catch(() => {}));
    return;
  }
  // Pictures and fonts that belong to the app: the stored copy first, it is the published one.
  if (u.pathname.slice(new URL(B).pathname.length) in CORE) e.respondWith(caches.match(key).then(r => r || fetch(e.request)));
});
