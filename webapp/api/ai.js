import { body, send, testCodeOk, sameOrigin } from './_lib.js';

// The page only ever sends these two kinds of prompt.
const ALLOWED = ['คุณกำลังเล่นบทบาทเป็นลูกค้าชื่อ', 'คุณเป็นผู้ประเมินแบบทดสอบพนักงานขายของ BEQ HAIR CLINIC'];

// Gemini free-tier models, tried in order. If one is unknown (404) or out of
// free quota (429), the next one is tried. GEMINI_MODEL, if set, is tried first.
// Fast "lite" models first: a chat customer must answer in a few seconds.
const GEMINI_MODELS = {
  default: ['gemini-3.5-flash-lite', 'gemini-3.1-flash-lite', 'gemini-2.5-flash-lite', 'gemini-3.6-flash', 'gemini-3.8-flash', 'gemini-4-hydrogen'],
  quick: ['gemini-3.5-flash-lite', 'gemini-3.1-flash-lite', 'gemini-2.5-flash-lite', 'gemini-3.6-flash']
};
const CLAUDE_MODELS = { quick: 'claude-haiku-5-5', default: 'claude-sonnet-5-5', complex: 'claude-sonnet-5-5' };
const dead = new Set(); // models that returned 404 in this instance

async function callGemini(key, model, prompt, lowThinking, ms, images) {
  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), ms);
  const generationConfig = { temperature: 0.9, maxOutputTokens: 2048, responseMimeType: 'application/json' };
  if (lowThinking) generationConfig.thinkingConfig = /^gemini-2\./.test(model) ? { thinkingBudget: 0 } : { thinkingLevel: 'minimal' };
  try {
    return await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
      method: 'POST', signal: ctl.signal,
      headers: { 'content-type': 'application/json', 'x-goog-api-key': key },
      body: JSON.stringify({ contents: [{ role: 'user', parts: [{ text: prompt }, ...images.map(i => ({ inlineData: { mimeType: i.mime, data: i.data } }))] }], generationConfig })
    });
  } finally { clearTimeout(timer); }
}

const noThinkingCfg = new Set(); // models that reject thinkingConfig

async function gemini(prompt, tier, images) {
  const key = process.env.GEMINI_API_KEY;
  const list = [process.env.GEMINI_MODEL, ...(GEMINI_MODELS[tier] || GEMINI_MODELS.default)].filter((m, i, a) => m && a.indexOf(m) === i && !dead.has(m));
  let limited = false;
  const deadline = Date.now() + 50000;
  for (const model of list) {
    const left = deadline - Date.now();
    if (left < 3000) break;
    let r;
    try { r = await callGemini(key, model, prompt, !noThinkingCfg.has(model), Math.min(20000, left), images); }
    catch (e) { console.error('gemini', model, 'timeout/network', e.name); continue; }
    if (r.status === 400 && !noThinkingCfg.has(model)) {
      // Some models do not accept thinkingConfig: retry once without it.
      noThinkingCfg.add(model);
      try { r = await callGemini(key, model, prompt, false, Math.min(20000, deadline - Date.now()), images); }
      catch (e) { console.error('gemini', model, 'timeout/network', e.name); continue; }
    }
    if (r.status === 404 || r.status === 400) { const j = await r.json().catch(() => ({})); console.error('gemini', model, r.status, j.error && j.error.message); if (r.status === 404) dead.add(model); continue; }
    if (r.status === 429 || r.status === 503) { limited = true; console.error('gemini', model, r.status); continue; }
    const j = await r.json().catch(() => ({}));
    if (!r.ok) { console.error('gemini', model, r.status, j.error && j.error.message); continue; }
    const parts = (((j.candidates || [])[0] || {}).content || {}).parts || [];
    const text = parts.filter(p => !p.thought && typeof p.text === 'string').map(p => p.text).join('');
    if (text) return { text, model };
  }
  throw Object.assign(new Error(limited ? 'rate_limited' : 'ai_error'), { status: limited ? 429 : 502 });
}

async function claude(prompt, tier, images) {
  const r = await fetch('https://api.anthropic.com/v1/messages', {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'x-api-key': process.env.ANTHROPIC_API_KEY, 'anthropic-version': '2023-06-01' },
    body: JSON.stringify({ model: CLAUDE_MODELS[tier] || CLAUDE_MODELS.default, max_tokens: 1200, messages: [{ role: 'user', content: [{ type: 'text', text: prompt }, ...images.map(i => ({ type: 'image', source: { type: 'base64', media_type: i.mime, data: i.data } }))] }] })
  });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) { console.error('anthropic', r.status, j && j.error); throw Object.assign(new Error(r.status === 429 || r.status === 529 ? 'rate_limited' : 'ai_error'), { status: r.status === 429 || r.status === 529 ? 429 : 502 }); }
  return { text: (j.content || []).filter(c => c.type === 'text').map(c => c.text).join('') };
}

export default async function handler(req, res) {
  if (req.method !== 'POST') return send(res, 405, { error: 'method_not_allowed' });
  const useGemini = !!process.env.GEMINI_API_KEY, useClaude = !!process.env.ANTHROPIC_API_KEY;
  if (!useGemini && !useClaude) return send(res, 503, { error: 'ai_not_configured' });
  if (!sameOrigin(req)) return send(res, 403, { error: 'forbidden' });
  const b = await body(req);
  if (!testCodeOk(b.code)) return send(res, 401, { error: 'bad_code' });
  const prompt = String(b.prompt || '');
  if (!prompt || prompt.length > 24000 || !ALLOWED.some(p => prompt.startsWith(p))) return send(res, 400, { error: 'bad_prompt' });
  // Images the salesperson sent: up to 3 small data URLs (the page shrinks them first).
  const images = [];
  for (const u of (Array.isArray(b.images) ? b.images : []).slice(-3)) {
    const m = /^data:(image\/(?:jpeg|png|webp));base64,([A-Za-z0-9+/=]+)$/.exec(String(u || ''));
    if (m && m[2].length <= 1500000) images.push({ mime: m[1], data: m[2] });
  }
  try {
    const out = useGemini ? await gemini(prompt, b.tier, images) : await claude(prompt, b.tier, images);
    send(res, 200, { text: out.text });
  } catch (e) {
    console.error(e);
    send(res, e.status === 429 ? 429 : 502, { error: e.message || 'ai_error' });
  }
}
