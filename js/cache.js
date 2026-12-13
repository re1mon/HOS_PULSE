const PREFIX = 'hos-pulse:v1:'; const memory = new Map();
function stored(key) { try { return globalThis.localStorage?.getItem(PREFIX + key) ?? null; } catch { return null; } }
function rawValue(key) { return memory.get(key) ?? stored(key); }
export function readCache(key, maxAge) { const raw = rawValue(key); if (!raw) return null; try { const item = JSON.parse(raw); if (Date.now() - item.savedAt > maxAge) return null; return item.data; } catch { return null; } }
export function writeCache(key, data) { const item = JSON.stringify({ savedAt:Date.now(), data }); memory.set(key, item); try { globalThis.localStorage?.setItem(PREFIX + key, item); } catch { /* iframe or private mode: memory cache remains available */ } }
export function readStaleCache(key) { const raw = rawValue(key); try { return raw ? JSON.parse(raw).data : null; } catch { return null; } }
