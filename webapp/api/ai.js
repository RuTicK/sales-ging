import { body, send, testCodeOk } from './_lib.js';

const MODELS = { quick: 'claude-haiku-5-5', default: 'claude-sonnet-5-5', complex: 'claude-sonnet-5-5' };

export default async function handler(req, res) {
  if (req.method !== 'POST') return send(res, 405, { error: 'method_not_allowed' });
  const key = process.env.ANTHROPIC_API_KEY;
  if (!key) return send(res, 503, { error: 'ai_not_configured' });
  const b = await body(req);
  if (!testCodeOk(b.code)) return send(res, 401, { error: 'bad_code' });
  const prompt = String(b.prompt || '');
  if (!prompt || prompt.length > 24000) return send(res, 400, { error: 'bad_prompt' });
  const model = MODELS[b.tier] || MODELS.default;
  try {
    const r = await fetch('https://api.anthropic.com/v1/messages', {
      method: 'POST',
      headers: { 'content-type': 'application/json', 'x-api-key': key, 'anthropic-version': '2023-06-01' },
      body: JSON.stringify({ model, max_tokens: 1500, messages: [{ role: 'user', content: prompt }] })
    });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) {
      console.error('anthropic', r.status, j && j.error);
      return send(res, r.status === 429 || r.status === 529 ? 429 : 502, { error: r.status === 429 || r.status === 529 ? 'rate_limited' : 'ai_error' });
    }
    const text = (j.content || []).filter(c => c.type === 'text').map(c => c.text).join('');
    send(res, 200, { text });
  } catch (e) {
    console.error(e);
    send(res, 502, { error: 'ai_error' });
  }
}
