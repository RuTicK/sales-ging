import subprocess
import sys

def append_row(row_str):
    cli = r"C:\Users\RuTicK\.gemini\config\plugins\gsheets\skills\gsheets\scripts\gsheets.cmd"
    sheet_id = "1nwwBTDBgPVC0WH_K_vg8SAEe7tNsJyT-fpq9ZlZ8DAs"
    target_range = "'Chat_Data'!A1"
    
    cmd = [cli, "mutate", "append", sheet_id, target_range, row_str]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    return res.returncode, res.stdout, res.stderr

if __name__ == "__main__":
    test_row = "C116,Page 1,Customer Test,sale 1,2026-11-10 19:15,2026-11-10 19:22,7,ช่วงเดินทางตอนเย็น,ตอบตรงเวลา,0,-"
    code, out, err = append_row(test_row)
    print("Return code:", code)
    print("Stdout:", out)
    print("Stderr:", err)
