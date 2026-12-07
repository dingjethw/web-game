# WebGPU vs WebGL2 3DGS Demo

WebGPU 与 WebGL2 性能对比演示：同一个 3D 高斯泼溅（3DGS）场景，
分别用 WebGPU 和 WebGL2 渲染，实时帧率对比。

渲染引擎：Spark Radix（[@sparkjsdev/radix](https://github.com/sparkjsdev/radix)，
World Labs，MIT 协议），基于 three.js WebGPURenderer。

## 快速开始（分发包）

`dist-pkg/` 是给同事的免安装包，双击 `start-demo.bat` 即跑：

1. 启动本地文件服务器（server.js，CORS + Range，端口 8766）
2. 打开两个 Chrome 窗口：左 = WebGPU，右 = WebGL2，同一 Sutro 2M splat 场景
3. 每个窗口右上角面板显示实时 FPS（"Monitors · WebGPU" / "Monitors · WebGL2"）

完整操作步骤见 `dist-pkg/使用步骤.md`。

### 两个大文件不进 git（GitHub 单文件 100MB 限制）

- `dist-pkg/node.exe` — 任意 Node.js 18+ 的 node.exe 拷贝一份即可
  （https://nodejs.org/dist/ 下载 win-x64 zip，解压取 node.exe）
- `dist-pkg/assets/sutro-2m.rdx` — 场景文件（147MB）：
  https://storage.googleapis.com/forge-dev-public/asundqui/radix/261015/rdx-sh/sutro-2m.rdx
- 可选更大场景 `grace-interior-10m.rdx`（749MB）：
  https://storage.googleapis.com/forge-dev-public/asundqui/radix/261015/rdx-sh/grace-interior-10m.rdx

## 源码结构

- `dist-pkg/viewer/` — Radix splat 查看器页面（来自 sparkjs.dev，importmap 已改本地）
- `dist-pkg/vendor/` — three.js 0.186、@sparkjsdev/radix 0.0.1、tweakpane（全部为可读 JS 源码）
- `dist-pkg/server.js` — 本地静态服务器（无依赖，支持 Range 请求，RDX 流式加载必需）
- `dist-pkg/start-demo.bat` — 一键启动
- `webgpu-vs-webgl.html` — 零依赖手写微基准（WebGL2/WebGPU 实例化立方体，?backend= 切换）
- `spark-compare/` — 早期 Spark(WebGL2) vs Radix(WebGPU) CDN 版对比页
- `serve.py` / `cdp-eval.js` / `layout.py` — 开发期工具（CORS 服务器 / CDP 驱动 / 窗口摆放）

## 实测结论（Intel Iris Xe 核显，Chrome，Windows 11）

| 场景 | WebGPU | WebGL2 |
|---|---|---|
| Sutro 2M splat | 18 FPS | 33~36 FPS |
| Grace 10M splat | 11~12 FPS（单窗口） | 初始 CPU 排序需数分钟 |

- 核显上 Radix 的 WebGL2 路径反而更快（与官方文档一致：Apple Silicon 上 WebGPU 才反超 1.37x）
- Windows 上 Chrome/Firefox 的 WebGPU 底层均为 D3D12，无 Vulkan 路径
  （Firefox 自 v119 起强制 DX12，Mozilla bug 1853140）

---

# WebGPU vs WebGL2 3DGS Demo (English)

A WebGPU vs WebGL2 performance comparison: the same 3D Gaussian Splatting
(3DGS) scene rendered side by side on both APIs, with live FPS.

Renderer: Spark Radix ([@sparkjsdev/radix](https://github.com/sparkjsdev/radix),
by World Labs, MIT license), built on three.js's WebGPURenderer.

## Quick start (distribution package)

`dist-pkg/` is a no-install package — double-click `start-demo.bat`:

1. Starts a local file server (server.js, CORS + Range support, port 8766)
2. Opens two Chrome windows: LEFT = WebGPU, RIGHT = WebGL2,
   both rendering the same 2M-splat Sutro Tower scene
3. Each window's top-right panel shows live FPS
   ("Monitors · WebGPU" / "Monitors · WebGL2")

Full step-by-step guide: `dist-pkg/使用步骤.md` (bilingual CN/EN).

### Two big files are NOT in git (GitHub's 100MB file limit)

- `dist-pkg/node.exe` — copy any Node.js 18+ `node.exe`
  (download the win-x64 zip from https://nodejs.org/dist/ and extract it)
- `dist-pkg/assets/sutro-2m.rdx` — scene file (147MB):
  https://storage.googleapis.com/forge-dev-public/asundqui/radix/261015/rdx-sh/sutro-2m.rdx
- Optional bigger scene `grace-interior-10m.rdx` (749MB):
  https://storage.googleapis.com/forge-dev-public/asundqui/radix/261015/rdx-sh/grace-interior-10m.rdx

## Source layout

- `dist-pkg/viewer/` — Radix splat viewer page (from sparkjs.dev, importmap rewritten to local)
- `dist-pkg/vendor/` — three.js 0.186, @sparkjsdev/radix 0.0.1, tweakpane (all readable JS source)
- `dist-pkg/server.js` — zero-dependency static server (Range requests required for RDX streaming)
- `dist-pkg/start-demo.bat` — one-click launcher
- `webgpu-vs-webgl.html` — zero-dependency hand-written micro-bench (instanced cubes, `?backend=` switch)
- `spark-compare/` — earlier CDN-based Spark(WebGL2) vs Radix(WebGPU) comparison pages
- `serve.py` / `cdp-eval.js` / `layout.py` — dev tooling (CORS server / CDP driver / window placer)

## Measured results (Intel Iris Xe iGPU, Chrome, Windows 11)

| Scene | WebGPU | WebGL2 |
|---|---|---|
| Sutro 2M splats | 18 FPS | 33~36 FPS |
| Grace 10M splats | 11~12 FPS (single window) | initial CPU sort takes minutes |

- On this iGPU Radix's WebGL2 path is actually faster (consistent with the
  official numbers: WebGPU only pulls ahead on Apple Silicon, 1.37x)
- On Windows, both Chrome and Firefox run WebGPU over D3D12 — there is no
  Vulkan path (Firefox has forced DX12 since v119, Mozilla bug 1853140)
