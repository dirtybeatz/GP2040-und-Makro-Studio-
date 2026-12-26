class GP2040Bridge {
  constructor(baseUrl = 'http://127.0.0.1:8787') {
    this.baseUrl = baseUrl.replace(/\/$/, '');
    this.state = 'OFFLINE'; // OFFLINE | PROXY_ONLY | CHECKING | ONLINE | BUSY | BLOCKED | ERROR
    this.device = null;
    this.detail = '';
    this.queue = Promise.resolve();
    this.timer = null;
    this.onStateChange = () => {};
  }

  setBaseUrl(url) {
    this.baseUrl = String(url || '').replace(/\/$/, '');
  }

  isLocalhost() {
    return /^http:\/\/(127\.0\.0\.1|localhost)(:\d+)?$/i.test(this.baseUrl);
  }

  setState(state, detail = '') {
    this.state = state;
    this.detail = detail;
    this.onStateChange(state, this.device, detail);
  }

  enqueue(task) {
    this.queue = this.queue.then(task, task);
    return this.queue;
  }

  request(path, { method = 'GET', body = null, timeout = 1500 } = {}) {
    return this.enqueue(async () => {
      const controller = new AbortController();
      const id = setTimeout(() => controller.abort(), timeout);
      try {
        const res = await fetch(`${this.baseUrl}${path}`, {
          method,
          headers: body ? { 'Content-Type': 'application/json' } : {},
          body: body ? JSON.stringify(body) : null,
          signal: controller.signal,
          cache: 'no-store'
        });
        const text = await res.text();
        if (!res.ok) {
          const err = new Error(`HTTP ${res.status}`);
          err.status = res.status;
          throw err;
        }
        await new Promise((r) => setTimeout(r, 60));
        return text ? JSON.parse(text) : {};
      } finally {
        clearTimeout(id);
      }
    });
  }

  async ping(manual = false) {
    if (this.state === 'BUSY') return;
    if (!manual && typeof document !== 'undefined' && document.visibilityState !== 'visible') return;
    if (manual) this.setState('CHECKING', 'Prüfe Verbindung…');

    try {
      this.device = await this.request('/api/getFirmwareVersion', { timeout: 1100 });
      this.setState('ONLINE');
    } catch (err) {
      this.device = null;
      if (err.status === 502 && this.isLocalhost()) {
        this.setState('PROXY_ONLY', 'Proxy läuft, Controller nicht im Web-Config-Modus');
        return;
      }
      const isHttpsBlocked =
        typeof location !== 'undefined' &&
        location.protocol === 'https:' &&
        this.baseUrl.startsWith('http://') &&
        !this.isLocalhost();
      if (isHttpsBlocked) {
        this.setState('BLOCKED', 'HTTPS blockiert http://192.168.7.1 – nutze den lokalen Proxy');
        return;
      }
      if (this.isLocalhost()) {
        try {
          await this.request('/bridge/health', { timeout: 600 });
          this.setState('PROXY_ONLY', 'Proxy läuft, Controller nicht erreichbar');
          return;
        } catch {}
        this.setState('OFFLINE', 'Lokal-Proxy (Start-Hub.cmd / gp2040-bridge.cmd) nicht gestartet');
        return;
      }
      this.setState('OFFLINE', err.message || 'Nicht erreichbar');
    }
  }

  startPolling(intervalMs = 4000) {
    this.stopPolling();
    if (intervalMs > 0) {
      this.ping();
      this.timer = setInterval(() => this.ping(), intervalMs);
    } else {
      this.ping(true);
    }
  }

  stopPolling() {
    clearInterval(this.timer);
  }

  async pushMacroSlot(slotIndex, newMacro) {
    this.setState('BUSY', `Schreibe Slot ${slotIndex + 1}...`);
    try {
      const current = await this.request('/api/getMacroAddonOptions', { timeout: 3000 });
      if (typeof localStorage !== 'undefined') {
        localStorage.setItem('gp2040_last_macro_snapshot', JSON.stringify(current));
      }
      if (!Array.isArray(current.macroList) || slotIndex < 0 || slotIndex >= current.macroList.length) {
        throw new Error(`Ungültiger Slot-Index: ${slotIndex}`);
      }
      current.macroList[slotIndex] = newMacro;
      await this.request('/api/setMacroAddonOptions', {
        method: 'POST',
        body: current,
        timeout: 5000
      });
      this.setState('ONLINE', `Slot ${slotIndex + 1} gespeichert`);
    } catch (err) {
      this.setState('ERROR', err.message);
      throw err;
    }
  }
}
