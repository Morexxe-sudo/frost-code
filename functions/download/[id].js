import { versions, pick, checkTicket, count, countCookie, isBot, LIMIT } from '../_lib.js';
// /download/<version>?t=<ticket>: counts the download and sends the browser straight to the installer on GitHub.
export async function onRequestGet(ctx) {
  const { request, env, params } = ctx, url = new URL(request.url), home = new URL('/', url);
  const back = (hash) => Response.redirect(new URL('/' + hash, url).toString(), 303);
  if (isBot(request)) return new Response('Not found', { status: 404 });
  if (!(await checkTicket(env, request.headers.get('user-agent') || '', url.searchParams.get('t')))) return back('#get');
  const n = await count(env, request);
  if (n >= LIMIT) return back('#busy');
  const v = pick(await versions(ctx), params.id);
  if (!v) return Response.redirect(home.toString(), 303);
  return new Response(null, { status: 302, headers: { location: v.url, 'set-cookie': await countCookie(env, n + 1), 'cache-control': 'no-store', 'referrer-policy': 'no-referrer' } });
}
