@echo off
start "" "C:\Program Files\Google\Chrome\Application\chrome.exe" --user-data-dir="%LOCALAPPDATA%\Temp\chrome-webgpu-gl" --remote-debugging-port=9223 --no-first-run "https://sparkjs.dev/radix/examples/splats/?gpu=webgpu-gl&url=http%%3A%%2F%%2F127.0.0.1%%3A8766%%2Fassets%%2Fgrace-interior-10m.rdx"
