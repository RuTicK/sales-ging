import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs("d:/workflow ging/images", exist_ok=True)

FONT_PATH = "C:/Windows/Fonts/tahoma.ttf"
FONT_BOLD_PATH = "C:/Windows/Fonts/tahomabd.ttf" if os.path.exists("C:/Windows/Fonts/tahomabd.ttf") else FONT_PATH

def get_font(size, bold=False):
    path = FONT_BOLD_PATH if bold else FONT_PATH
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

# -------------------------------------------------------------
# 1. SLA Policy Matrix Diagram (800 x 460)
# -------------------------------------------------------------
def create_sla_matrix_img():
    w, h = 800, 460
    img = Image.new("RGB", (w, h), "#0F172A") # Dark Navy background
    draw = ImageDraw.Draw(img)

    # Title
    f_title = get_font(24, True)
    f_sub = get_font(14)
    draw.text((30, 25), "SLA Policy & Penalty Rules Matrix (เกณฑ์ประเมิน 3 ช่วงเวลา)", fill="#FFFFFF", font=f_title)
    draw.text((30, 60), "เกณฑ์มาตรฐาน: เซลล์ตอบแชตภายใน 15 นาที | ขอบเขต 5 เซลล์ ครอบคลุม 2 เพจ", fill="#94A3B8", font=f_sub)

    # 3 Cards
    cards = [
        {
            "title": "1. เวลาทำงานหลัก (10:00 - 19:00 น.)",
            "badge": "🚨 มีบทลงโทษหักแต้ม",
            "badge_bg": "#EF4444",
            "rule": "ตอบเกิน 15 นาที -> หัก 1 แต้ม",
            "desc": "หัก 1 แต้ม / 1 แชต / 1 ครั้ง / 1 เพจ\nตอบ <= 15 นาที = ทันเวลา (0 แต้ม)\n*ยึดเวลาที่ลูกค้าทักเข้ามาเป็นเกณฑ์",
            "bg": "#1E293B",
            "border": "#EF4444"
        },
        {
            "title": "2. เวลาเดินทาง (08-10 & 19-22 น.)",
            "badge": "🚗 ไม่หักแต้ม / เก็บสถิติ",
            "badge_bg": "#F59E0B",
            "rule": "ตอบเกิน 15 นาที -> ไม่หักคะแนน",
            "desc": "บันทึกเป็น 'สถิติตอบแชตล่าช้า'\nเข้าใจบริบทการเดินทางไป-กลับ\nเพื่อติดตามแนวโน้มและปรับตารางงาน",
            "bg": "#1E293B",
            "border": "#F59E0B"
        },
        {
            "title": "3. นอกเวลาทำการ (22:00 - 08:00 น.)",
            "badge": "🌙 ไม่หักแต้ม / สถิติพิเศษ",
            "badge_bg": "#6366F1",
            "rule": "มีการตอบแชต -> บันทึกสถิติพิเศษ",
            "desc": "บันทึกเป็นสถิติความขยันของเซลล์\nไม่มีการหักแต้มใด ๆ ทั้งสิ้น\nสามารถนำไปใช้พิจารณาโบนัสพิเศษ",
            "bg": "#1E293B",
            "border": "#6366F1"
        }
    ]

    card_w = 230
    card_h = 240
    start_y = 100

    for i, c in enumerate(cards):
        x = 30 + i * (card_w + 25)
        # Card background
        draw.rounded_rectangle([x, start_y, x + card_w, start_y + card_h], radius=16, fill=c["bg"], outline=c["border"], width=2)
        
        # Badge
        draw.rounded_rectangle([x + 12, start_y + 14, x + card_w - 12, start_y + 38], radius=8, fill=c["badge_bg"])
        draw.text((x + 20, start_y + 18), c["badge"], fill="#FFFFFF", font=get_font(11, True))
        
        # Title
        draw.text((x + 14, start_y + 50), c["title"], fill="#F8FAFC", font=get_font(12, True))
        
        # Rule
        draw.rounded_rectangle([x + 12, start_y + 90, x + card_w - 12, start_y + 130], radius=8, fill="#0F172A")
        draw.text((x + 18, start_y + 100), c["rule"], fill="#38BDF8", font=get_font(11, True))
        
        # Description
        draw.text((x + 14, start_y + 145), c["desc"], fill="#CBD5E1", font=get_font(11))

    # Bottom Footer Card (AI Exemption)
    draw.rounded_rectangle([30, 365, 770, 430], radius=12, fill="#1E293B", outline="#3B82F6", width=1)
    draw.text((45, 375), "🤖 AI Fair-Play Filter:", fill="#60A5FA", font=get_font(13, True))
    draw.text((45, 398), "หากลูกค้าส่งเพียงสติกเกอร์ขอบคุณ / กดไลก์ / จบบทสนทนาแล้ว AI จะยกเว้นการคิดเวลา SLA ทันที เพื่อความยุติธรรมของเซลล์", fill="#94A3B8", font=get_font(11))

    img.save("d:/workflow ging/images/image_sla_matrix.png")
    print("Saved image_sla_matrix.png")

