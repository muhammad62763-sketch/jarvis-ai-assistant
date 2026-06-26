@echo off
title JARVIS AI
echo ============================
echo    JARVIS AI - Starting...
echo ============================
echo.
start "JARVIS Backend" cmd /k "cd /d "%~dp0backend" && start.bat"
timeout /t 5 /nobreak >nul
start "JARVIS Frontend" cmd /k "cd /d "%~dp0frontend" && start.bat"
timeout /t 8 /nobreak >nul
start http://localhost:3000
pause
