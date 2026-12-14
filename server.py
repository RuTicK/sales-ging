import http.server
import socketserver
import json
import subprocess
import os
import sys
import urllib.parse

PORT = 3000
SPREADSHEET_ID = "1nwwBTDBgPVC0WH_K_vg8SAEe7tNsJyT-fpq9ZlZ8DAs"
SHEET_TAB = "'Chat_Data'!A1"

def get_cli_path():
    exe_path = os.path.expandvars(r"%USERPROFILE%\.gemini\antigravity\plugin_data\gsheets\bin\gsheets-986250228.exe")
    if os.path.exists(exe_path):
        return exe_path
    cmd_path = os.path.expandvars(r"%USERPROFILE%\.gemini\antigravity\bin\gsheets.cmd")
    if os.path.exists(cmd_path):
        return cmd_path
    return r"C:\Users\RuTicK\.gemini\config\plugins\gsheets\skills\gsheets\scripts\gsheets.cmd"

CLI_PATH = get_cli_path()

def append_to_google_sheet(record):
    """
    Appends a single record to Google Sheets Chat_Data tab via gsheets CLI.
    Record structure:
    [Chat ID, Page, Customer, Agent, Customer Time, Replay Time, Response Minutes, ช่วงเวลา, ผลการตรวจสอบ, คะแนนที่หัก, สถิติ]
    """
    row_values = [
        str(record.get("id", "")).strip(),
        str(record.get("page", "")).strip(),
        str(record.get("customer", "")).strip(),
        str(record.get("agent", "")).strip(),
        str(record.get("cTime", "")).strip(),
        str(record.get("rTime", "")).strip(),
        str(record.get("mins", "")).strip(),
        str(record.get("period", "")).strip(),
        str(record.get("result", "")).strip(),
        str(record.get("penalty", "0")).strip(),
        str(record.get("stat", "-")).strip()
    ]
    row_str = ",".join(row_values)
    
    cmd = [CLI_PATH, "mutate", "append", SPREADSHEET_ID, SHEET_TAB, row_str]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    if res.returncode == 0:
        return True, res.stdout.strip(), row_str
    else:
        return False, res.stderr.strip() or res.stdout.strip(), row_str

def read_from_google_sheet():
    """
    Reads recent records from Google Sheets Chat_Data tab.
    """
    cmd = [CLI_PATH, "readonly", "read", SPREADSHEET_ID, "'Chat_Data'!A1:K300"]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if res.returncode != 0:
        return []
    
    lines = res.stdout.strip().split("\n")
    if len(lines) < 2:
        return []
    
    records = []
    # line 0 is header
    for line in lines[1:]:
        parts = line.split("\t")
        if len(parts) >= 11 and parts[0].strip():
            records.append({
                "id": parts[0].strip(),
                "page": parts[1].strip(),
                "customer": parts[2].strip(),
                "agent": parts[3].strip(),
                "cTime": parts[4].strip(),
                "rTime": parts[5].strip(),
                "mins": int(parts[6].strip()) if parts[6].strip().isdigit() else parts[6].strip(),
                "period": parts[7].strip(),
                "result": parts[8].strip(),
                "penalty": int(parts[9].strip()) if parts[9].strip().isdigit() else 0,
                "stat": parts[10].strip()
            })
    return records

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == '/api/status':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            resp = {
                "status": "online",
                "service": "Google Sheets Chat SLA Backend",
                "spreadsheetId": SPREADSHEET_ID,
                "tab": "Chat_Data",
                "cli": CLI_PATH
            }
            self.wfile.write(json.dumps(resp, ensure_ascii=False).encode('utf-8'))
            return
            
        elif parsed.path == '/api/read-sheet':
            records = read_from_google_sheet()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            resp = {
                "success": True,
                "count": len(records),
                "records": records
            }
            self.wfile.write(json.dumps(resp, ensure_ascii=False).encode('utf-8'))
            return

        # Fallback to standard static file server
        super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == '/api/append':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')
            
            try:
                data = json.loads(body)
                # Supports either direct record object or { data: record }
                record = data.get("data", data)
                
                success, msg, row_str = append_to_google_sheet(record)
                
                self.send_response(200 if success else 500)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.end_headers()
                
                response_payload = {
                    "success": success,
                    "message": msg,
                    "row": row_str,
                    "id": record.get("id", "")
                }
                self.wfile.write(json.dumps(response_payload, ensure_ascii=False).encode('utf-8'))
            except Exception as e:
                self.send_response(400)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.end_headers()
                self.wfile.write(json.dumps({"success": False, "error": str(e)}).encode('utf-8'))
            return

        self.send_response(404)
        self.end_headers()

if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    # Allow port reuse
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"[*] Sales Chat SLA Server running on http://localhost:{PORT}")
        print(f"[*] CLI Engine: {CLI_PATH}")
        print(f"[*] Target Sheet: {SPREADSHEET_ID} (Tab: Chat_Data)")
        httpd.serve_forever()
