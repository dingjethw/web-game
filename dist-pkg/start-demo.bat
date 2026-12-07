@echo off
rem WebGPU vs WebGL2 demo launcher - no install needed.
rem Starts local asset server, then opens two Chrome windows side by side:
rem   left  = WebGPU, right = WebGL2 (same 2M-splat Sutro scene).
cd /d %~dp0

start /min "" node.exe server.js 8766
timeout /t 2 /nobreak >nul

set "BASE=http://127.0.0.1:8766/viewer/index.html"
set "SCENE=url=http%%3A%%2F%%2F127.0.0.1%%3A8766%%2Fassets%%2Fsutro-2m.rdx"

set "CHROME=C:\Program Files\Google\Chrome\Application\chrome.exe"
if not exist "%CHROME%" set "CHROME=C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"

start "" "%CHROME%" --user-data-dir=%~dp0.chrome-webgpu --new-window --window-size=1280,900 --window-position=0,0 "%BASE%?%SCENE%"
timeout /t 1 /nobreak >nul
start "" "%CHROME%" --user-data-dir=%~dp0.chrome-webgl --new-window --window-size=1280,900 --window-position=1290,0 "%BASE%?gpu=webgpu-gl&%SCENE%"

echo.
echo Two Chrome windows should be open now:
echo   left  = WebGPU
echo   right = WebGL2
echo FPS is shown in each window's top-right panel (Monitors section).
echo Close this window to stop the local server.
pause
taskkill /f /fi "WINDOWTITLE eq node*server*" >nul 2>&1
