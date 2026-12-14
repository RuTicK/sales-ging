@echo off
title Google Sheets Chat SLA Simulator (Live Auto-Sync)
echo ======================================================================
echo    Sales Chat SLA Simulator & Google Sheets Auto-Sync Server
echo ======================================================================
echo.
echo Target Google Sheet: https://docs.google.com/spreadsheets/d/1nwwBTDBgPVC0WH_K_vg8SAEe7tNsJyT-fpq9ZlZ8DAs/edit
echo Target Sheet Tab:    chat_data
echo.
echo [1] Opening simulator in browser: http://localhost:3000/chat_sheets_simulator.html
start "" "http://localhost:3000/chat_sheets_simulator.html"
echo.
echo [2] Starting Auto-Sync Python API Server on port 3000...
echo     (Leave this command window open to keep Auto-Sync active)
echo.
python server.py
pause
