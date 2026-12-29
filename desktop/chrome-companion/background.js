/* ROMarrNG Companion MV3 Service Worker:
 * - Standalone: Chrome download manager, same-origin page crawler, local history.
 * - Remote: Push detected/context-menu links to ROMarrNG via POST /api/v1/release/push,
 *   check server status, and open/focus ROMarrNG tabs.
 */
importScripts('scanner.js');

const STORAGE_KEYS = {
  SERVER: 'romarr_server_profile',
  HISTORY: 'romarr_link_history'
};

const MAX_HISTORY = 100;
const SENSITIVE_QUERY_KEY = /(?:api[_-]?key|auth|code|credential|jwt|password|secret|session|signature|token)/i;

function normalizeServerUrl(raw) {
  const text = String(raw || '').trim();
  if (!text) return '';
  const url = new URL(text);
  if (!['http:', 'https:'].includes(url.protocol) || url.username || url.password ||
      url.search || url.hash || (url.pathname && url.pathname !== '/')) {
    throw new Error('Use a server origin only; credentials, paths, queries and fragments are not allowed.');
  }
  const localHost = ['localhost', '127.0.0.1', '[::1]'].includes(url.hostname) ||
      url.hostname.endsWith('.localhost');
  if (url.protocol !== 'https:' && !localHost) {
    throw new Error('Use HTTPS for remote servers. HTTP is allowed only on localhost.');
  }
  return url.origin;
}

function redactHistoryUrl(raw) {
  const text = String(raw || '').split('#', 1)[0];
  const q = text.indexOf('?');
  if (q < 0) return text;
  const params = new URLSearchParams(text.slice(q + 1));
  for (const key of params.keys()) {
    if (SENSITIVE_QUERY_KEY.test(key)) params.set(key, '[redacted]');
  }
  const query = params.toString();
  return text.slice(0, q) + (query ? `?${query}` : '');
}

async function getServerProfile() {
  const data = await chrome.storage.local.get(STORAGE_KEYS.SERVER);
  return data[STORAGE_KEYS.SERVER] || { url: '', apiKey: '', defaultPlatform: '' };
}

async function saveServerProfile(profile) {
  let cleanUrl;
  try {
    cleanUrl = normalizeServerUrl(profile.url);
  } catch (err) {
    return { ok: false, error: err.message || 'Invalid server URL.' };
  }
  const clean = {
    url: cleanUrl,
    apiKey: cleanUrl ? String(profile.apiKey || '').trim().slice(0, 4096) : '',
    defaultPlatform: (profile.defaultPlatform || '').trim().toLowerCase()
  };
  await chrome.storage.local.set({ [STORAGE_KEYS.SERVER]: clean });
  return { ok: true, profile: clean };
}

async function recordHistory(entry) {
  const data = await chrome.storage.local.get(STORAGE_KEYS.HISTORY);
  const list = Array.isArray(data[STORAGE_KEYS.HISTORY]) ? data[STORAGE_KEYS.HISTORY] : [];
  const safeUrl = redactHistoryUrl(entry.url);
  const safe = {
    ...entry,
    title: !entry.title || entry.title === entry.url
      ? safeUrl
      : String(entry.title).slice(0, 200),
    url: safeUrl
  };
  list.unshift({
    ...safe,
    at: new Date().toISOString()
  });
  await chrome.storage.local.set({ [STORAGE_KEYS.HISTORY]: list.slice(0, MAX_HISTORY) });
}

async function downloadLocally(item) {
  if (!ROMarrScanner.isSafeHttpOrMagnet(item.url) || item.url.toLowerCase().startsWith('magnet:?')) {
    return { ok: false, error: 'Direct HTTP(S) URL required for Chrome downloads.' };
  }
  try {
    const id = await chrome.downloads.download({
      url: item.url,
      conflictAction: 'uniquify'
    });
    await recordHistory({
      mode: 'standalone',
      action: 'download',
      title: item.title || item.url,
      url: item.url,
      platform: item.platform || '',
      ok: true,
      detail: `Chrome download #${id}`
    });
    return { ok: true, downloadId: id };
  } catch (err) {
    return { ok: false, error: err && err.message ? err.message : String(err) };
  }
}

