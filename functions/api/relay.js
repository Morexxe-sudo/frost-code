// /api/relay: Frost Code on the web (phones, the iPhone home-screen app, the Android app) talks to AI providers
// through here, because most providers don't accept calls from a web page (CORS). It forwards only to the AI
// services the app lists, passes the user's own key through without keeping it, keeps no log, and streams the
// answer back as it comes. Target: the x-fc-target header.
const HOSTS = [
  'opencode.ai', 'api.openai.com', 'api.anthropic.com', 'generativelanguage.googleapis.com', 'api.x.ai', 'api.meta.ai',
  'api.deepseek.com', 'api.minimax.io', 'api.z.ai', 'api.kimi.com', 'api.moonshot.ai', 'dashscope-intl.aliyuncs.com',
  'coding-intl.dashscope.aliyuncs.com', 'api.mistral.ai', 'openrouter.ai', 'api.groq.com', 'integrate.api.nvidia.com',
  'api.cerebras.ai', 'api.together.ai', 'api.together.xyz',
];
// pages that may use it: the site itself, the Android app (its pages are served from appassets), local testing
const ORIGINS = /^https:\/\/([a-z0-9-]+\.)?getfrostcode\.pages\.dev$|^https:\/\/appassets\.androidplatform\.net$|^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/;
const PASS = ['authorization', 'content-type', 'accept', 'x-api-key', 'anthropic-version', 'x-opencode-session', 'http-referer', 'x-title', 'x-goog-api-key'];

const cors = (origin) => (origin && ORIGINS.test(origin) ? {
  'Access-Control-Allow-Origin': origin, 'Vary': 'Origin', 'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
  'Access-Control-Allow-Headers': PASS.concat('x-fc-target').join(', '), 'Access-Control-Max-Age': '86400',
} : {});

export async function onRequest({ request }) {
  const origin = request.headers.get('origin');
  if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors(origin) });
  if (origin && !ORIGINS.test(origin)) return new Response('Not allowed', { status: 403 });
  let target;
  try { target = new URL(request.headers.get('x-fc-target') || ''); } catch { return new Response('No target', { status: 400, headers: cors(origin) }); }
  if (target.protocol !== 'https:' || !HOSTS.includes(target.hostname)) return new Response('That service is not on Frost Code\'s list', { status: 403, headers: cors(origin) });
  if (!['GET', 'POST'].includes(request.method)) return new Response('Method not allowed', { status: 405, headers: cors(origin) });
  const len = Number(request.headers.get('content-length') || 0);
  if (len > 8 << 20) return new Response('Too large', { status: 413, headers: cors(origin) });

  const headers = new Headers({ 'User-Agent': 'FrostCode/2.26 (Web)' });
  for (const k of PASS) { const v = request.headers.get(k); if (v) headers.set(k, v); }
  const res = await fetch(target.toString(), { method: request.method, headers, body: request.method === 'POST' ? request.body : undefined });
  const out = new Headers(cors(origin));
  for (const k of ['content-type', 'retry-after']) { const v = res.headers.get(k); if (v) out.set(k, v); }
  out.set('Cache-Control', 'no-store');
  out.set('Cross-Origin-Resource-Policy', 'cross-origin');
  return new Response(res.body, { status: res.status, headers: out });
}
