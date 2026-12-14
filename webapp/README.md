# แบบทดสอบเซลล์ BEQ HAIR CLINIC (เว็บแอป)

แบบทดสอบตอบแชต: ลูกค้า AI หลายคนทยอยทักเข้ามาในกล่องข้อความ เซลล์ต้องตอบให้ทัน SLA และชวนนัดให้ได้ จบแล้วได้ผลประเมินรายแชต พร้อม Dashboard สำหรับหัวหน้า

## โครงสร้าง
- `index.html` หน้าเว็บทั้งหมด (แบบทดสอบ, ผลสอบ, Dashboard)
- `api/ai.js` เรียก Claude ให้เล่นเป็นลูกค้าและประเมินผล (ต้องมีรหัสเข้าสอบ)
- `api/results.js` บันทึกผลสอบ (รหัสเข้าสอบ) และอ่านผลทั้งหมด (รหัสผู้ดูแล)
- `api/config.js` ข้อมูลคลินิก, SLA, จำนวนลูกค้า, เวลาสอบ (แก้ได้ด้วยรหัสผู้ดูแล)
- `api/check-code.js`, `api/status.js` ตรวจรหัสและสถานะการตั้งค่า

## Environment variables (ตั้งใน Vercel > Project > Settings > Environment Variables)
| ชื่อ | ใช้ทำอะไร |
| --- | --- |
| `ANTHROPIC_API_KEY` | คีย์ Anthropic API สำหรับลูกค้า AI และผู้ประเมิน |
| `DATABASE_URL` | Connection string ของ Neon project `beq-sales-test` |
| `TEST_CODE` | รหัสเข้าสอบที่แจกให้เซลล์ |
| `ADMIN_PASSWORD` | รหัสผู้ดูแลสำหรับ Dashboard และการตั้งค่า |

## ฐานข้อมูล (Neon)
```sql
CREATE TABLE results (id text PRIMARY KEY, session text, seller text, at bigint NOT NULL, data jsonb NOT NULL, created_at timestamptz DEFAULT now());
CREATE TABLE config (key text PRIMARY KEY, data jsonb NOT NULL, updated_at timestamptz DEFAULT now());
```
