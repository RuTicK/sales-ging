import { db, body, send, fail, isAdmin, testCodeOk, sameOrigin } from './_lib.js';

export default async function handler(req, res) {
  try {
    if (req.method === 'GET') {
      if (!isAdmin(req)) return send(res, 401, { error: 'admin_required' });
      const sql = await db();
      const rows = await sql`SELECT data FROM results ORDER BY at DESC LIMIT 2000`;
      return send(res, 200, { rows: rows.map(r => r.data) });
    }
    if (req.method === 'POST') {
      const b = await body(req);
      if (!isAdmin(req) && (!sameOrigin(req) || !testCodeOk(b.code))) return send(res, 401, { error: 'bad_code' });
      const r = b.rec || {};
      const id = String(r.id || '').slice(0, 80);
      if (!id || !r.at) return send(res, 400, { error: 'bad_record' });
      const json = JSON.stringify(r);
      if (json.length > 800000) return send(res, 413, { error: 'too_large' });
      const sql = await db();
      await sql`INSERT INTO results (id, session, seller, at, data) VALUES (${id}, ${String(r.session || '')}, ${String(r.seller || '').slice(0, 120)}, ${Number(r.at)}, ${json}::jsonb)
                ON CONFLICT (id) DO UPDATE SET data = EXCLUDED.data`;
      return send(res, 200, { ok: true });
    }
    if (req.method === 'DELETE') {
      if (!isAdmin(req)) return send(res, 401, { error: 'admin_required' });
      const id = String((req.query && req.query.id) || '');
      if (!id) return send(res, 400, { error: 'id_required' });
      const sql = await db();
      await sql`DELETE FROM results WHERE id = ${id}`;
      return send(res, 200, { ok: true });
    }
    send(res, 405, { error: 'method_not_allowed' });
  } catch (e) { fail(res, e); }
}
