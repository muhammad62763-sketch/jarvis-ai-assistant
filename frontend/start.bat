@echo off
cd /d "%~dp0"
echo Installing frontend...
npm install --legacy-peer-deps
echo.
echo Starting JARVIS Frontend...
npm start
