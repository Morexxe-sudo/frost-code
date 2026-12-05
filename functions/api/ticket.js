import { makeTicket, count, isBot, json, LIMIT } from '../_lib.js';
// A short-lived signed ticket for one download. The page asks for it with a header a plain link can't send.
export async function onRequestPost({ request, env }) {
  if (request.headers.get('x-fc') !== '1' || isBot(request)) return json({ error: 'not allowed' }, 403);
  if ((await count(env, request)) >= LIMIT) return json({ busy: true });
  return json({ t: await makeTicket(env, request.headers.get('user-agent') || '') });
}
export const onRequestGet = () => json({ error: 'POST with the header X-FC: 1' }, 405);