# -------------------------------------------------------------
# 2. System Architecture Diagram (800 x 460)
# -------------------------------------------------------------
def create_architecture_img():
    w, h = 800, 460
    img = Image.new("RGB", (w, h), "#0F172A")
    draw = ImageDraw.Draw(img)

    draw.text((30, 25), "End-to-End System Architecture (สถาปัตยกรรมระบบโดยรวม)", fill="#FFFFFF", font=get_font(24, True))
    draw.text((30, 60), "Event-Driven Webhook + n8n Automation Engine + Google Sheets + LINE Alert", fill="#94A3B8", font=get_font(14))

    # 4 Architecture Columns / Steps
    steps = [
        {
            "step": "STEP 1: INGESTION",
            "title": "Channels & Events",
            "items": ["• Facebook Page A (Tech)", "• Facebook Page B (Beauty)", "• Omnichannel Chat CRM", "• Inbound / Outbound Webhook"],
            "color": "#3B82F6"
        },
        {
            "step": "STEP 2: WORKFLOW",
            "title": "n8n Automation Engine",
            "items": ["• Inbound Webhook Listener", "• Filter Bot / Auto-replies", "• AI Intent & Draft Reply", "• SLA Rule & Penalty Code Node"],
            "color": "#8B5CF6"
        },
        {
            "step": "STEP 3: STORAGE",
            "title": "Google Sheets Database",
            "items": ["• Raw_Chat_Logs (Silent Append)", "• Executive Dashboard Tab", "• 4 Top KPI Metric Cards", "• สรุปรายบุคคล 5 คน & 2 เพจ"],
            "color": "#10B981"
        },
        {
            "step": "STEP 4: REPORTING",
            "title": "Executive Digest",
            "items": ["• Schedule Trigger (19:00, 22:00)", "• Aggregate Daily KPI", "• LINE Official / Group Alert", "• AI Executive Daily Insights"],
            "color": "#F59E0B"
        }
    ]

    box_w = 170
    box_h = 270
    start_y = 100

    for i, s in enumerate(steps):
        x = 30 + i * (box_w + 22)
        # Main box
        draw.rounded_rectangle([x, start_y, x + box_w, start_y + box_h], radius=16, fill="#1E293B", outline=s["color"], width=2)
        
        # Header strip
        draw.rounded_rectangle([x, start_y, x + box_w, start_y + 40], radius=16, fill=s["color"])
        draw.rectangle([x, start_y + 25, x + box_w, start_y + 40], fill=s["color"]) # square bottom of header
        draw.text((x + 12, start_y + 12), s["step"], fill="#FFFFFF", font=get_font(11, True))
        
        # Title
        draw.text((x + 12, start_y + 55), s["title"], fill="#F8FAFC", font=get_font(13, True))
        
        # Divider line
        draw.line([x + 12, start_y + 80, x + box_w - 12, start_y + 80], fill="#334155", width=1)
        
        # Items
        cur_y = start_y + 95
        for it in s["items"]:
            draw.text((x + 10, cur_y), it, fill="#CBD5E1", font=get_font(11))
            cur_y += 35

        # Connecting arrow between boxes
        if i < 3:
            arrow_x = x + box_w + 5
            arrow_y = start_y + box_h // 2
            draw.text((arrow_x, arrow_y - 12), "➔", fill="#64748B", font=get_font(18, True))

    # Bottom summary tag
    draw.rounded_rectangle([30, 390, 770, 435], radius=10, fill="#1E293B")
    draw.text((45, 402), "💡 High-Concurrency Ready: สถาปัตยกรรมรองรับได้ตั้งแต่ 5 เซลล์ ไปจนถึง 50+ เซลล์ โดยไม่สะดุด", fill="#38BDF8", font=get_font(12, True))

    img.save("d:/workflow ging/images/image_architecture.png")
    print("Saved image_architecture.png")

