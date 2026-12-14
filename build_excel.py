import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from datetime import datetime, time

def create_sla_workbook():
    wb = openpyxl.Workbook()
    
    # Styles & Colors
    header_fill = PatternFill(start_color="1E293B", end_color="1E293B", fill_type="solid") # Dark Slate
    sub_header_fill = PatternFill(start_color="334155", end_color="334155", fill_type="solid")
    card_fill = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")
    penalty_fill = PatternFill(start_color="FEE2E2", end_color="FEE2E2", fill_type="solid") # Light Red
    penalty_font = Font(name="Arial", size=10, bold=True, color="991B1B")
    success_fill = PatternFill(start_color="DCFCE7", end_color="DCFCE7", fill_type="solid") # Light Green
    success_font = Font(name="Arial", size=10, bold=True, color="166534")
    warning_fill = PatternFill(start_color="FEF3C7", end_color="FEF3C7", fill_type="solid") # Light Yellow
    warning_font = Font(name="Arial", size=10, bold=True, color="92400E")
    night_fill = PatternFill(start_color="E0E7FF", end_color="E0E7FF", fill_type="solid") # Light Indigo
    night_font = Font(name="Arial", size=10, bold=True, color="3730A3")
    
    font_title = Font(name="Arial", size=16, bold=True, color="0F172A")
    font_subtitle = Font(name="Arial", size=10, italic=True, color="64748B")
    font_header = Font(name="Arial", size=10, bold=True, color="FFFFFF")
    font_bold = Font(name="Arial", size=10, bold=True, color="0F172A")
    font_regular = Font(name="Arial", size=10, color="0F172A")
    font_kpi_num = Font(name="Arial", size=20, bold=True, color="1E3A8A")
    font_kpi_label = Font(name="Arial", size=9, bold=True, color="64748B")
    
    thin_border = Border(
        left=Side(style='thin', color='E2E8F0'),
        right=Side(style='thin', color='E2E8F0'),
        top=Side(style='thin', color='E2E8F0'),
        bottom=Side(style='thin', color='E2E8F0')
    )
    thick_bottom = Border(bottom=Side(style='medium', color='1E293B'))

    # ==========================================
    # Sheet 1: Dashboard
    # ==========================================
    ws_dash = wb.active
    ws_dash.title = "Executive_Dashboard"
    ws_dash.views.sheetView[0].showGridLines = True
    
    # Title
    ws_dash["B2"] = "📊 Sales Chat SLA Monitoring Dashboard (ระบบติดตาม SLA การตอบแชต)"
    ws_dash["B2"].font = font_title
    ws_dash["B3"] = "ขอบเขต: ตรวจสอบเซลล์ 5 คน ครอบคลุม 2 เพจ | กฎ SLA: ตอบภายใน 15 นาที"
    ws_dash["B3"].font = font_subtitle
    
    # KPI Summary Cards (Rows 5 to 7)
    # Row 5: Label, Row 6: Number, Row 7: Note

    card_cols = [("B", "C", "หักแต้มสะสมทั้งหมด (10:00-19:00)", "=SUM(Raw_Chat_Logs!I2:I25)", "คะแนน (แต้มลบ)", "DC2626"),
                 ("D", "E", "ล่าช้าช่วงเดินทาง (08-10 & 19-22)", '=COUNTIF(Raw_Chat_Logs!H2:H25, "ล่าช้าช่วงเดินทาง (ไม่หักแต้ม)")', "ครั้ง (เก็บสถิติ)", "D97706"),
                 ("F", "G", "ตอบแชตกะดึก (22:00-08:00)", '=COUNTIF(Raw_Chat_Logs!H2:H25, "ตอบกะดึก (บันทึกสถิติพิเศษ)")', "ครั้ง (เก็บสถิติ)", "4F46E5"),
                 ("H", "I", "เวลาเฉลี่ยในการตอบทั้งหมด", "=ROUND(AVERAGE(Raw_Chat_Logs!F2:F25), 1)", "นาที / แชต", "059669")]

    for col1, col2, title, formula, note, color_hex in card_cols:
        c5 = ws_dash[f"{col1}5"]
        c5.value = title
        c5.font = font_kpi_label
        c5.alignment = Alignment(horizontal="center", vertical="center")
        c5.fill = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")
        
        c6 = ws_dash[f"{col1}6"]
        c6.value = formula
        c6.font = Font(name="Arial", size=22, bold=True, color=color_hex)
        c6.alignment = Alignment(horizontal="center", vertical="center")
        c6.fill = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")
        
        c7 = ws_dash[f"{col1}7"]
        c7.value = note
        c7.font = Font(name="Arial", size=9, italic=True, color="64748B")
        c7.alignment = Alignment(horizontal="center", vertical="center")
        c7.fill = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")

        ws_dash.merge_cells(f"{col1}5:{col2}5")
        ws_dash.merge_cells(f"{col1}6:{col2}6")
        ws_dash.merge_cells(f"{col1}7:{col2}7")
        
        for r in range(5, 8):
            for c in [col1, col2]:
                ws_dash[f"{c}{r}"].border = thin_border

    # Table 1: Sales Performance Breakdown (5 คน)
    ws_dash["B9"] = "🏆 สรุปสถิติรายบุคคล (5 เซลล์)"
    ws_dash["B9"].font = Font(name="Arial", size=12, bold=True, color="0F172A")
    
    headers_sales = [
        "รหัสเซลล์", "ชื่อเซลล์", "จำนวนแชตที่ดูแล", "ตอบทันเวลา (<=15m)", 
        "หักแต้ม (10:00-19:00)", "ล่าช้าเดินทาง (08-10, 19-22)", "ตอบกะดึก (22:00-08:00)", "เวลาเฉลี่ย (นาที)"
    ]
    for col_idx, h in enumerate(headers_sales, start=2):
        col_letter = get_column_letter(col_idx)
        cell = ws_dash[f"{col_letter}10"]
        cell.value = h
        cell.font = font_header
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = thin_border

    sales_data = [
        ("S01", "สมชาย (Somchai)", 11),
        ("S02", "สุดา (Suda)", 12),
        ("S03", "อนันต์ (Anan)", 13),
        ("S04", "พิมพ์ (Pim)", 14),
        ("S05", "กรณ์ (Korn)", 15),
    ]

    for row_idx, (sid, sname, rnum) in enumerate(sales_data, start=11):
        ws_dash[f"B{row_idx}"] = sid
        ws_dash[f"C{row_idx}"] = sname
        ws_dash[f"D{row_idx}"] = f'=COUNTIF(Raw_Chat_Logs!D2:D25, "{sid}")'
        ws_dash[f"E{row_idx}"] = f'=COUNTIFS(Raw_Chat_Logs!D2:D25, "{sid}", Raw_Chat_Logs!H2:H25, "ทันเวลา")'
        ws_dash[f"F{row_idx}"] = f'=SUMIF(Raw_Chat_Logs!D2:D25, "{sid}", Raw_Chat_Logs!I2:I25)'
        ws_dash[f"G{row_idx}"] = f'=COUNTIFS(Raw_Chat_Logs!D2:D25, "{sid}", Raw_Chat_Logs!H2:H25, "ล่าช้าช่วงเดินทาง (ไม่หักแต้ม)")'
        ws_dash[f"H{row_idx}"] = f'=COUNTIFS(Raw_Chat_Logs!D2:D25, "{sid}", Raw_Chat_Logs!H2:H25, "ตอบกะดึก (บันทึกสถิติพิเศษ)")'
        ws_dash[f"I{row_idx}"] = f'=IFERROR(ROUND(AVERAGEIF(Raw_Chat_Logs!D2:D25, "{sid}", Raw_Chat_Logs!F2:F25), 1), 0)'

        for c in range(2, 10):
            cell = ws_dash[f"{get_column_letter(c)}{row_idx}"]
            cell.font = font_regular
            cell.border = thin_border
            if c == 3:
                cell.alignment = Alignment(horizontal="left", vertical="center")
            else:
                cell.alignment = Alignment(horizontal="center", vertical="center")
            if c == 6: # Penalty column
                cell.font = Font(name="Arial", size=10, bold=True, color="DC2626")

    # Table 2: Breakdown by Page (2 เพจ)
    ws_dash["B17"] = "📱 สรุปสถิติแยกตามเพจ (2 เพจ)"
    ws_dash["B17"].font = Font(name="Arial", size=12, bold=True, color="0F172A")
    
    headers_pages = ["รหัสเพจ", "ชื่อเพจ", "แชตทั้งหมด", "ทันเวลา", "หักแต้มสะสม", "ล่าช้าเดินทาง", "ตอบกะดึก", "เวลาเฉลี่ย (นาที)"]
    for col_idx, h in enumerate(headers_pages, start=2):
        col_letter = get_column_letter(col_idx)
        cell = ws_dash[f"{col_letter}18"]
        cell.value = h
        cell.font = font_header
        cell.fill = sub_header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = thin_border

    pages_data = [
        ("PAGE-01", "Page TechGadget TH", "TechGadget"),
        ("PAGE-02", "Page BeautyCare TH", "BeautyCare"),
    ]
    for row_idx, (pid, pname, ptag) in enumerate(pages_data, start=19):
        ws_dash[f"B{row_idx}"] = pid
        ws_dash[f"C{row_idx}"] = pname
        ws_dash[f"D{row_idx}"] = f'=COUNTIF(Raw_Chat_Logs!C2:C25, "{pid}")'
        ws_dash[f"E{row_idx}"] = f'=COUNTIFS(Raw_Chat_Logs!C2:C25, "{pid}", Raw_Chat_Logs!H2:H25, "ทันเวลา")'
        ws_dash[f"F{row_idx}"] = f'=SUMIF(Raw_Chat_Logs!C2:C25, "{pid}", Raw_Chat_Logs!I2:I25)'
        ws_dash[f"G{row_idx}"] = f'=COUNTIFS(Raw_Chat_Logs!C2:C25, "{pid}", Raw_Chat_Logs!H2:H25, "ล่าช้าช่วงเดินทาง (ไม่หักแต้ม)")'
        ws_dash[f"H{row_idx}"] = f'=COUNTIFS(Raw_Chat_Logs!C2:C25, "{pid}", Raw_Chat_Logs!H2:H25, "ตอบกะดึก (บันทึกสถิติพิเศษ)")'
        ws_dash[f"I{row_idx}"] = f'=IFERROR(ROUND(AVERAGEIF(Raw_Chat_Logs!C2:C25, "{pid}", Raw_Chat_Logs!F2:F25), 1), 0)'

        for c in range(2, 10):
            cell = ws_dash[f"{get_column_letter(c)}{row_idx}"]
            cell.font = font_regular
            cell.border = thin_border
            if c == 3:
                cell.alignment = Alignment(horizontal="left", vertical="center")
            else:
                cell.alignment = Alignment(horizontal="center", vertical="center")
            if c == 6:
                cell.font = Font(name="Arial", size=10, bold=True, color="DC2626")

    # Table 3: Business Logic Rules Reference
    ws_dash["B22"] = "📋 กฎเกณฑ์การประเมิน SLA และเงื่อนไขการหักคะแนน"
    ws_dash["B22"].font = Font(name="Arial", size=11, bold=True, color="0F172A")
    
    rules = [
        ("10:00 - 19:00 น.", "เวลาทำงานหลัก (Working Hours)", "ตอบเกิน 15 นาที", "หัก 1 แต้ม ต่อ 1 แชต ต่อ 1 ครั้ง ต่อ 1 เพจ", "Penalty = 1"),
        ("08:00 - 10:00 น.", "ช่วงเวลาเดินทางเช้า (Commuting Hours)", "ตอบเกิน 15 นาที", "ไม่หักคะแนน แต่เก็บสถิติการตอบแชตล่าช้า", "Penalty = 0, Log Delayed"),
        ("19:00 - 22:00 น.", "ช่วงเวลาเดินทางเย็น (Commuting Hours)", "ตอบเกิน 15 นาที", "ไม่หักคะแนน แต่เก็บสถิติการตอบแชตล่าช้า", "Penalty = 0, Log Delayed"),
        ("22:00 - 08:00 น.", "ช่วงนอกเวลาทำการ / กะดึก (Off-Hours)", "มีการตอบแชต", "ไม่หักคะแนน เก็บเป็นสถิติความขยันในการตอบแชทของเซลล์", "Penalty = 0, Log Night Response"),
    ]
    rule_headers = ["ช่วงเวลา", "ประเภทช่วงเวลา", "เงื่อนไข", "เกณฑ์การคิดผลลัพธ์", "System Action"]
    for col_idx, h in enumerate(rule_headers, start=2):
        cell = ws_dash[f"{get_column_letter(col_idx)}23"]
        cell.value = h
        cell.font = font_header
        cell.fill = PatternFill(start_color="475569", end_color="475569", fill_type="solid")
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = thin_border

    for row_idx, (wtime, wtype, wcond, waction, wcode) in enumerate(rules, start=24):
        ws_dash[f"B{row_idx}"] = wtime
        ws_dash[f"C{row_idx}"] = wtype
        ws_dash[f"D{row_idx}"] = wcond
        ws_dash[f"E{row_idx}"] = waction
        ws_dash[f"F{row_idx}"] = wcode
        for c in range(2, 7):
            cell = ws_dash[f"{get_column_letter(c)}{row_idx}"]
            cell.font = font_regular
            cell.border = thin_border
            if c in (2, 6):
                cell.alignment = Alignment(horizontal="center", vertical="center")
            else:
                cell.alignment = Alignment(horizontal="left", vertical="center")

    # Column widths for Dashboard
    col_widths_dash = {
        "A": 3, "B": 16, "C": 26, "D": 20, "E": 20, "F": 22, "G": 24, "H": 24, "I": 20
    }
    for col, width in col_widths_dash.items():
        ws_dash.column_dimensions[col].width = width

    # ==========================================
    # Sheet 2: Raw_Chat_Logs (24 Realistic Test Cases)
    # ==========================================
    ws_raw = wb.create_sheet(title="Raw_Chat_Logs")
    ws_raw.views.sheetView[0].showGridLines = True
    
    raw_headers = [
        "Chat_ID", "Inbound_Time", "Page_ID", "Sales_ID", "Outbound_Time", 
        "Duration_Min", "Time_Window", "SLA_Status", "Penalty_Points", 
        "AI_Intent", "Customer_Msg", "Sales_Reply_Note"
    ]
    
    for col_idx, h in enumerate(raw_headers, start=1):
        col_letter = get_column_letter(col_idx)
        cell = ws_raw[f"{col_letter}1"]
        cell.value = h
        cell.font = font_header
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = thin_border

    # 24 Test scenarios covering all edge cases
    # Time window types:
    # 1: 10:00-19:00 (Work)
    # 2: 08:00-10:00 (Commute morning)
    # 3: 19:00-22:00 (Commute evening)
    # 4: 22:00-08:00 (Night)
    raw_data = [
        # (chat_id, inbound, page, sales, outbound, dur, window, status, penalty, ai_intent, cust_msg, reply)
        # Working hours - On time
        ("CHAT-1001", "2026-10-07 10:15", "PAGE-01", "S01", "2026-10-07 10:22", 7, "10:00-19:00 (เวลาทำงาน)", "ทันเวลา", 0, "สอบถามราคา", "สินค้าตัวนี้มีโปรโมชั่นไหมครับ", "มีโปรลด 10% ถึงสิ้นเดือนครับ"),
        ("CHAT-1002", "2026-10-07 11:30", "PAGE-02", "S02", "2026-10-07 11:42", 12, "10:00-19:00 (เวลาทำงาน)", "ทันเวลา", 0, "สอบถามสต็อก", "เซรั่มสูตรนี้พร้อมส่งไหมคะ", "พร้อมส่งทันทีค่ะคุณลูกค้า"),
        ("CHAT-1003", "2026-10-07 14:00", "PAGE-01", "S03", "2026-10-07 14:09", 9, "10:00-19:00 (เวลาทำงาน)", "ทันเวลา", 0, "ติดตามพัสดุ", "ขอเลขแทร็กกิ้งออเดอร์เมื่อวานครับ", "เลขแทร็กกิ้ง TH01928374 ครับ"),
        ("CHAT-1004", "2026-10-07 15:20", "PAGE-02", "S04", "2026-10-07 15:31", 11, "10:00-19:00 (เวลาทำงาน)", "ทันเวลา", 0, "สอบถามวิธีใช้", "ทาก่อนนอนหรือตอนเช้าคะ", "ใช้ทาเช้า-ก่อนนอนได้เลยค่ะ"),
        ("CHAT-1005", "2026-10-07 16:40", "PAGE-01", "S05", "2026-10-07 16:45", 5, "10:00-19:00 (เวลาทำงาน)", "ทันเวลา", 0, "ปิดการขาย", "สนใจสั่ง 2 ชุดครับ โอนเงินได้ที่ไหน", "ส่ง QR Code พร้อมแจ้งยอดโอนครับ"),
        
        # Working hours - BREACH PENALTIES (> 15 mins -> Penalty 1)
        ("CHAT-1006", "2026-10-07 10:45", "PAGE-01", "S01", "2026-10-07 11:08", 23, "10:00-19:00 (เวลาทำงาน)", "หักแต้ม (เกิน 15 นาที)", 1, "สอบถามสเปก", "รองรับ Fast Charge 65W ไหมครับ", "ขออภัยที่ตอบช้าครับ รองรับครับ"),
        ("CHAT-1007", "2026-10-07 13:10", "PAGE-02", "S02", "2026-10-07 13:35", 25, "10:00-19:00 (เวลาทำงาน)", "หักแต้ม (เกิน 15 นาที)", 1, "เคลมสินค้า", "ครีมที่ได้กล่องบุบครับ ขอเปลี่ยนได้ไหม", "ขออภัยในความล่าช้าค่ะ ส่งรูปเคลมได้เลยค่ะ"),
        ("CHAT-1008", "2026-10-07 15:00", "PAGE-01", "S03", "2026-10-07 15:19", 19, "10:00-19:00 (เวลาทำงาน)", "หักแต้ม (เกิน 15 นาที)", 1, "ขอใบกำกับภาษี", "ออกใบกำกับภาษีในนามบริษัทได้ไหม", "ออกได้ครับ แจ้งรายละเอียดทางแชตได้เลย"),
        ("CHAT-1009", "2026-10-07 17:15", "PAGE-02", "S04", "2026-10-07 17:48", 33, "10:00-19:00 (เวลาทำงาน)", "หักแต้ม (เกิน 15 นาที)", 1, "สอบถามโปรโมชั่น", "ซื้อ 3 แถม 1 ยังมีอยู่ไหมคะ", "ยังมีอยู่ค่ะคุณลูกค้า"),
        ("CHAT-1010", "2026-10-07 18:30", "PAGE-01", "S05", "2026-10-07 18:52", 22, "10:00-19:00 (เวลาทำงาน)", "หักแต้ม (เกิน 15 นาที)", 1, "สอบถามสาขา", "หน้าร้านมีสาขาแถวสยามไหม", "มีที่สาขาสยามพารากอนชั้น 3 ครับ"),

        # Commuting Morning (08:00 - 10:00) - On time & Delayed (> 15 mins -> NO penalty, log delayed)
        ("CHAT-1011", "2026-10-07 08:30", "PAGE-01", "S01", "2026-10-07 08:42", 12, "08:00-10:00 (ช่วงเดินทาง)", "ทันเวลา", 0, "สอบถามการส่ง", "วันนี้ส่งของรอบกี่โมงครับ", "ตัดรอบส่ง 13:00 น. ครับ"),
        ("CHAT-1012", "2026-10-07 08:45", "PAGE-02", "S02", "2026-10-07 09:25", 40, "08:00-10:00 (ช่วงเดินทาง)", "ล่าช้าช่วงเดินทาง (ไม่หักแต้ม)", 0, "สอบถามส่วนผสม", "ผิวแพ้ง่ายใช้ได้ไหมคะ", "สูตรอ่อนโยน ผิวแพ้ง่ายใช้ได้ค่ะ"),
        ("CHAT-1013", "2026-10-07 09:10", "PAGE-01", "S03", "2026-10-07 09:38", 28, "08:00-10:00 (ช่วงเดินทาง)", "ล่าช้าช่วงเดินทาง (ไม่หักแต้ม)", 0, "สอบถามโค้ดลด", "มีโค้ดส่งฟรีไหมครับ", "เก็บโค้ดหน้าร้านได้เลยครับ"),
        ("CHAT-1014", "2026-10-07 09:30", "PAGE-02", "S04", "2026-10-07 09:40", 10, "08:00-10:00 (ช่วงเดินทาง)", "ทันเวลา", 0, "สอบถามสต็อก", "มีลิปเบอร์ 05 ไหมคะ", "มีพร้อมส่ง 5 แท่งค่ะ"),

        # Commuting Evening (19:00 - 22:00) - On time & Delayed (> 15 mins -> NO penalty, log delayed)
        ("CHAT-1015", "2026-10-07 19:15", "PAGE-01", "S05", "2026-10-07 19:25", 10, "19:00-22:00 (ช่วงเดินทาง)", "ทันเวลา", 0, "เช็กสถานะส่ง", "ของส่งออกหรือยังครับ", "พัสดุเข้าระบบขนส่งแล้วครับ"),
        ("CHAT-1016", "2026-10-07 19:40", "PAGE-02", "S01", "2026-10-07 20:25", 45, "19:00-22:00 (ช่วงเดินทาง)", "ล่าช้าช่วงเดินทาง (ไม่หักแต้ม)", 0, "สอบถามวิธีสั่ง", "สั่งซื้อผ่านช่องทางไหนได้บ้าง", "กดสั่งผ่านแชตหรือลิงก์ตะกร้าได้เลยครับ"),
        ("CHAT-1017", "2026-10-07 20:10", "PAGE-01", "S02", "2026-10-07 20:42", 32, "19:00-22:00 (ช่วงเดินทาง)", "ล่าช้าช่วงเดินทาง (ไม่หักแต้ม)", 0, "สอบถามประกัน", "ประกันศูนย์กี่ปีครับ", "ประกันศูนย์ไทย 2 ปีเต็มครับ"),
        ("CHAT-1018", "2026-10-07 21:00", "PAGE-02", "S03", "2026-10-07 21:12", 12, "19:00-22:00 (ช่วงเดินทาง)", "ทันเวลา", 0, "ถามของแถม", "ยังมีของแถมกระเป๋าผ้าไหม", "ยังมีของแถมอยู่นะคะ"),

        # Night Shifts (22:00 - 08:00) - Active responses recorded as night stat
        ("CHAT-1019", "2026-10-07 22:30", "PAGE-01", "S04", "2026-10-07 22:40", 10, "22:00-08:00 (นอกเวลาทำการ)", "ตอบกะดึก (บันทึกสถิติพิเศษ)", 0, "คำถามทั่วไป", "สินค้ารุ่นใหม่เข้าวันไหน", "สินค้าเข้าวันศุกร์นี้ครับ"),
        ("CHAT-1020", "2026-10-07 23:45", "PAGE-02", "S05", "2026-10-08 00:15", 30, "22:00-08:00 (นอกเวลาทำการ)", "ตอบกะดึก (บันทึกสถิติพิเศษ)", 0, "สอบถามสต็อก", "ยังมีแป้งเบอร์ 02 ไหมคะ", "มีค่ะ พรุ่งนี้จัดส่งรอบเช้าให้เลยค่ะ"),
        ("CHAT-1021", "2026-10-08 01:20", "PAGE-01", "S01", "2026-10-08 01:35", 15, "22:00-08:00 (นอกเวลาทำการ)", "ตอบกะดึก (บันทึกสถิติพิเศษ)", 0, "สนใจสินค้า", "รุ่นนี้กันน้ำได้ไหมครับ", "กันน้ำมาตรฐาน IPX7 ครับ"),
        ("CHAT-1022", "2026-10-08 06:15", "PAGE-02", "S02", "2026-10-08 06:30", 15, "22:00-08:00 (นอกเวลาทำการ)", "ตอบกะดึก (บันทึกสถิติพิเศษ)", 0, "สั่งซื้อด่วน", "โอนเงินแล้วค่ะ รบกวนส่งด่วนนะคะ", "รับยอดเรียบร้อยค่ะ จัดส่งเช้าวันนี้ค่ะ"),

        # Edge cases: AI Filtered non-actionable (Sticker/Thanks) -> No SLA penalty
        ("CHAT-1023", "2026-10-07 14:30", "PAGE-01", "S03", "2026-10-07 15:15", 45, "10:00-19:00 (เวลาทำงาน)", "ยกเว้น SLA (AI กรองสติกเกอร์)", 0, "สติกเกอร์/ขอบคุณ", "ขอบคุณมากครับ (ส่งสติกเกอร์)", "ยินดีให้บริการครับ 😊"),
        ("CHAT-1024", "2026-10-07 17:00", "PAGE-02", "S04", "2026-10-07 17:14", 14, "10:00-19:00 (เวลาทำงาน)", "ทันเวลา", 0, "สอบถามโปร", "มีโปรโมชั่นวันเกิดไหมคะ", "มีส่วนลด 15% ในเดือนเกิดค่ะ"),
    ]

    for row_idx, r in enumerate(raw_data, start=2):
        for col_idx, val in enumerate(r, start=1):
            cell = ws_raw.cell(row=row_idx, column=col_idx, value=val)
            cell.font = font_regular
            cell.border = thin_border
            
            # Formatting and alignments
            if col_idx in (1, 2, 3, 4, 5, 7, 8, 9, 10):
                cell.alignment = Alignment(horizontal="center", vertical="center")
            elif col_idx == 6: # Duration
                cell.alignment = Alignment(horizontal="right", vertical="center")
            else:
                cell.alignment = Alignment(horizontal="left", vertical="center")
                
            # Status styling
            if col_idx == 8:
                if "หักแต้ม" in str(val):
                    cell.fill = penalty_fill
                    cell.font = penalty_font
                elif "ทันเวลา" in str(val):
                    cell.fill = success_fill
                    cell.font = success_font
                elif "ล่าช้า" in str(val):
                    cell.fill = warning_fill
                    cell.font = warning_font
                elif "ตอบกะดึก" in str(val):
                    cell.fill = night_fill
                    cell.font = night_font
                    
            if col_idx == 9 and val > 0:
                cell.fill = penalty_fill
                cell.font = penalty_font

    # Column widths for Raw_Chat_Logs
    col_widths_raw = {
        "A": 14, "B": 20, "C": 12, "D": 10, "E": 20, 
        "F": 14, "G": 24, "H": 28, "I": 15, "J": 18, 
        "K": 32, "L": 35
    }
    for col, width in col_widths_raw.items():
        ws_raw.column_dimensions[col].width = width

    # Save to disk
    output_path = "d:\\workflow ging\\Sales_Chat_SLA_Monitoring_System.xlsx"
    wb.save(output_path)
    print(f"Successfully generated Excel workbook at: {output_path}")

if __name__ == "__main__":
    create_sla_workbook()