async function pushToRomarr(item) {
  const profile = await getServerProfile();
  if (!profile.url) {
    return { ok: false, error: 'Configure your ROMarrNG server URL in the Remote tab first.' };
  }
  let serverUrl;
  try {
    serverUrl = normalizeServerUrl(profile.url);
  } catch (err) {
    return { ok: false, error: err.message || 'Invalid ROMarrNG server URL.' };
  }
  if (!item || !ROMarrScanner.isSafeHttpOrMagnet(item.url)) {
    return { ok: false, error: 'Only HTTP(S) and magnet links can be sent to ROMarrNG.' };
  }
  const platform = (item.platform || profile.defaultPlatform || '').trim().toLowerCase();
  if (!platform) {
    return { ok: false, error: 'Select a platform (or set a Default Platform in Remote settings) before sending to ROMarrNG.' };
  }
  const headers = { 'Content-Type': 'application/json', 'Accept': 'application/json' };
  if (profile.apiKey) headers['X-Api-Key'] = profile.apiKey;
  const payload = {
    download_url: item.url,
    platform,
    title: (item.title || '').slice(0, 200) || undefined,
    protocol: item.protocol || undefined
  };
  try {
    const resp = await fetch(`${serverUrl}/api/v1/release/push`, {
      method: 'POST',
      headers,
      body: JSON.stringify(payload)
    });
    const body = await resp.json().catch(() => ({}));
    const ok = resp.ok && body.ok !== false;
    await recordHistory({
      mode: 'remote',
      action: 'push',
      title: item.title || item.url,
      url: item.url,
      platform,
      ok,
      detail: ok ? `Sent to ROMarrNG (${body.protocol || payload.protocol || 'auto'})` : (body.error || `HTTP ${resp.status}`)
    });
    return ok ? { ok: true, result: body } : { ok: false, error: body.error || `ROMarrNG returned HTTP ${resp.status}` };
  } catch (err) {
    const msg = err && err.message ? err.message : String(err);
    await recordHistory({
      mode: 'remote',
      action: 'push',
      title: item.title || item.url,
      url: item.url,
      platform,
      ok: false,
      detail: msg
    });
    return { ok: false, error: msg };
  }
}

async function checkServerStatus() {
  const profile = await getServerProfile();
  if (!profile.url) return { configured: false, ok: false };
  let serverUrl;
  try {
    serverUrl = normalizeServerUrl(profile.url);
  } catch (err) {
    return { configured: true, ok: false, error: err.message || 'Invalid ROMarrNG server URL.' };
  }
  const headers = { 'Accept': 'application/json' };
  if (profile.apiKey) headers['X-Api-Key'] = profile.apiKey;
  try {
    const r = await fetch(`${serverUrl}/api/v1/system/status`, { headers });
    if (!r.ok) return { configured: true, ok: false, error: `HTTP ${r.status}` };
    const d = await r.json();
    return {
      configured: true,
      ok: true,
      version: d.version || '',
      platforms: d.platforms || 0,
      dats: d.dats || 0
    };
  } catch (err) {
    return { configured: true, ok: false, error: err && err.message ? err.message : 'Unreachable' };
  }
}

async function crawlSameOrigin(startUrl, candidates, maxPages) {
  const limit = Math.max(1, Math.min(Number(maxPages) || 10, 25));
  const visited = new Set([startUrl]);
  const queue = (Array.isArray(candidates) ? candidates : []).slice(0, 200);
  const foundMap = new Map();
  let crawled = 0;

  while (queue.length > 0 && crawled < limit) {
    const nextUrl = queue.shift();
    if (!nextUrl || visited.has(nextUrl)) continue;
    visited.add(nextUrl);
    crawled += 1;
    try {
      const resp = await fetch(nextUrl, { credentials: 'include' });
      const ct = (resp.headers.get('content-type') || '').toLowerCase();
      if (!resp.ok || !ct.includes('text/html')) continue;
      const html = await resp.text();
      const titleMatch = /<title[^>]*>([\s\S]*?)<\/title>/i.exec(html);
      const pageTitle = titleMatch ? titleMatch[1].replace(/\s+/g, ' ').trim() : '';
      const parsed = ROMarrScanner.extractFromHtml(html, nextUrl, pageTitle);
      for (const link of parsed.links) {
        if (!foundMap.has(link.url)) foundMap.set(link.url, link);
      }
      for (const sub of parsed.crawlCandidates) {
        if (!visited.has(sub) && queue.length < 200) queue.push(sub);
      }
    } catch (_) {
      // Skip unreachable subpages cleanly
    }
  }
  return { ok: true, crawled, links: Array.from(foundMap.values()) };
}

chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.removeAll(() => {
    chrome.contextMenus.create({
      id: 'romarr-send-link',
      title: 'Send link to ROMarrNG',
      contexts: ['link']
    });
    chrome.contextMenus.create({
      id: 'romarr-download-link',
      title: 'Download with ROMarrNG Companion',
      contexts: ['link']
    });
  });
});

chrome.contextMenus.onClicked.addListener(async (info, tab) => {
  if (!info.linkUrl) return;
  const item = ROMarrScanner.classifyLink(info.linkUrl, info.selectionText || '', tab ? tab.title : '') || {
    url: info.linkUrl,
    title: ROMarrScanner.filenameForUrl(info.linkUrl, info.selectionText || ''),
    protocol: undefined,
    platform: ROMarrScanner.guessPlatform(info.selectionText || '', info.linkUrl, tab ? tab.title : '')
  };
  if (info.menuItemId === 'romarr-send-link') {
    await pushToRomarr(item);
  } else if (info.menuItemId === 'romarr-download-link') {
    await downloadLocally(item);
  }
});

