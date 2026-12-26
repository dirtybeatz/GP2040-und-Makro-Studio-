/* GP2040-CE Tools Hub — Service Worker (v7)
 * Strategie: Network-First mit Cache-Fallback für statische App-Dateien.
 * WICHTIG: /api/*, /bridge/*, /downloads/*, /backups/* und Nicht-GET-Anfragen
 *          werden niemals abgefangen oder zwischengespeichert.
 */
'use strict';

const CACHE_PREFIX = 'gp2040-hub-shell-';
const CACHE_NAME = `${CACHE_PREFIX}v11`;

const PRECACHE_URLS = [
  './gp2040-hub.html',
  './gp2040-ce-macros-offline.html',
  './fleet-manager.html',
  './gpio-pinout-planner.html',
  './eeprom-budget-calc.html',
  './profile-matrix.html',
  './flash-bank-builder.html',
  './boardconfig-diff.html',
  './combo-timing-analyzer.html',
  './oled-splash-editor.html',
  './pico2w-wireless.html',
  './hub-diagnostics.html',
  './usb-power-budget.html',
  './uf2-inspector.html',
  './web-serial-monitor.html',
  './web-config.html',
  './gp2040-bridge-client.js',
  './manifest.json',
  './icons/icon.svg',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/icon.ico'
];

function isBypassPath(pathname) {
  const p = pathname.toLowerCase();
  if (
    p.startsWith('/api/') ||
    p.startsWith('/bridge/') ||
    p.startsWith('/downloads/') ||
    p.startsWith('/backups/') ||
    p.includes('/api/') ||
    p.includes('/bridge/')
  ) {
    return true;
  }
  return /\.(uf2|zip|bundle|py|cmd|bat|ps1|log)$/i.test(p);
}

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(async (cache) => {
      // Einzeln cachen, damit eine optionale fehlende Datei nicht die gesamte Installation abbricht
      await Promise.allSettled(
        PRECACHE_URLS.map(async (url) => {
          try {
            const req = new Request(url, { cache: 'no-cache' });
            const res = await fetch(req);
            if (res && res.ok) await cache.put(req, res.clone());
          } catch {}
        })
      );
    }).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(
        keys
          .filter((k) => k.startsWith(CACHE_PREFIX) && k !== CACHE_NAME)
          .map((k) => caches.delete(k))
      )
    ).then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const { request } = event;
  if (request.method !== 'GET') return;

  let url;
  try {
    url = new URL(request.url);
  } catch {
    return;
  }

  // Nur eigene Origin und kein API-/Bridge-/Download-Pfad
  if (url.origin !== self.location.origin) return;
  if (url.pathname.endsWith('/sw.js')) return;
  if (isBypassPath(url.pathname)) return;

  // Network-First: liefert bei laufender Bridge immer den aktuellsten Stand,
  // faellt offline (oder wenn Start-Hub.cmd noch nicht laeuft) auf den Cache zurueck.
  event.respondWith(
    fetch(request, { cache: 'no-cache' })
      .then((response) => {
        if (response && response.ok && response.type === 'basic') {
          const clone = response.clone();
          const cacheKey = new Request(`${url.origin}${url.pathname}`, { method: 'GET' });
          caches.open(CACHE_NAME).then((cache) => cache.put(cacheKey, clone)).catch(() => {});
        }
        return response;
      })
      .catch(async () => {
        const cached = await caches.match(request, { ignoreSearch: true });
        if (cached) return cached;
        if (request.mode === 'navigate') {
          const fallback = await caches.match('./gp2040-hub.html', { ignoreSearch: true });
          if (fallback) return fallback;
        }
        return new Response('Offline — Datei ist nicht im PWA-Cache.', {
          status: 503,
          headers: { 'Content-Type': 'text/plain; charset=utf-8' }
        });
      })
  );
});

self.addEventListener('message', (event) => {
  const msg = event.data;
  if (!msg || typeof msg !== 'object') return;
  if (msg.type === 'SKIP_WAITING') {
    self.skipWaiting();
  } else if (msg.type === 'CLEAR_CACHE') {
    event.waitUntil(
      caches.keys()
        .then((keys) => Promise.all(keys.filter((k) => k.startsWith(CACHE_PREFIX)).map((k) => caches.delete(k))))
        .then(() => event.ports?.[0]?.postMessage({ ok: true }))
    );
  }
});
