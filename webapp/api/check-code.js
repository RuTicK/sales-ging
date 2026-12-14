import { body, send, testCodeOk, isAdmin } from './_lib.js';

export default async function handler(req, res) {
  if (req.method !== 'POST') return send(res, 405, { error: 'method_not_allowed' });
  const b = await body(req);
  if (b.kind === 'admin') return send(res, isAdmin(req) ? 200 : 401, { ok: isAdmin(req) });
  const ok = testCodeOk(b.code);
  send(res, ok ? 200 : 401, { ok });
}
