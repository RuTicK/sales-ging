import { send } from './_lib.js';

export default function handler(req, res) {
  send(res, 200, {
    ai: !!(process.env.GEMINI_API_KEY || process.env.ANTHROPIC_API_KEY),
    provider: process.env.GEMINI_API_KEY ? 'gemini' : process.env.ANTHROPIC_API_KEY ? 'claude' : null,
    db: !!(process.env.DATABASE_URL || process.env.POSTGRES_URL),
    testCode: !!process.env.TEST_CODE,
    admin: !!process.env.ADMIN_PASSWORD
  });
}
