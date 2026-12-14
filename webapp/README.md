# แบบทดสอบเซลล์ BEQ HAIR CLINIC (เว็บแอป)

แบบทดสอบตอบแชต: ลูกค้า AI หลายคนทยอยทักเข้ามาในกล่องข้อความ เซลล์ต้องตอบให้ทัน SLA และชวนนัดให้ได้ จบแล้วได้ผลประเมินรายแชต พร้อม Dashboard สำหรับหัวหน้า

## โครงสร้าง
- `index.html` หน้าเว็บทั้งหมด (แบบทดสอบ, ผลสอบ, Dashboard)
- `api/ai.js` เรียก Gemini (หรือ Claude) ให้เล่นเป็นลูกค้าและประเมินผล (รับเฉพาะคำขอจากหน้าเว็บนี้และ prompt ของแบบทดสอบ)
- `api/results.js` บันทึกผลสอบ และอ่านผลทั้งหมด (รหัสผู้ดูแล)
- `api/config.js` ข้อมูลคลินิก, SLA, จำนวนลูกค้า, เวลาสอบ (แก้ได้ด้วยรหัสผู้ดูแล)
- `api/check-code.js`, `api/status.js` ตรวจรหัสและสถานะการตั้งค่า

## Environment variables (ตั้งใน Vercel > Project > Settings > Environment Variables)
| ชื่อ | ใช้ทำอะไร |
| --- | --- |
| `GEMINI_API_KEY` | คีย์ฟรีจาก aistudio.google.com สำหรับลูกค้า AI และผู้ประเมิน |
| `GEMINI_MODEL` | (ไม่บังคับ) ระบุรุ่น Gemini ที่ต้องการใช้ ถ้าไม่ใส่ ระบบจะเลือกรุ่นฟรีให้อัตโนมัติ |
| `ANTHROPIC_API_KEY` | (ไม่บังคับ) ใช้ Claude แทน Gemini เมื่อไม่ได้ใส่ GEMINI_API_KEY (มีค่าใช้จ่าย) |
| `DATABASE_URL` | Connection string ของ Neon project `beq-sales-test` |
| `ADMIN_PASSWORD` | รหัสผู้ดูแลสำหรับ Dashboard และการตั้งค่า |

## ฐานข้อมูล (Neon)
```sql
CREATE TABLE results (id text PRIMARY KEY, session text, seller text, at bigint NOT NULL, data jsonb NOT NULL, created_at timestamptz DEFAULT now());
CREATE TABLE config (key text PRIMARY KEY, data jsonb NOT NULL, updated_at timestamptz DEFAULT now());
```