# -------------------------------------------------------------
# 3. Chat Simulator Mockup Graphic (800 x 460)
# -------------------------------------------------------------
def create_chat_simulator_img():
    w, h = 800, 460
    img = Image.new("RGB", (w, h), "#0F172A")
    draw = ImageDraw.Draw(img)

    draw.text((30, 25), "Realistic Chat Simulation UI (ระบบจำลองแชตลูกค้า & เซลล์)", fill="#FFFFFF", font=get_font(24, True))
    draw.text((30, 60), "ฝั่งซ้าย: Messenger ของลูกค้า | ฝั่งขวา: Social CRM ของเซลล์พร้อมตัวนับ SLA 15 นาที", fill="#94A3B8", font=get_font(14))

    # Left Frame (Customer Chat - 355x310)
    draw.rounded_rectangle([30, 95, 385, 420], radius=16, fill="#FFFFFF", outline="#3B82F6", width=2)
    # Header
    draw.rounded_rectangle([30, 95, 385, 145], radius=16, fill="#2563EB")
    draw.rectangle([30, 130, 385, 145], fill="#2563EB")
    draw.text((45, 108), "👤 ลูกค้า (Facebook Messenger)", fill="#FFFFFF", font=get_font(13, True))
    draw.text((45, 126), "เพจ: PAGE-01 TechGadget TH | เวลาทัก: 10:15 น.", fill="#BFDBFE", font=get_font(10))

    # Bubbles customer pane
    # Bubble 1 Page greeting
    draw.rounded_rectangle([45, 160, 280, 205], radius=12, fill="#F1F5F9", outline="#E2E8F0")
    draw.text((55, 168), "สวัสดีครับ สนใจสินค้าตัวไหนสอบถามได้ครับ", fill="#1E293B", font=get_font(11))
    draw.text((55, 188), "10:00 น. Auto Greeting", fill="#94A3B8", font=get_font(9))

    # Bubble 2 Customer inquiry
    draw.rounded_rectangle([130, 220, 370, 265], radius=12, fill="#2563EB")
    draw.text((140, 228), "สินค้าตัวนี้มีโปรโมชั่นลดราคาไหมครับ?", fill="#FFFFFF", font=get_font(11))
    draw.text((310, 248), "10:15 น. ✓✓", fill="#BFDBFE", font=get_font(9))

    # Bubble 3 Sales reply
    draw.rounded_rectangle([45, 280, 310, 335], radius=12, fill="#F1F5F9", outline="#E2E8F0")
    draw.text((55, 288), "มีโปรลด 10% ถึงสิ้นเดือนครับ จัดส่งฟรีด้วยครับ 😊", fill="#1E293B", font=get_font(11))
    draw.text((55, 318), "10:22 น. เซลล์ S01 ตอบกลับ (7 นาที)", fill="#059669", font=get_font(9, True))

    # Customer Controls
    draw.rounded_rectangle([45, 355, 370, 405], radius=10, fill="#F8FAFC", outline="#CBD5E1")
    draw.text((55, 365), "⏰ ตัวปรับเวลาจำลอง: ☀️ 10:15 | 🚗 08:45 | 🚗 19:40 | 🌙 23:15", fill="#475569", font=get_font(10, True))
    draw.text((55, 385), "💡 มีปุ่มจำลองส่งสติกเกอร์ขอบคุณเพื่อทดสอบ AI กรอง", fill="#2563EB", font=get_font(9))

    # Right Frame (Sales CRM - 355x310)
    draw.rounded_rectangle([415, 95, 770, 420], radius=16, fill="#FFFFFF", outline="#10B981", width=2)
    # Header
    draw.rounded_rectangle([415, 95, 770, 145], radius=16, fill="#047857")
    draw.rectangle([415, 130, 770, 145], fill="#047857")
    draw.text((430, 108), "🎧 เซลล์ CRM Inbox (S01 - S05)", fill="#FFFFFF", font=get_font(13, True))
    draw.text((430, 126), "เซลล์เข้าเวร: S01 สมชาย | ลูกค้า: คุณกมลวรรณ", fill="#A7F3D0", font=get_font(10))

    # SLA Countdown Pill
    draw.rounded_rectangle([430, 160, 755, 205], radius=10, fill="#DCFCE7", outline="#86EFAC")
    draw.text((445, 172), "⏱️ SLA Status: ทันเวลา (ใช้เวลา 7 นาที <= 15 นาที)", fill="#166534", font=get_font(11, True))
    draw.text((445, 188), "ช่วง 10:00-19:00 น. ไม่ถูกหักคะแนน (Penalty = 0)", fill="#15803D", font=get_font(10))

    # AI Draft Assist Card
    draw.rounded_rectangle([430, 220, 755, 275], radius=10, fill="#EEF2FF", outline="#C7D2FE")
    draw.text((445, 230), "✨ AI Smart Draft Reply Generator:", fill="#4338CA", font=get_font(11, True))
    draw.text((445, 250), "\"สวัสดีครับ สินค้ามีโปรโมชั่นพิเศษลด 10% ถึงสิ้นเดือนนี้ พร้อมส่งฟรีครับ...\"", fill="#3730A3", font=get_font(10))

    # Response simulator buttons
    draw.rounded_rectangle([430, 290, 755, 340], radius=10, fill="#F8FAFC", outline="#CBD5E1")
    draw.text((445, 300), "⚡ ตัวเลือกเวลาตอบของเซลล์:", fill="#334155", font=get_font(10, True))
    draw.text((445, 318), "🟢 ตอบไว 5 น. (ผ่าน)  |  🟡 ปานกลาง 12 น.  |  🔴 ตอบช้า 25 น. (หักแต้ม)", fill="#0F172A", font=get_font(10))

    # Action button
    draw.rounded_rectangle([430, 355, 755, 405], radius=10, fill="#059669")
    draw.text((510, 372), "📨 ส่งคำตอบ & คำนวณ SLA (ยิงเข้า n8n)", fill="#FFFFFF", font=get_font(12, True))

    img.save("d:/workflow ging/images/image_chat_simulator.png")
    print("Saved image_chat_simulator.png")

