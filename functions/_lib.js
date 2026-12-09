// Shared by the site's functions: the version list, signed tickets and the daily download count.
const RAW = 'https://raw.githubusercontent.com/Morexxe-sudo/frostcore-updates/main/';
const enc = new TextEncoder();
let cache = { at: 0, list: null };

/** Every version the site offers, newest first. The static list ships with the site; the update channel's
 *  manifests add a newer release the moment it is published, without redeploying the site. */
export async function versions(ctx) {
  if (cache.list && Date.now() - cache.at < 5 * 60e3) return cache.list;
  let list = [];
  try { list = (await (await ctx.env.ASSETS.fetch(new URL('/versions.json', ctx.request.url))).json()).versions; } catch {}
  for (const [file, os] of [['manifest-win.json', 'win'], ['manifest-win7.json', 'win7']]) {
    try {
      const r = await fetch(RAW + file, { cf: { cacheTtl: 300 } });
      if (!r.ok) continue;
      const m = await r.json(), id = os === 'win7' ? m.version + '-win7' : m.version;
      if (m.full?.url && !list.some((v) => v.id === id))
        list.push({ id, version: m.version, os, size: m.full.size, url: m.full.url, sha256: m.full.sha256 });
      // the portable copy (a zip: unzip and run, nothing installed), offered beside the installer
      if (m.portable?.url && !list.some((v) => v.id === m.version + '-portable'))
        list.push({ id: m.version + '-portable', version: m.version, os: 'portable', size: m.portable.size, url: m.portable.url, sha256: m.portable.sha256 });
    } catch {}
  }
  // Linux: every release's installers (AppImage, .deb, .rpm, .pacman, .tar.gz), written by tools/desktop/publish_update.sh
  try {
    const r = await fetch(RAW + 'linux.json', { cf: { cacheTtl: 300 } });
    if (r.ok) for (const rel of (await r.json()).releases || [])
      for (const f of rel.files || []) {
        const id = rel.version + '-' + f.kind;
        if (f.url && !list.some((v) => v.id === id)) list.push({ id, version: rel.version, os: 'linux', kind: f.kind, date: rel.date, size: f.size, url: f.url, sha256: f.sha256 });
      }
  } catch {}
  const key = (v) => v.version.split('.').map((n) => n.padStart(4, '0')).join('.') + (v.os === 'win' ? '2' : v.os === 'portable' ? '1' : '0');
  list.sort((a, b) => (key(a) < key(b) ? 1 : -1));
  cache = { at: Date.now(), list };
  return list;
}

export function pick(list, id) {
  if (!id || id === 'latest') return list.find((v) => v.os === 'win');
  if (id === 'latest-win7') return list.find((v) => v.os === 'win7');
  if (id === 'latest-portable') return list.find((v) => v.os === 'portable');
  const lx = /^latest-(appimage|deb|rpm|pacman|tar)$/.exec(id || '');
  if (lx) return list.find((v) => v.os === 'linux' && v.kind === lx[1]);
  return list.find((v) => v.id === id);
}

async function hmac(secret, text) {
  const k = await crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const sig = new Uint8Array(await crypto.subtle.sign('HMAC', k, enc.encode(text)));
  return btoa(String.fromCharCode(...sig.slice(0, 18))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}
const secret = (env) => env.DL_KEY || 'frost-code-dev-only';
const day = () => new Date().toISOString().slice(0, 10);

export async function makeTicket(env, ua) {
  const ts = Date.now().toString(36);
  return ts + '.' + (await hmac(secret(env), 't|' + ts + '|' + ua));
}
export async function checkTicket(env, ua, t) {
  const [ts, sig] = String(t || '').split('.');
  if (!ts || !sig) return false;
  const age = Date.now() - parseInt(ts, 36);
  if (!(age >= 0 && age < 15 * 60e3)) return false;
  return sig === (await hmac(secret(env), 't|' + ts + '|' + ua));
}

export const LIMIT = 5;
/** Today's downloads from this browser, from a signed cookie (a forged or old one counts as zero). */
export async function count(env, request) {
  const m = /(?:^|;\s*)fcd=([^;]+)/.exec(request.headers.get('cookie') || '');
  if (!m) return 0;
  const [d, n, sig] = decodeURIComponent(m[1]).split('.');
  if (d !== day() || sig !== (await hmac(secret(env), 'c|' + d + '|' + n))) return 0;
  return parseInt(n, 10) || 0;
}
export async function countCookie(env, n) {
  const d = day();
  return `fcd=${encodeURIComponent(d + '.' + n + '.' + (await hmac(secret(env), 'c|' + d + '|' + n)))}; Path=/; Max-Age=172800; HttpOnly; Secure; SameSite=Lax`;
}

// Crawlers and scrapers that say who they are. Assistants fetching for a person (ChatGPT-User, Claude-User,
// Perplexity-User and the like) are welcome, so they are let through first.
const AGENT = /(ChatGPT-User|Claude-User|Claude-Web|Perplexity-User|OAI-Operator|Google-Agent|MistralAI-User|DuckAssistBot|Gemini|Copilot)/i;
const BOT = /(bot\b|bot\/|crawl|spider|slurp|scrapy|scraper|httrack|masscan|zgrab|nikto|semrush|ahrefs|mj12|dotbot|petalbot|bytespider|ccbot|gptbot|claudebot|amazonbot|applebot|facebookexternalhit)/i;
export function isBot(request) {
  const ua = request.headers.get('user-agent') || '';
  if (AGENT.test(ua)) return false;
  return !ua || BOT.test(ua);
}

export const json = (body, status = 200, headers = {}) =>
  new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...headers } });
