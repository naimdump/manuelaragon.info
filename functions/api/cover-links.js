// Saves the magazine links typed on /magazine-links/ (needs a KV namespace bound as COVER_LINKS).
const TITLES = new Set(["Finance Republic", "Business", "Hollywood", "America Journals", "Executive", "Elite Weekly", "Qatar Arabia", "Meet Manuel", "CEO Times", "Entrepreneur Mirror", "Legacy Makers", "MSN", "New York", "Times", "CEO Verve", "Dubai"]);
const KEY = 'cover-links';
const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
export async function onRequestGet({ env }) {
  if (!env.COVER_LINKS) return json({ error: 'storage not set up' }, 503);
  return json({ links: (await env.COVER_LINKS.get(KEY, 'json')) || {} });
}
export async function onRequestPost({ request, env }) {
  if (!env.COVER_LINKS) return json({ error: 'storage not set up' }, 503);
  let body; try { body = await request.json(); } catch { return json({ error: 'bad request' }, 400); }
  const cur = (await env.COVER_LINKS.get(KEY, 'json')) || {};
  for (const [t, u] of Object.entries(body || {})) {
    if (!TITLES.has(t) || typeof u !== 'string' || u.length > 600) continue;
    if (u === '') delete cur[t]; else if (/^https?:\/\/[^\s"'<>]+\.[^\s"'<>]+$/i.test(u)) cur[t] = u;
  }
  await env.COVER_LINKS.put(KEY, JSON.stringify(cur));
  return json({ ok: true, links: cur });
}
