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
