@echo off
cd /d "%~dp0"
where node >nul 2>nul
if errorlevel 1 (
  echo Node.js was not found, so the ready-made version will open instead.
  start "" "ChaptersLove.html"
  exit /b
)
if not exist node_modules call npm install
call npm run dev
