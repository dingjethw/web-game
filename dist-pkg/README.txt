WebGPU vs WebGL2 Performance Demo
==================================

Contents
--------
  start-demo.bat   Double-click to run the demo
  node.exe         Portable Node runtime (server only, no install)
  server.js        Local asset server (serves the 3DGS scene to the browser)
  assets\sutro-2m.rdx   2-million-splat 3D Gaussian Splatting scene (Sutro Tower)

Requirements
------------
  - Windows 10/11 with Google Chrome installed
  - NO internet required. Fully self-contained: the viewer page, the 3D
    engine source (Spark Radix + three.js, all plain readable JS under
    viewer\ and vendor\), and the scene file are all in this package.

Usage
-----
  1. Double-click start-demo.bat
  2. Two Chrome windows open side by side:
       LEFT  window = WebGPU  (panel shows "Monitors - WebGPU")
       RIGHT window = WebGL2  (panel shows "Monitors - WebGL2")
  3. Wait ~10-30 s for the scene to load, then compare the FPS number
     in each window's top-right panel.
  4. Drag with the mouse to orbit the camera in either window.

Notes
-----
  - Rendering engine: Spark Radix (@sparkjsdev/radix, World Labs, MIT license).
  - On integrated GPUs (e.g. Intel Iris Xe) WebGL2 may beat WebGPU for this
    workload; on discrete GPUs and Apple Silicon WebGPU pulls ahead.
    WebGPU also scales to much larger scenes (10M+ splats).
  - Optional bigger scene (10M splats, 749 MB, needs manual download):
    grace-interior-10m.rdx from
    https://storage.googleapis.com/forge-dev-public/asundqui/radix/261015/rdx-sh/grace-interior-10m.rdx
    Drop it into assets\ and change "sutro-2m.rdx" in start-demo.bat.