# -------------------------------------------------------------
# 4. LINE Executive Alert Mockup Graphic (800 x 460)
# -------------------------------------------------------------
def create_line_alert_img():
    w, h = 800, 460
    img = Image.new("RGB", (w, h), "#0F172A")
    draw = ImageDraw.Draw(img)

    draw.text((30, 25), "Executive Alert Notification (จำลองการแจ้งเตือนผู้บริหาร)", fill="#FFFFFF", font=get_font(24, True))
    draw.text((30, 60), "ส่งอัตโนมัติรอบ 19:00 น. (เลิกงาน) และ 22:00 น. (สิ้นสุดเดินทาง) ผ่าน LINE Official / Group", fill="#94A3B8", font=get_font(14))

    # Smartphone frame on the left (280 x 320)
    draw.rounded_rectangle([50, 95, 360, 420], radius=24, fill="#849EB5", outline="#334155", width=3)
    
    # Phone header
    draw.rounded_rectangle([50, 95, 360, 135], radius=24, fill="#2B3642")
    draw.rectangle([50, 120, 360, 135], fill="#2B3642")
    draw.text((80, 108), "🤖 LINE SLA Audit Bot", fill="#FFFFFF", font=get_font(12, True))

    # LINE Flex Card inside phone
    draw.rounded_rectangle([70, 150, 340, 405], radius=14, fill="#FFFFFF", outline="#E2E8F0")
    
    # Card top banner
    draw.rounded_rectangle([70, 150, 340, 195], radius=14, fill="#0F172A")
    draw.rectangle([70, 180, 340, 195], fill="#0F172A")
    draw.text((85, 160), "📊 [Daily SLA Report] สรุปผลประจำวัน", fill="#FFFFFF", font=get_font(11, True))
    draw.text((85, 178), "รอบ 19:00 น. &bull; เซลล์ 5 คน 2 เพจ", fill="#94A3B8", font=get_font(9))

    # KPI summary numbers inside card
    draw.text((85, 205), "🚨 หักแต้มรวม (10-19 น.):  5 คะแนน", fill="#DC2626", font=get_font(10, True))
    draw.text((85, 225), "🚗 ช้าช่วงเดินทาง (08-10, 19-22): 4 ครั้ง", fill="#D97706", font=get_font(10, True))
    draw.text((85, 245), "🌙 ตอบกะดึกนอกเวลา (22-08):  4 ครั้ง", fill="#4F46E5", font=get_font(10, True))

    draw.line([85, 268, 325, 268], fill="#E2E8F0", width=1)

    # 5 Reps brief
    draw.text((85, 275), "• S01 (สมชาย): ดูแล 5 | หัก 1 | ช้า 1 | ดึก 1", fill="#334155", font=get_font(9))
    draw.text((85, 292), "• S02 (สุดา): ดูแล 5 | หัก 1 | ช้า 2 | ดึก 1", fill="#334155", font=get_font(9))
    draw.text((85, 309), "• S03 (อนันต์): ดูแล 5 | หัก 1 | ช้า 1 | ดึก 0", fill="#334155", font=get_font(9))
    draw.text((85, 326), "• S04 (พิมพ์): ดูแล 5 | หัก 1 | ช้า 0 | ดึก 1", fill="#334155", font=get_font(9))
    draw.text((85, 343), "• S05 (กรณ์): ดูแล 4 | หัก 1 | ช้า 0 | ดึก 1", fill="#334155", font=get_font(9))

    draw.rounded_rectangle([80, 368, 330, 395], radius=8, fill="#2563EB")
    draw.text((120, 376), "คลิกเพื่อดู Dashboard เต็ม", fill="#FFFFFF", font=get_font(10, True))

    # Right side explanation cards
    right_x = 390
    draw.rounded_rectangle([right_x, 95, 770, 240], radius=16, fill="#1E293B", outline="#3B82F6", width=1)
    draw.text((right_x + 20, 115), "🎯 ประโยชน์ของการแจ้งเตือนแบบ Scheduled Digest", fill="#60A5FA", font=get_font(15, True))
    draw.text((right_x + 20, 145), "1. ไม่รบกวนสมาธิเซลล์ระหว่างทำงาน (Silent Logging): ระบบไม่ยิงแจ้งเตือนดุด่าเซลล์", fill="#CBD5E1", font=get_font(11))
    draw.text((right_x + 20, 170), "2. ผู้บริหารได้รับรายงานที่สรุปครบจบในภาพเดียว โดยไม่ต้องคอยล็อกอินเข้าเช็กตลอดวัน", fill="#CBD5E1", font=get_font(11))
    draw.text((right_x + 20, 195), "3. แยกแยะสถิติอย่างเป็นธรรม: ชี้ชัดว่าแต้มหักเกิดขึ้นช่วงเวลาใด และใครขยันตอบดึก", fill="#CBD5E1", font=get_font(11))

    # AI Insight Card right bottom
    draw.rounded_rectangle([right_x, 260, 770, 420], radius=16, fill="#1E293B", outline="#F59E0B", width=1)
    draw.text((right_x + 20, 280), "💡 AI Executive Insight Generator (วิเคราะห์เชิงลึก)", fill="#FBBF24", font=get_font(14, True))
    draw.text((right_x + 20, 310), "AI จะวิเคราะห์แนวโน้มประจำวันแนบท้ายรายงานเสมอ เช่น:", fill="#94A3B8", font=get_font(11))
    draw.text((right_x + 20, 335), "\"พบว่าช่วง 17:00-18:30 น. มีแชตสอบถามโปรโมชั่นเข้ามาพร้อมกัน 8 เคส", fill="#F8FAFC", font=get_font(11, True))
    draw.text((right_x + 20, 360), "ทำให้เวลาตอบเฉลี่ยช้าลงเป็น 22 นาที แนะนำเตรียม Quick Reply Template สำหรับโปรโมชั่น\"", fill="#F8FAFC", font=get_font(11, True))

    img.save("d:/workflow ging/images/image_line_alert.png")
    print("Saved image_line_alert.png")

