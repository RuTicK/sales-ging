import { db, body, send, fail, isAdmin } from './_lib.js';

export default async function handler(req, res) {
  try {
    const sql = await db();
    if (req.method === 'GET') {
      const rows = await sql`SELECT data FROM config WHERE key = 'clinic'`;
      return send(res, 200, { exists: rows.length > 0, data: rows[0] ? rows[0].data : null });
    }
    if (req.method === 'POST') {
      if (!isAdmin(req)) return send(res, 401, { error: 'admin_required' });
      const b = await body(req);
      const d = b.data || {};
      const clean = {
        info: String(d.info || '').slice(0, 20000),
        sla: Math.max(10, Math.min(3600, Math.round(+d.sla || 120))),
        n: Math.max(1, Math.min(7, Math.round(+d.n || 5))),
        min: Math.max(3, Math.min(90, Math.round(+d.min || 15))),
        sheet: d.sheet !== false,
        showRes: d.showRes === true,
        at: Date.now()
      };
      await sql`INSERT INTO config (key, data, updated_at) VALUES ('clinic', ${JSON.stringify(clean)}::jsonb, now())
                ON CONFLICT (key) DO UPDATE SET data = EXCLUDED.data, updated_at = now()`;
      return send(res, 200, { ok: true });
    }
    send(res, 405, { error: 'method_not_allowed' });
  } catch (e) { fail(res, e); }
}
