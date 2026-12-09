import { versions, json } from '../_lib.js';
// The list the page shows (no download addresses: those are handed out one ticket at a time).
export async function onRequestGet(ctx) {
  const list = await versions(ctx);
  return json({ versions: list.map(({ id, version, os, kind, size, date }) => ({ id, version, os, kind, size, date })) }, 200, { 'cache-control': 'public, max-age=120' });
}