# -------------------------------------------------------------
# 5. KPI Dashboard Mockup Graphic (800 x 460)
# -------------------------------------------------------------
def create_dashboard_img():
    w, h = 800, 460
    img = Image.new("RGB", (w, h), "#0F172A")
    draw = ImageDraw.Draw(img)

    draw.text((30, 25), "Executive KPI Dashboard (แดชบอร์ดสรุปผล 5 เซลล์ & 2 เพจ)", fill="#FFFFFF", font=get_font(24, True))
    draw.text((30, 60), "Google Sheets Native Dashboard & Web Interface ซิงก์ข้อมูลสดแบบ Real-time", fill="#94A3B8", font=get_font(14))

    # 4 Top KPI Cards
    kpis = [
        {"title": "หักแต้มสะสมทั้งหมด", "val": "5 คะแนน", "sub": "ช่วง 10:00-19:00 น.", "col": "#EF4444"},
        {"title": "ตอบล่าช้าช่วงเดินทาง", "val": "4 ครั้ง", "sub": "08-10 & 19-22 น.", "col": "#F59E0B"},
        {"title": "ตอบกะดึกนอกเวลา", "val": "4 ครั้ง", "sub": "ช่วง 22:00-08:00 น.", "col": "#6366F1"},
        {"title": "เวลาเฉลี่ยในการตอบ", "val": "19.8 นาที", "sub": "รวมทุกช่วงเวลา", "col": "#10B981"},
    ]

    kw = 170
    kh = 85
    ky = 95

    for i, k in enumerate(kpis):
        kx = 30 + i * (kw + 23)
        draw.rounded_rectangle([kx, ky, kx + kw, ky + kh], radius=12, fill="#1E293B", outline=k["col"], width=1)
        draw.text((kx + 12, ky + 10), k["title"], fill="#94A3B8", font=get_font(10, True))
        draw.text((kx + 12, ky + 28), k["val"], fill=k["col"], font=get_font(18, True))
        draw.text((kx + 12, ky + 58), k["sub"], fill="#64748B", font=get_font(9))

    # Middle Table (5 Sales Reps Summary)
    ty = 195
    draw.rounded_rectangle([30, ty, 510, ty + 225], radius=14, fill="#1E293B", outline="#334155", width=1)
    # Table header
    draw.rounded_rectangle([30, ty, 510, ty + 35], radius=14, fill="#0F172A")
    draw.rectangle([30, ty + 20, 510, ty + 35], fill="#0F172A")
    draw.text((45, ty + 10), "🏆 สรุปสถิติรายบุคคล (5 เซลล์)", fill="#FFFFFF", font=get_font(12, True))

    rows = [
        ("S01 สมชาย", "5 แชต", "2 ทัน", "1 หักแต้ม", "1 ช้าเดินทาง", "1 ดึก", "20.4 น."),
        ("S02 สุดา", "5 แชต", "1 ทัน", "1 หักแต้ม", "2 ช้าเดินทาง", "1 ดึก", "24.8 น."),
        ("S03 อนันต์", "5 แชต", "2 ทัน", "1 หักแต้ม", "1 ช้าเดินทาง", "0 ดึก", "21.4 น."),
        ("S04 พิมพ์", "5 แชต", "3 ทัน", "1 หักแต้ม", "0 ช้าเดินทาง", "1 ดึก", "15.6 น."),
        ("S05 กรณ์", "4 แชต", "2 ทัน", "1 หักแต้ม", "0 ช้าเดินทาง", "1 ดึก", "16.8 น."),
    ]

    ry = ty + 45
    for r in rows:
        draw.text((45, ry), r[0], fill="#F8FAFC", font=get_font(10, True))
        draw.text((140, ry), r[1], fill="#94A3B8", font=get_font(10))
        draw.text((200, ry), r[2], fill="#10B981", font=get_font(10, True))
        draw.text((260, ry), r[3], fill="#EF4444", font=get_font(10, True))
        draw.text((340, ry), r[4], fill="#F59E0B", font=get_font(10))
        draw.text((420, ry), r[5], fill="#818CF8", font=get_font(10))
        draw.line([45, ry + 25, 495, ry + 25], fill="#334155", width=1)
        ry += 35

    # Right side: 2 Pages Summary Box
    draw.rounded_rectangle([535, ty, 770, ty + 225], radius=14, fill="#1E293B", outline="#334155", width=1)
    draw.rounded_rectangle([535, ty, 770, ty + 35], radius=14, fill="#0F172A")
    draw.rectangle([535, ty + 20, 770, ty + 35], fill="#0F172A")
    draw.text((550, ty + 10), "📱 สรุปสถิติแยก 2 เพจ", fill="#FFFFFF", font=get_font(12, True))

    # Page 1
    draw.rounded_rectangle([550, ty + 45, 755, ty + 115], radius=10, fill="#0F172A", outline="#3B82F6")
    draw.text((560, ty + 53), "PAGE-01: TechGadget TH", fill="#60A5FA", font=get_font(11, True))
    draw.text((560, ty + 72), "12 แชต &bull; หักแต้ม 3 คะแนน &bull; ช้า 2 ครั้ง", fill="#CBD5E1", font=get_font(10))
    draw.text((560, ty + 90), "เวลาเฉลี่ย: 18.2 นาที", fill="#94A3B8", font=get_font(10))

    # Page 2
    draw.rounded_rectangle([550, ty + 130, 755, ty + 205], radius=10, fill="#0F172A", outline="#EC4899")
    draw.text((560, ty + 138), "PAGE-02: BeautyCare TH", fill="#F472B6", font=get_font(11, True))
    draw.text((560, ty + 157), "12 แชต &bull; หักแต้ม 2 คะแนน &bull; ช้า 2 ครั้ง", fill="#CBD5E1", font=get_font(10))
    draw.text((560, ty + 175), "เวลาเฉลี่ย: 21.5 นาที", fill="#94A3B8", font=get_font(10))

    img.save("d:/workflow ging/images/image_dashboard.png")
    print("Saved image_dashboard.png")

if __name__ == "__main__":
    create_sla_matrix_img()
    create_architecture_img()
    create_chat_simulator_img()
    create_line_alert_img()
    create_dashboard_img()
    print("All slide images generated successfully!")
