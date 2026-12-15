// Free book giveaway claims from thetaxperspective.com/free-book.
// Stores each claim in the KV namespace bound as FREE_BOOK. Export: GET /api/free-book?key=<admin key> (CSV).
const KEY_HASH = 'bec2265d6ba4622e9cfa7b2a45dba95fced1a39b4b256561bc6e594791980f16';
const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
const clean = (v, n) => String(v || '').replace(/[\r\n\t]+/g, ' ').trim().slice(0, n);
async function sha(t) { const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)); return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join(''); }
export async function onRequestPost({ request, env }) {
  let d; try { d = await request.json(); } catch { return json({ error: 'bad request' }, 400); }
  if (d && d.company) return json({ ok: true });
  const name = clean(d.name, 80), email = clean(d.email, 160).toLowerCase(), state = clean(d.state, 40), source = clean(d.source, 200);
  if (!name || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || !state) return json({ error: 'invalid' }, 400);
  if (!env.FREE_BOOK) return json({ error: 'storage not set up' }, 503);
  const id = 'claim:' + email;
  const prev = await env.FREE_BOOK.get(id);
  if (!prev) await env.FREE_BOOK.put(id, JSON.stringify({ name, email, state, source, at: new Date().toISOString(), country: request.cf && request.cf.country || '' }));
  return json({ ok: true });
}
export async function onRequestGet({ request, env }) {
  const k = new URL(request.url).searchParams.get('key') || '';
  if (!k || (await sha(k)) !== KEY_HASH) return new Response('Not found', { status: 404 });
  if (!env.FREE_BOOK) return new Response('Storage not set up', { status: 503 });
  const rows = [['Date', 'First name', 'Email', 'State', 'Source', 'Country']];
  let cursor;
  do {
    const l = await env.FREE_BOOK.list({ prefix: 'claim:', cursor });
    for (const x of l.keys) { const v = JSON.parse(await env.FREE_BOOK.get(x.name) || '{}'); rows.push([v.at, v.name, v.email, v.state, v.source, v.country]); }
    cursor = l.list_complete ? null : l.cursor;
  } while (cursor);
  rows.splice(1, rows.length, ...rows.slice(1).sort((a, b) => String(b[0]).localeCompare(String(a[0]))));
  const csv = rows.map(r => r.map(c => '"' + String(c ?? '').replace(/"/g, '""') + '"').join(',')).join('\n');
  return new Response(csv, { headers: { 'content-type': 'text/csv; charset=utf-8', 'content-disposition': 'attachment; filename="free-book-claims.csv"', 'cache-control': 'no-store' } });
}
