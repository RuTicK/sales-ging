import { db, body, send, fail, isAdmin, sameOrigin } from './_lib.js';

// Real hair photos the clinic uploads for the AI customers to send.
// Stored in the config table under keys "photo:<id>" so no new table is needed.
const CATS = ['m', 'front', 'crown', 'part', 'diffuse', 'bald', 'prev'];
const SEXES = ['m', 'f'];

export default async function handler(req, res) {
  try {
    const q = req.query || {};
    if (req.method === 'GET') {
      const sql = await db();
      if (q.id) {
        const rows = await sql`SELECT data FROM config WHERE key = ${'photo:' + String(q.id)}`;
        if (!rows.length) return send(res, 404, { error: 'not_found' });
        const d = rows[0].data;
        res.setHeader('Content-Type', d.mime || 'image/jpeg');
        res.setHeader('Cache-Control', 'public, max-age=86400, immutable');
        return res.status(200).send(Buffer.from(d.b64 || '', 'base64'));
      }
      const rows = await sql`SELECT key, data->>'cat' AS cat, data->>'sex' AS sex, data->>'at' AS at FROM config WHERE key LIKE 'photo:%' ORDER BY key`;
      return send(res, 200, { photos: rows.map(r => ({ id: r.key.slice(6), cat: r.cat, sex: r.sex || '', at: Number(r.at) || 0 })) });
    }
    if (req.method === 'POST') {
      if (!isAdmin(req)) return send(res, 401, { error: 'admin_required' });
      if (!sameOrigin(req)) return send(res, 403, { error: 'forbidden' });
      const b = await body(req);
      const cat = String(b.cat || '');
      if (!CATS.includes(cat)) return send(res, 400, { error: 'bad_category' });
      const sex = SEXES.includes(b.sex) ? b.sex : '';
      const m = /^data:(image\/(?:jpeg|png|webp));base64,([A-Za-z0-9+/=]+)$/.exec(String(b.img || ''));
      if (!m) return send(res, 400, { error: 'bad_image' });
      if (m[2].length > 700000) return send(res, 413, { error: 'too_large' });
      const id = 'p' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
      const sql = await db();
      await sql`INSERT INTO config (key, data, updated_at) VALUES (${'photo:' + id}, ${JSON.stringify({ cat, sex, mime: m[1], b64: m[2], at: Date.now() })}::jsonb, now())`;
      return send(res, 200, { ok: true, id });
    }
    if (req.method === 'PATCH') {
      if (!isAdmin(req)) return send(res, 401, { error: 'admin_required' });
      if (!sameOrigin(req)) return send(res, 403, { error: 'forbidden' });
      if (!q.id) return send(res, 400, { error: 'id_required' });
      const b = await body(req);
      const patch = {};
      if (b.sex !== undefined) { if (!SEXES.includes(b.sex)) return send(res, 400, { error: 'bad_sex' }); patch.sex = b.sex; }
      if (b.cat !== undefined) { if (!CATS.includes(b.cat)) return send(res, 400, { error: 'bad_category' }); patch.cat = b.cat; }
      if (!Object.keys(patch).length) return send(res, 400, { error: 'nothing_to_update' });
      const sql = await db();
      const rows = await sql`UPDATE config SET data = data || ${JSON.stringify(patch)}::jsonb, updated_at = now() WHERE key = ${'photo:' + String(q.id)} RETURNING key`;
      return send(res, 200, { ok: true, updated: rows.length });
    }
    if (req.method === 'DELETE') {
      if (!isAdmin(req)) return send(res, 401, { error: 'admin_required' });
      if (!sameOrigin(req)) return send(res, 403, { error: 'forbidden' });
      if (!q.id) return send(res, 400, { error: 'id_required' });
      const sql = await db();
      const rows = await sql`DELETE FROM config WHERE key = ${'photo:' + String(q.id)} RETURNING key`;
      return send(res, 200, { ok: true, deleted: rows.length });
    }
    send(res, 405, { error: 'method_not_allowed' });
  } catch (e) { fail(res, e); }
}
