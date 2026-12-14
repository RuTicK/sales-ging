# 🚀 Sales Chat SLA Monitoring & AI-Automation System
> **เอกสารข้อเสนอโครงการและระบบต้นแบบ (Deliverable Package)**  
> จัดทำขึ้นตามโจทย์แบบทดสอบ: ออกแบบแนวทางการตรวจสอบการตอบแชตของเซลล์ 5 คน ครอบคลุม 2 เพจ ตามเงื่อนไข SLA 15 นาที และ 3 ช่วงเวลา

---

## 📁 สารบัญไฟล์ในโปรเจกต์ (Project Manifest)

| ชื่อไฟล์ / ลิงก์ | ประเภทไฟล์ | คำอธิบายรายละเอียด |
| :--- | :--- | :--- |
| **[Google Slides Presentation](https://docs.google.com/presentation/d/1590QUBfj6lMwkFjlOxoIW_aNpeuSFTPmotgluy7o6WA/edit)** | **Google Slides (Live Cloud)** | สไลด์นำเสนอฉบับทางการบน Google Account 9 สไลด์ ธีม Midnight Executive พร้อมรูปภาพไดอะแกรมประกอบทุกหน้า |
| **[`Sales_Chat_SLA_Monitoring_Presentation.pdf`](file:///d:/workflow%20ging/Sales_Chat_SLA_Monitoring_Presentation.pdf)** | **PDF Presentation Export** | สไลด์พรีเซนต์เวอร์ชัน PDF สมบูรณ์แบบ พร้อมส่งแนบอีเมลได้ทันที |
| **[`index.html`](file:///d:/workflow%20ging/index.html)** | **Interactive Web Simulator (PoC)** | หน้าเว็บจำลองระบบแชตเสมือนจริง 2 ฝั่ง (ลูกค้า & เซลล์ 5 คน 2 เพจ) + จำลองการแจ้งเตือนสรุปยอดผู้บริหาร (LINE Flex Message) |
| **[`start_app.bat`](file:///d:/workflow%20ging/start_app.bat)** | **1-Click Windows Launcher** | สคริปต์ดับเบิลคลิกเปิดหน้าเว็บจำลองบน Browser ทันที พร้อมรัน local web server |
| **[`Sales_Chat_SLA_Monitoring_System.xlsx`](file:///d:/workflow%20ging/Sales_Chat_SLA_Monitoring_System.xlsx)** | **Excel / Google Sheets Workbook** | ไฟล์เวิร์กบุ๊กสำเร็จรูปพร้อมสูตรคำนวณอัตโนมัติ, ตาราง KPI Cards, สรุปผล 5 เซลล์ 2 เพจ และ 24 ตัวอย่างข้อมูลจำลอง |
| **[`n8n-workflow-sla-audit.json`](file:///d:/workflow%20ging/n8n-workflow-sla-audit.json)** | **n8n Workflow JSON (Drop-in)** | ไฟล์ Workflow สำหรับ Import วางใน n8n ได้ทันที รองรับ Webhook Ingestion, กรองบอท, คำนวณ SLA และส่งผลลัพธ์กลับแบบเรียลไทม์ |
| **[`presentation_deck.md`](file:///d:/workflow%20ging/presentation_deck.md)** | **Presentation Deck (12 Slides)** | เนื้อหาสไลด์นำเสนอฉบับสมบูรณ์ พร้อมแผนภาพ Mermaid, Speaker Notes และรายละเอียดเชิงสถาปัตยกรรม |
| **[`google_sheets_dashboard_spec.md`](file:///d:/workflow%20ging/google_sheets_dashboard_spec.md)** | **Technical Specification** | คู่มือโครงสร้างฟิลด์, สูตรคำนวณ (`SUMIF`, `COUNTIFS`, `IFS`, `AVERAGEIF`) และการตั้งค่า Conditional Formatting |
| **[`mock_dataset.csv`](file:///d:/workflow%20ging/mock_dataset.csv)** | **Test Dataset (CSV)** | ชุดข้อมูลทดสอบ 24 รายการ ครอบคลุมทุกเงื่อนไขโจทย์และ Edge Cases สำหรับนำเข้าโปรแกรมอื่น ๆ |
| **[`build_excel.py`](file:///d:/workflow%20ging/build_excel.py)** | **Automation Script** | สคริปต์ Python สำหรับสร้างและจัดรูปแบบไฟล์ Excel โดยอัตโนมัติ |

---

## 🎯 สรุปเงื่อนไขทางธุรกิจ (Business Rules Matrix)

| ช่วงเวลา | คำนิยาม | เกณฑ์ SLA | การคิดผลลัพธ์ / บทลงโทษ | วัตถุประสงค์ |
| :--- | :--- | :--- | :--- | :--- |
| **10:00 – 19:00 น.** | **เวลาทำงานหลัก** | ตอบภายใน 15 นาที | **หากตอบเกิน 15 นาที หัก 1 แต้ม** ต่อ 1 แชต ต่อ 1 ครั้ง ต่อ 1 เพจ | รักษามาตรฐานความพึงพอใจของลูกค้า |
| **08:00 – 10:00 น.**<br>**19:00 – 22:00 น.** | **ช่วงเวลาเดินทางไป-กลับ** | ตอบภายใน 15 นาที | **หากตอบเกิน 15 นาที ไม่หักคะแนน** แต่บันทึกเป็น "สถิติการตอบแชตล่าช้า" | เข้าใจบริบทการเดินทาง แต่ยังคงติดตามแนวโน้ม |
| **22:00 – 08:00 น.** | **นอกเวลาทำการ (กะดึก)** | ไม่จำกัดเวลา | **ไม่หักคะแนน** แต่หากมีการตอบ ให้บันทึกเป็น "สถิติการตอบแชตของเซลล์" | บันทึกความทุ่มเทพิเศษสำหรับโบนัส |

---

## 🏗️ สถาปัตยกรรมระบบ (Architecture Overview)

```mermaid
flowchart TD
    subgraph Ingestion["1. Ingestion Layer"]
        FB1["Facebook Page 1 (TechGadget)"]
        FB2["Facebook Page 2 (BeautyCare)"]
        CRM["Omnichannel Chat CRM / Meta Webhook"]
    end

    subgraph Workflow["2. Automation Engine (n8n)"]
        WH["Webhook Trigger"]
        FILTER["Filter Non-human Bot Replies"]
        AI["AI Filter: Stickers vs Actionable Inquiries"]
        CALC["SLA Evaluator (Code Node)"]
    end

    subgraph Storage["3. Google Sheets"]
        RAW[("Raw_Chat_Logs")]
        DASH["Executive_Dashboard"]
    end

    subgraph Reporting["4. Daily Digest"]
        CRON["Schedule Trigger (19:00 / 22:00)"]
        NOTIFY["Executive LINE / Email Alert"]
    end

    FB1 & FB2 --> CRM --> WH --> FILTER --> AI --> CALC --> RAW --> DASH
    CRON --> RAW --> NOTIFY
```

---

## 🤖 ฟังก์ชันเสริม AI-Automation (จุดเด่นที่สร้างความแตกต่าง)

1. **AI Fair-Play Filter:** กรองข้อความขอบคุณ สติกเกอร์ หรือคำลงท้ายที่ไม่ต้องการการตอบกลับ เพื่อไม่ให้เซลล์ถูกหักแต้มอย่างไม่เป็นธรรม
2. **AI Smart Draft Reply:** วิเคราะห์เจตนาของลูกค้าและร่างคำตอบแนะนำให้เซลล์ เพื่อให้เซลล์กดตอบได้ภายใน 1-2 นาที ป้องกันการผิด SLA ตั้งแต่ต้นทาง

---

## 🚀 วิธีการทดสอบและนำไปใช้งาน (How to Use)

### 1. ดูผลลัพธ์ Dashboard และข้อมูลทันที:
เปิดไฟล์ [`Sales_Chat_SLA_Monitoring_System.xlsx`](file:///d:/workflow%20ging/Sales_Chat_SLA_Monitoring_System.xlsx) ใน Microsoft Excel หรืออัปโหลดเข้าสู่ Google Sheets จะพบ 2 แผ่นงาน:
- `Executive_Dashboard`: หน้าสรุปผล KPI Cards และตารางเปรียบเทียบ
- `Raw_Chat_Logs`: หน้าบันทึก Transaction จริง 24 รายการที่มีสูตรคำนวณครบถ้วน

### 2. นำเข้า Workflow เข้าสู่ n8n:
1. เปิดโปรแกรม n8n ของท่าน
2. ไปที่เมนู `Workflows` $\rightarrow$ คลิกปุ่ม `Import from File`
3. เลือกไฟล์ [`n8n-workflow-sla-audit.json`](file:///d:/workflow%20ging/n8n-workflow-sla-audit.json)
4. กำหนด Google Sheets Credentials เพื่อให้พร้อมทำงานได้ทันที

### 3. นำเสนอผลงาน (Presentation):
เปิดไฟล์ [`presentation_deck.md`](file:///d:/workflow%20ging/presentation_deck.md) เพื่อดูเนื้อหาสไลด์แบบเรียงสไลด์ สามารถคัดลอกลง Google Slides / PowerPoint เพื่อนำเสนอผู้บริหารหรือแนบเป็น PDF ส่งทางอีเมล