chrome.runtime.onMessage.addListener((msg, _sender, sendResponse) => {
  (async () => {
    if (!msg || !msg.type) return sendResponse({ ok: false, error: 'Missing message type' });
    if (msg.type === 'getProfile') return sendResponse({ ok: true, profile: await getServerProfile() });
    if (msg.type === 'saveProfile') return sendResponse(await saveServerProfile(msg.profile || {}));
    if (msg.type === 'checkStatus') return sendResponse(await checkServerStatus());
    if (msg.type === 'download') return sendResponse(await downloadLocally(msg.item));
    if (msg.type === 'push') return sendResponse(await pushToRomarr(msg.item));
    if (msg.type === 'crawl') return sendResponse(await crawlSameOrigin(msg.startUrl, msg.candidates, msg.maxPages));
    if (msg.type === 'getHistory') {
      const data = await chrome.storage.local.get(STORAGE_KEYS.HISTORY);
      return sendResponse({ ok: true, items: data[STORAGE_KEYS.HISTORY] || [] });
    }
    if (msg.type === 'clearHistory') {
      await chrome.storage.local.set({ [STORAGE_KEYS.HISTORY]: [] });
      return sendResponse({ ok: true });
    }
    if (msg.type === 'openServerRoute') {
      const profile = await getServerProfile();
      if (!profile.url) return sendResponse({ ok: false, error: 'No server URL configured' });
      const target = `${profile.url}/${(msg.hash || '').replace(/^\/+/, '')}`;
      await chrome.tabs.create({ url: target });
      return sendResponse({ ok: true });
    }
    if (msg.type === 'openFullApp') {
      const appUrl = chrome.runtime.getURL('app.html');
      const existing = await chrome.tabs.query({ url: appUrl });
      if (existing && existing.length) {
        await chrome.tabs.update(existing[0].id, { active: true });
        if (existing[0].windowId) await chrome.windows.update(existing[0].windowId, { focused: true });
      } else {
        await chrome.windows.create({ url: appUrl, type: 'popup', width: 1280, height: 820 });
      }
      return sendResponse({ ok: true });
    }
    if (msg.type === 'listTabs') {
      const tabs = await chrome.tabs.query({});
      const httpTabs = tabs
        .filter((t) => t.id && t.url && /^https?:\/\//i.test(t.url))
        .map((t) => ({ id: t.id, title: t.title || '', url: t.url }));
      return sendResponse({ ok: true, tabs: httpTabs });
    }
    if (msg.type === 'scanTab') {
      try {
        const expectedUrl = msg.expectedUrl;
        if (typeof expectedUrl !== 'string' || !/^https?:\/\//i.test(expectedUrl)) {
          return sendResponse({ ok: false, error: 'Refresh tabs and select a page before scanning.' });
        }
        const tabId = Number(msg.tabId);
        const tab = await chrome.tabs.get(tabId);
        if (tab.url !== expectedUrl) return sendResponse({ ok: false, error: 'Tab changed; refresh tabs before scanning.' });
        const results = await chrome.scripting.executeScript({
          target: { tabId },
          args: [expectedUrl],
          func: (url) => window.location.href === url ? {
            html: document.documentElement ? document.documentElement.outerHTML : '',
            title: document.title || '',
            url: window.location.href
          } : null
        });
        const snap = results && results[0] && results[0].result;
        if (!snap || snap.url !== expectedUrl) return sendResponse({ ok: false, error: 'Tab changed or could not be read; refresh tabs before scanning.' });
        const parsed = ROMarrScanner.extractFromHtml(snap.html, snap.url, snap.title);
        return sendResponse({ ok: true, ...parsed });
      } catch (err) {
        return sendResponse({ ok: false, error: err && err.message ? err.message : String(err) });
      }
    }
    if (msg.type === 'listDownloads') {
      const items = await chrome.downloads.search({ limit: 40, orderBy: ['-startTime'] });
      return sendResponse({ ok: true, items });
    }
    if (msg.type === 'controlDownload') {
      const id = Number(msg.id);
      if (msg.action === 'pause') await chrome.downloads.pause(id);
      else if (msg.action === 'resume') await chrome.downloads.resume(id);
      else if (msg.action === 'cancel') await chrome.downloads.cancel(id);
      else if (msg.action === 'show') chrome.downloads.show(id);
      return sendResponse({ ok: true });
    }
    return sendResponse({ ok: false, error: `Unknown type: ${msg.type}` });
  })().catch(() => sendResponse({ ok: false, error: 'ROMarr companion request failed.' }));
  return true;
});
