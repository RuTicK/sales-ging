@echo off
title Sales Chat SLA Simulator & n8n / Sheets Connector
echo ======================================================================
echo    Starting Sales Chat SLA Simulator & Auto-Sync Server (PoC)
echo ======================================================================
echo.
echo [1] Opening index.html in your default web browser...
start "" "http://localhost:3000/index.html"
echo.
echo [2] Opening Google Sheets Simulator...
start "" "http://localhost:3000/chat_sheets_simulator.html"
echo.
echo [3] Launching Python Auto-Sync Server on port 3000...
echo     URL: http://localhost:3000
echo.
python server.py
pause
