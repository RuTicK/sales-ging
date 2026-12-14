import { neon } from '@neondatabase/serverless';
import crypto from 'node:crypto';

let ready = null;
// Returns a SQL client; creates the two tables the first time, so any empty Postgres database works.
export async function db() {
  const url = process.env.DATABASE_URL || process.env.POSTGRES_URL;
  if (!url) throw Object.assign(new Error('DATABASE_URL is not set'), { status: 503 });
  const sql = neon(url);
  if (!ready) {
    ready = (async () => {
      await sql`CREATE TABLE IF NOT EXISTS results (id text PRIMARY KEY, session text, seller text, at bigint NOT NULL, data jsonb NOT NULL, created_at timestamptz DEFAULT now())`;
      await sql`CREATE TABLE IF NOT EXISTS config (key text PRIMARY KEY, data jsonb NOT NULL, updated_at timestamptz DEFAULT now())`;
    })().catch(e => { ready = null; throw e; });
  }
  await ready;
  return sql;
}

function same(a, b) {
  const x = Buffer.from(String(a || '')), y = Buffer.from(String(b || ''));
  return x.length === y.length && crypto.timingSafeEqual(x, y);
}

// ADMIN_PASSWORD is optional: when it is not set, the dashboard and settings are open to everyone with the link.
export function isAdmin(req) {
  const pw = process.env.ADMIN_PASSWORD;
  return !pw || same(req.headers['x-admin-password'], pw);
}

// TEST_CODE is optional: when it is not set, no access code is required.
export function testCodeOk(code) {
  const c = process.env.TEST_CODE;
  return !c || same(code, c);
}

// Only accept browser requests that come from this site's own page.
export function sameOrigin(req) {
  const host = String(req.headers['x-forwarded-host'] || req.headers.host || '');
  const src = String(req.headers.origin || req.headers.referer || '');
  try { return !!host && new URL(src).host === host; } catch { return false; }
}

export async function body(req) {
  if (req.body && typeof req.body === 'object') return req.body;
  if (typeof req.body === 'string') { try { return JSON.parse(req.body); } catch { return {}; } }
  return {};
}

export function send(res, status, data) {
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'no-store');
  res.status(status).send(JSON.stringify(data));
}

export function fail(res, e) {
  console.error(e);
  send(res, e.status || 500, { error: e.status ? e.message : 'server_error' });
}
