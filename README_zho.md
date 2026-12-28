<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/ELECTRO_HOBBY_3D_BANNER.svg" alt="Electro Hobby 3D Banner" width="100%">
</p>

# Electro Hobby 3D 🤖🚀

<p align="center">
  🇺🇸 <a href="README.md">English</a> |
  <a href="README\_spa.md">🇪🇸 Español</a> |
  <a href="README\_fra.md">🇫🇷 Français</a> |
  <a href="README\_ita.md">🇮🇹 Italiano</a> |
  <a href="README\_deu.md">🇩🇪 Deutsch</a> |
  <b>🇨🇳 简体中文</b> |
  <a href="README\_jpn.md">🇯🇵 日本語</a> |
  <a href="README\_por.md">🇵🇹 Português</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0-blue.svg" alt="License GPL 3.0">
  <img src="https://img.shields.io/badge/Hardware-CERN%20OHL--S-orange.svg" alt="Hardware CERN OHL">
  <img src="https://img.shields.io/badge/Ecosystems-6%20%2B%20Tools-00E5FF.svg" alt="六个生态系统和工具组">
</p>

六个独立的工程生态系统，出自同一位作者。**HYDRA-UMC** 是一个多层工业机器人平台，涵盖从实时固件到认知 AI 的全栈技术。**URTC** 是其通用的机器人工具子系统：专为机器人的末端执行器开发的实时固件和桌面/Web 工具，作为独立产品开发，拥有独立版本控制和维护工具。**A.R.M.O.R.** 是一个独立且公开的周界安全与家庭自动化生态系统——雷达存在检测、太阳能与电力监测，以及带有网页端和移动端客户端的中央协调器。**EH3D Fabrication Suite** 是一个集成的软件生态系统，用于 PCB 原型制作、CAM 处理、计算机视觉检测、贴片机（Pick \& Place）管理以及与 HYDRA-UMC 硬件和专用车间机械对接的 CNC/激光控制。 **SYNWAVE** 和 **NEXUSWAVE** 是两个处于起步阶段的广播生态系统：SYNWAVE 面向数字 FM 与 DAB 发射机，NEXUSWAVE 面向 MPX 基带上的模拟 FM。两者目前仍处于初期阶段，尚未在真实硬件上做过任何测试。


## 🚦 项目状态

每一行是本仓库的一个部分，灯号表示它今天做到了哪一步。内容依据仓库能够展示的证据（测试、构建、运行），而不是计划。

🟢 已完成并验证 · 🟡 可用，有已知限制 · 🟠 部分完成或尚未验证 · 🔴 未完成或不可用

| 领域 | 状态 | 在这里的含义 |
|---|---|---|
| 仪表板与监控 | 🟡 | 当仪表板自身代码发生变化或有人手动启动构建时，GitHub Actions 才会重新生成它。没有任何工作流定时运行：CI 监控、健康矩阵、链接检查和发布摘要只能手动运行。 |
| 测试 | 🟢 | 965 项测试通过（`python -m unittest discover -s tests`）：目录、监控、横幅、七个看板（HYDRA-UMC、URTC、A.R.M.O.R.、EH3D、SYNWAVE、NEXUSWAVE 和 Tools）的路线图初始化、README 一致性，以及仪表盘（各标签页、图表、哨兵和同一水平的七个分组）。 |
| 目录与版本 | 🟢 | 每张项目表的版本（最近发布的版本；`*` 表示尚无发布版本的仓库的清单版本）和说明都由脚本填写；任何一项出现偏差，CI 就会失败。 |
| 进度条 | 🟢 | 每个生态系统的百分比由 `scripts/ecosystem_progress.py` 根据各仓库在自己的清单中声明的成熟度和验证依据，以及已发布的版本、测试、通过的 CI 和八种语言的文档计算，并随仪表盘一起刷新；100% 的里程碑仍然是一个完全集成并在真实硬件上运行的生态系统。 |
| 八种语言一致性 | 🟢 | 八份 README 保持相同的章节、相同的 GitHub 链接和相同的表格行数，其中任何一份偏离时测试都会失败。 |
| 真实硬件 | 🟢 | 不适用：本仓库保存的是个人主页及其自动化，没有任何部分在硬件上运行。 |
| 文档 | 🟢 | 八种语言的 README，介绍六个生态系统，并附有 GitHub 协作指南和社区文件。 |

**状态表统计之外、在真实设备上试过的部分：** HYDRA-UMC 在测试台上试过，尚未日常使用。URTC 的固件和工具在 STM32F303 开发板上试过。监控器的 Android 应用在真实手机上使用过。未测试或未确认：iOS 和 Hailo。尚未组装任何自行设计的电路板，也没有任何认证。

## 🧭 关于 Electro Hobby 3D 及其更新器

**Electro Hobby 3D** 是 JuanenRac 的工坊：电子、机器人和软件都在同一个地方设计、制造、编程和测试。每个仓库都用清单描述自己，带有自己的文档，并说明哪些在真实硬件上试过、哪些没有。

[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) 是**拥有更新器的六个生态系统的更新器**：一个窗口和一个命令行，把工作交给各个生态系统自己的更新器，由后者发现、安装和更新其仓库。下面的每个生态系统都会点明自己的更新器。

| 生态系统 | 是什么 | 更新器 |
|---|---|---|
| **HYDRA-UMC** | 工业机器人与机器控制，从实时固件到认知 AI | [HYDRA-UMC-UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER) |
| **URTC** | 机器人末端执行器的固件与工具 | [URTC-UPDATER](https://github.com/JuanenRac/URTC-UPDATER) |
| **A.R.M.O.R.** | 周界安防与家庭自动化 | [ARMOR-UPDATER](https://github.com/JuanenRac/ARMOR-UPDATER) |
| **EH3D Fabrication Suite** | PCB 原型制作、CAM、CNC 与激光、贴片 | [EH3D-UPDATER](https://github.com/JuanenRac/EH3D-UPDATER) |
| **SYNWAVE** | 数字 FM 与 DAB 发射机和激励器 | [SYNWAVE-UPDATER](https://github.com/JuanenRac/SYNWAVE-UPDATER) |
| **NEXUSWAVE** | 基于 MPX 基带的模拟 FM 广播平台 | [NEXUSWAVE-UPDATER](https://github.com/JuanenRac/NEXUSWAVE-UPDATER) |

第七组 **工具(Tools)** 在下方有独立的章节。

\---

# 🐙 HYDRA-UMC

<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/HYDRA_BANNER.svg" alt="HYDRA-UMC Ecosystem Banner" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-STM32H757%20%7C%20Jetson%20Orin%20NX-red.svg" alt="Platform">
  <img src="https://img.shields.io/badge/AI-Jetson%20Orin%20NX%20%7C%20Hailo--8-green.svg" alt="AI Power">
  <img src="https://img.shields.io/badge/Stack-React%20%7C%20Flutter%20%7C%20Python-blueviolet.svg" alt="Stack">
</p>

欢迎来到 **HYDRA-UMC 生态系统**，这是一个多层工业机器人平台，跨越了从底层实时固件到高层认知 AI 的各个领域。该组织托管了许多专门的项目，旨在完美协同工作，以实现微型工厂自动化和群集机器人技术。

**更新器：** [HYDRA-UMC-UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER) 检测、安装并更新该生态系统的仓库；[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) 则对全部六个生态系统这样做。

## 📈 生态系统进展

<!-- progress:hydra-umc -->
`\[████████████░░░░░░░░] 60%` — 根据真实数据计算：其 59 个仓库各自在自己的清单中声明的成熟度和验证依据，以及已发布的版本、测试、通过的 CI 和八种语言的文档。100% 的里程碑是一个完全集成并在真实硬件上运行的生态系统。
<!-- /progress:hydra-umc -->

<!-- status:hydra-umc -->
### 🚦 生态系统状态

针对整个生态系统，根据真实数据计算，绝不手写；90 % 以上的仓库达标为绿灯，60 % 以上为黄灯，30 % 以上为橙灯。

| 领域 | 状态 | 进度 | 说明 |
| --- | :---: | --- | --- |
| 软件 | 🟢 | `█████████▊ 97%` | 59 个仓库中有 57 个至少达到可用阶段，依据是各自清单中声明的成熟度。 |
| 测试 | 🟢 | `██████████ 100%` | 59 个仓库中有 59 个有自动化测试。 |
| 持续集成 | 🟢 | `██████████ 100%` | 59 个仓库中有 59 个在主分支上最近一次 CI 运行为绿色。 |
| 已发布版本 | 🟢 | `██████████ 100%` | 59 个仓库中有 59 个至少发布过一个版本。 |
| 文档 | 🟢 | `██████████ 100%` | 59 个仓库中有 59 个提供八种语言的 README。 |
| 仿真 | 🟢 | `██████████ 100%` | 59 个仓库中有 59 个至少在仿真器中验证过。 |
| 真实硬件 | 🔴 | `█▎░░░░░░░░ 13%` | 依赖硬件的 38 个仓库中有 5 个在台架或现场验证过；其余从未在真实设备上运行。 |
| 生产 | 🔴 | `▊░░░░░░░░░ 8%` | 59 个仓库中有 5 个已成熟或已投入生产。 |
<!-- /status:hydra-umc -->

> \[!IMPORTANT]
> 🛠️ \*\*项目暂缓 — 正在构建真实硬件。\*\* 活跃开发已暂时搁置，同时正在切实构建物理机器人单元（框架、接线、真实的 Jetson Orin NX 和 STM32H757 板），以便下一阶段的工作有实际的硬件可供运行和验证，而不仅仅是一个上升的进度条。一旦该构建到位，工作将重新恢复。

\---

## 🚀 核心特性与可扩展性

* **多机器人可扩展性**：支持最多 8 个分布式机器人单元（目前支持 3、4、5 和 6 自由度；未来版本将扩展到 7、8、9 自由度以及双机器人架构）。
* **可扩展本地轴级**：HYDRA-UMC 主板在三个 PCIe 端口中接受插入式轴卡（通过 SPI 控制的 TMC5160 驱动器），构成用于辅助任务的 **6 轴本地轴级**，例如副机器人、ATC（自动换刀）转盘、传送带同步或 XYZ 工作台龙门。

\---

## 🏗️ 生态系统架构

v1.1 生态系统是一个分层的产品平台：它构建在成熟的 Linux 和 Raspberry Pi 技术之上，而不是创建一个新的操作系统或替代供应商的 API。

1. **平台基础**： NVIDIA Jetson Orin NX 16 GB 主机运行 Linux 和标准服务；搭载 Raspberry Pi OS ARM64 的 Raspberry Pi CM5 是 HYDRA-UMC-OS 目前打包的台架试点平台。
2. **平台与契约**：**HYDRA-UMC-OS** 在 Raspberry Pi OS 上打包了可重现的配置文件、服务、诊断和更新；**HYDRA-UMC-SDK** 发布了版本化的契约、瘦客户端和一致性夹具（conformance fixtures）。
3. **实时执行**：**HYDRA-UMC** 固件在 STM32H757/MCU 上管理运动限制、看门狗和安全停止；工具本身及其对末端执行器的实时控制权属于下方独立的 **URTC** 生态系统。
4. **协调与运维**：服务器服务、任务调度、遥测和配置在不绕过 MCU 安全边界的情况下协调设备。
5. **操作员界面**：Studio、Suite、DSI、Web、桌面、移动和 CLI 客户端均使用 SDK 契约。
6. **感知与智能**：视觉、Hailo 和认知服务提出观察结果或计划；它们不具有物理安全权限。
7. **工程、工业与数据**：数字孪生（Digital Twin）、HIL/物理引擎、OPC-UA/MQTT/MTConnect 网关和数据服务验证并集成系统。

有关实现指导，请从 **HYDRA-UMC-OS** 中的公共架构和服务文档开始，然后使用 **HYDRA-UMC-SDK** 中的契约和一致性规则。MCU 的安全权限在每个流程中都得到严格维护。

\---

## 🛠️ 技术栈与工具

该生态系统利用了现代的高性能技术栈，以确保关键任务的可靠性：

### 💠 嵌入式与实时（执行层）

* **微控制器**：STM32H757（Cortex-M7 480 MHz + Cortex-M4 240 MHz）、STM32G474（170MHz）、STM32F303。
* **框架**：FreeRTOS（AMP 模式）、CMSIS-DSP、STM32 HAL/LL。
* **协议**：FDCAN (1Mbps/5Mbps)、CAN-OTA、SPI（H757 ↔ Jetson）、I2C、UART。
* **运动学**：S曲线配置文件生成、实时逆运动学（IK）。

### 🧠 边缘 AI 与感知（智能层）

* **加速器**：NVIDIA Jetson Orin NX 16 GB（100 TOPS）、Hailo-8（26 TOPS，用于 8 路摄像头视觉）。
* **模型**：YOLOv10（检测）、OpenVLA（动作）、Whisper（语音）、Llama-3（推理）。
* **节点间通信**：基于 Protobuf 的 gRPC 和高速 SPI-DMA 元数据交换。

### 🌐 后端与协调（协调层）

* **运行时**：Node.js 20+ (API)、Rust 1.80+ (编排器)、Go (CLI)。
* **基础设施**：Express、Fastify、Socket.io (WebSocket)、gRPC。
* **数据库**：InfluxDB/TimescaleDB (遥测)、Redis (状态)、SQLite。

### 💻 仪表板与用户界面（交互层）

* **Web 端**：React 19、Vite、Three.js (3D 视口)、Tailwind CSS。
* **原生端**：Python 3.12/PySide6 (Suite)、Kotlin (Android 原生)、Flutter 3.x (iOS \& DSI)。

\---

## 📋 系统要求

* **计算节点**：配有 NVMe/eMMC 存储的 NVIDIA Jetson Orin NX 16 GB。
* **AI 硬件**：Hailo-8 M.2 模块（Key M）。
* **现场总线**：用于局域网的千兆以太网以及用于执行器的 FDCAN (ISO 11898-1:2015)。
* **客户端操作系统**：Android 10+、iOS 15+、Windows 10/11（高DPI）、Ubuntu 22.04 LTS。

\---

## 🔒 工业安全与保障

* **E-STOP 层**：硬接线紧急停止线路 + 高优先级 CAN 紧急帧（<1ms）。
* **AI 安全**：3D 安全区域，在检测到人类闯入时自动切断电机扭矩。
* **网络安全**：基于 JWT 的无状态认证 + 用于安全节点间流量的 mTLS。
* **完整性**：用于工具生命周期审计和状态恢复的非易失性 F-RAM。

\---

## 🔧 硬件极客：构建您自己的载板（Carrier Board）

机器人控制板在自己的连接器上承载 **NVIDIA Jetson Orin NX 16 GB** 模块，并通过 SPI 与 STM32H757 相连，STM32H757 是该链路的主机；**Raspberry Pi CM5** 的双 Hirose DF40 连接器采用固定、官方、公开的引脚定义（Raspberry Pi 官方 CM5 数据手册表 5），仍是台架试点路径。兼容的第三方载板是一个现实可行的项目，而不是逆向工程练习：

* **从这里开始**：[`HYDRA-UMC/docs/PINOUT\_CM5\_CARRIER.TXT`](https://github.com/JuanenRac/HYDRA-UMC/blob/main/docs/PINOUT_CM5_CARRIER.TXT) —— 该板实际使用了哪些 CM5 的固定引脚（以太网、2 个原生的 USB3 SuperSpeed PHY、CM5 侧的冷却风扇接头）以及原因，已根据官方引脚表按功能重新整理。
* **轻松上手的途径**：标准的 **Raspberry Pi 40 引脚 GPIO 接头**（自 2014 年以来保持不变的“B+”布局）在该板上的引出方式与任何 Raspberry Pi 完全相同——现有的 RPi HAT 和 GPIO 工具无需修改即可工作。该板自身的 STM32 链路已经使用的少数几个位置已进行了丝网印刷/注释，以便您知道跳过哪些位置。
* **深入了解**：[`docs/architecture.md`](https://github.com/JuanenRac/HYDRA-UMC/blob/main/docs/architecture.md) 介绍 Jetson Orin NX、STM32H757“运动学大脑”和 STM32G474“机器人控制器”如何相互通信（以 H757 为主机的 SPI 链路、FDCAN1 和 CM7↔CM4 IPC 邮箱）——如果要与本项目自己的固件保持兼容，载板重新设计时需要保留的那一层。
* 每个引脚排列文档都清楚地说明它是 **CONFIRMED（已确认）**（直接取自官方数据手册表）还是 **PROPOSED（建议）**（本项目自身的布线选择，在衍生载板上可以采用不同的选择）——在将信号分配视为固定之前，请先阅读该状态行。

这不是一个引导式教程（没有适合每个用例的单一“正确”载板）——它是经验丰富的硬件设计人员需要的基础参考材料，使他们能够从已知良好的引脚图开始，而不是仅依靠数据手册。

\---

## 📁 HYDRA-UMC 项目目录

生态系统新手？执行 `./starter-kit.sh`（或在 Windows 上执行 `starter-kit.bat`）会克隆 13 个核心仓库——一个精心挑选的起始集——作为同一目录下的同级目录：这里每个跨仓库脚本都已经假定的标准布局。第二个 argumento（第二个参数）会通过其清单动态发现并克隆整个生态系统：`hydra-umc`、`urtc`、`armor`、`eh3d` 或 `all`（例如 `./starter-kit.sh \~/work armor`）。重新运行它是安全的：任何已经克隆的内容都不会被触动。从那里开始，每个生态系统的更新程序——或者适用于所有四个的 [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER)——可以检查版本并构建/更新任何其他项目。

### 🧱 平台基础与契约

|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-OS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OS](https://github.com/JuanenRac/HYDRA-UMC-OS)|0.7.2|面向 CM5 的 Raspberry Pi OS 平台层：配置档案、配置、诊断、服务和更新；不是新的发行版。|
|<img src="icons/repos/HYDRA-UMC-SDK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SDK](https://github.com/JuanenRac/HYDRA-UMC-SDK)|0.8.0.2|针对服务、UI 和 CM5 适配器的共享版本化契约、瘦客户端和一致性测试夹具；它不会替代供应商的 API。|
|<img src="icons/repos/HYDRA-UMC-CONNECTOR-HUB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑CONNECTOR‑HUB](https://github.com/JuanenRac/HYDRA-UMC-CONNECTOR-HUB)|0.2.4|面向外部机器连接器的适配器清单的声明式注册表与校验器。|

### 💠 核心控制与操作员客户端

|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC](https://github.com/JuanenRac/HYDRA-UMC)|0.3.7|适用于 STM32H757/G474 且带 S 曲线运动学的核心运动控制固件。|
|<img src="icons/repos/HYDRA-UMC-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SERVER](https://github.com/JuanenRac/HYDRA-UMC-SERVER)|0.8.4.0|用于机器人编排的无头（Headless）Node.js API 和 WebSocket 后端。|
|<img src="icons/repos/HYDRA-UMC-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑STUDIO](https://github.com/JuanenRac/HYDRA-UMC-STUDIO)|0.8.3.2|用于 3D 机器人监控和控制的高级基于 React 的 Web 仪表板。|
|<img src="icons/repos/HYDRA-UMC-STUDIO-KIT.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑STUDIO‑KIT](https://github.com/JuanenRac/HYDRA-UMC-STUDIO-KIT)|0.0.7|HYDRA-UMC 网页客户端共用的 TypeScript 工具包：会话、HTTP 客户端、连接历史、偏好设置和导览。|
|<img src="icons/repos/HYDRA-UMC-SUITE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SUITE](https://github.com/JuanenRac/HYDRA-UMC-SUITE)|0.8.1.5|用于工业自动化的高性能 Python/Qt 桌面应用程序。|
|<img src="icons/repos/HYDRA-UMC-DSI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DSI](https://github.com/JuanenRac/HYDRA-UMC-DSI)|0.4.4|专为 7 英寸工业显示器（CM5）设计的基于 Flutter 的触摸界面。|
|<img src="icons/repos/HYDRA-UMC-ANDROID-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑ANDROID‑CONTROL](https://github.com/JuanenRac/HYDRA-UMC-ANDROID-CONTROL)|0.8.1.5|带生物识别登录的远程机器人管理原生 Kotlin 移动应用。|
|<img src="icons/repos/HYDRA-UMC-IOS-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑IOS‑CONTROL](https://github.com/JuanenRac/HYDRA-UMC-IOS-CONTROL)|0.4.2|带实时 WebSocket 同步的 iOS/iPadOS 专用 Flutter 移动应用。|
|<img src="icons/repos/HYDRA-UMC-EDITOR-URDF.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑EDITOR‑URDF](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-URDF)|0.2.5|用于验证机器人模型并将其推送到目录中的图形化 URDF 编辑器。|
|<img src="icons/repos/HYDRA-UMC-EDITOR-STL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑EDITOR‑STL](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-STL)|0.2.5|桌面 STL 模型编辑器——在共享模型目录中转换、替换、移除和添加真实部件。|
| <img src="icons/repos/HYDRA-UMC-MESHES.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑MESHES](https://github.com/JuanenRac/HYDRA-UMC-MESHES) | 0.1.4 | 桌面和网页应用共用的 3D 网格（STL 和 GLB），以带校验和的发布包形式只发布一次。 |

### 👁️ 视觉 AI 节点（Hailo-8 优化）

|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-VISION-NODE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VISION‑NODE](https://github.com/JuanenRac/HYDRA-UMC-VISION-NODE)|0.2.7|用于 8 路同时接入的 USB 3.0 相机流的高速感知节点。|
|<img src="icons/repos/HYDRA-UMC-VISION-STREAMER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VISION‑STREAMER](https://github.com/JuanenRac/HYDRA-UMC-VISION-STREAMER)|0.2.9|针对工业视频中继优化的 GStreamer/MediaMTX 管道。|
|<img src="icons/repos/HYDRA-UMC-DETECTION-HEF.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DETECTION‑HEF](https://github.com/JuanenRac/HYDRA-UMC-DETECTION-HEF)|0.2.5|用于 SMD 和元件质量保证（QA）的硬件加速 YOLO 模型库。|
|<img src="icons/repos/HYDRA-UMC-SAFETY-ZONES.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SAFETY‑ZONES](https://github.com/JuanenRac/HYDRA-UMC-SAFETY-ZONES)|0.3.0|用于机器人工作空间保护的实时 AI 入侵检测。|
|<img src="icons/repos/HYDRA-UMC-VISUAL-SERVOING-API.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VISUAL‑SERVOING‑API](https://github.com/JuanenRac/HYDRA-UMC-VISUAL-SERVOING-API)|0.2.9|用于亚毫米级位姿校正的基于图像的运动学反馈。|

### 🧠 认知 AI 节点（Jetson Orin NX 优化）

|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-COGNITIVE-NODE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑COGNITIVE‑NODE](https://github.com/JuanenRac/HYDRA-UMC-COGNITIVE-NODE)|0.2.5|用于逻辑任务规划和语音控制的语义推理节点。|
|<img src="icons/repos/HYDRA-UMC-VLA-ENGINE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VLA‑ENGINE](https://github.com/JuanenRac/HYDRA-UMC-VLA-ENGINE)|0.2.8|用于复杂任务执行的视觉-语言-动作（Vision-Language-Action）模型实现。|
|<img src="icons/repos/HYDRA-UMC-VOICE-UI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VOICE‑UI](https://github.com/JuanenRac/HYDRA-UMC-VOICE-UI)|0.2.9|用于自然语言操作员交互的本地私有 STT/TTS 管道。|
|<img src="icons/repos/HYDRA-UMC-SEMANTIC-PLANNER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SEMANTIC‑PLANNER](https://github.com/JuanenRac/HYDRA-UMC-SEMANTIC-PLANNER)|0.2.4|具有上下文感知错误恢复功能的基于 LLM 的任务编排器。|
|<img src="icons/repos/HYDRA-UMC-DOCS-QA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DOCS‑QA](https://github.com/JuanenRac/HYDRA-UMC-DOCS-QA)|0.2.4|经技术手册和源代码训练的基于 RAG 的 AI 助手。|
|<img src="icons/repos/HYDRA-UMC-LOCAL-TECHNICIAN.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑LOCAL‑TECHNICIAN](https://github.com/JuanenRac/HYDRA-UMC-LOCAL-TECHNICIAN)|0.2.7|在本地运行、由策略管控的 AI 维护技术员：风险等级和工具白名单；检索到的文档永远无法触发工具调用。|

### 🐝 编排与群控

|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-ORCHESTRATOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑ORCHESTRATOR](https://github.com/JuanenRac/HYDRA-UMC-ORCHESTRATOR)|0.3.1|用于多机器人协调和防碰撞的车队管理器。|
|<img src="icons/repos/HYDRA-UMC-SWARM-SYNC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SWARM‑SYNC](https://github.com/JuanenRac/HYDRA-UMC-SWARM-SYNC)|0.2.4|纳秒级机器人同步的 PTP（精时协议）同步。|
|<img src="icons/repos/HYDRA-UMC-PATH-PLANNER-3D.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑PATH‑PLANNER‑3D](https://github.com/JuanenRac/HYDRA-UMC-PATH-PLANNER-3D)|0.1.8|共享工作空间机器人群的分布式路径优化器。|
|<img src="icons/repos/HYDRA-UMC-JOB-DISPATCHER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑JOB‑DISPATCHER](https://github.com/JuanenRac/HYDRA-UMC-JOB-DISPATCHER)|0.3.4|异构机器人车队的基于优先级的任务调度程序。|
|<img src="icons/repos/HYDRA-UMC-NODE-HEALING.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑NODE‑HEALING](https://github.com/JuanenRac/HYDRA-UMC-NODE-HEALING)|0.2.9|具备透明任务故障转移的高可用性监视器。|

### 🎮 数字孪生与仿真

|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-TWIN.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑TWIN](https://github.com/JuanenRac/HYDRA-UMC-TWIN)|0.2.3|用于无风险机器人测试的高保真物理仿真引擎。|
|<img src="icons/repos/HYDRA-UMC-PHYSICS-REPLICA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑PHYSICS‑REPLICA](https://github.com/JuanenRac/HYDRA-UMC-PHYSICS-REPLICA)|0.1.8|URDF 链的真实世界物理仿真（MuJoCo/PhysX）。|
|<img src="icons/repos/HYDRA-UMC-HIL-BRIDGE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑HIL‑BRIDGE](https://github.com/JuanenRac/HYDRA-UMC-HIL-BRIDGE)|0.2.1|用于真实与虚拟命令同步的硬件在环（Hardware-in-the-loop）接口。|
|<img src="icons/repos/HYDRA-UMC-SYNTHETIC-DATA-GEN.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SYNTHETIC‑DATA‑GEN](https://github.com/JuanenRac/HYDRA-UMC-SYNTHETIC-DATA-GEN)|0.1.9|视觉节点训练数据集的过程生成器。|

### 📊 数据与分析

|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-DATALAKE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DATALAKE](https://github.com/JuanenRac/HYDRA-UMC-DATALAKE)|0.3.0|用于海量工业机器人数据的大数据存储。|
|<img src="icons/repos/HYDRA-UMC-TELEMETRY-COLLECTOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑TELEMETRY‑COLLECTOR](https://github.com/JuanenRac/HYDRA-UMC-TELEMETRY-COLLECTOR)|0.2.6|用于 CAN、WebSocket 和系统日志的高吞吐量摄取器。|
|<img src="icons/repos/HYDRA-UMC-ANOMALY-DETECTOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑ANOMALY‑DETECTOR](https://github.com/JuanenRac/HYDRA-UMC-ANOMALY-DETECTOR)|0.2.9|基于电机振动特征的预测性维护引擎。|
|<img src="icons/repos/HYDRA-UMC-PRODUCTION-REPORTS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑PRODUCTION‑REPORTS](https://github.com/JuanenRac/HYDRA-UMC-PRODUCTION-REPORTS)|0.2.6|用于工业工厂管理的自动化 OEE 和 KPI 生成。|

### 🏭 工业网关

|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-GATEWAY-INDUSTRIAL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑GATEWAY‑INDUSTRIAL](https://github.com/JuanenRac/HYDRA-UMC-GATEWAY-INDUSTRIAL)|0.2.5|适配工厂标准（OPC-UA/MQTT）的工业 4.0 互操作性桥梁。|
|<img src="icons/repos/HYDRA-UMC-OPCUA-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OPCUA‑SERVER](https://github.com/JuanenRac/HYDRA-UMC-OPCUA-SERVER)|0.3.3|将 HydraState 机器人对象映射到标准 OPC-UA 节点。|
|<img src="icons/repos/HYDRA-UMC-MQTT-BROKER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑MQTT‑BROKER](https://github.com/JuanenRac/HYDRA-UMC-MQTT-BROKER)|0.2.6|用于 IoT 集成和外部仪表板的遥测桥接器。|
|<img src="icons/repos/HYDRA-UMC-MTCONNECT-ADAPTER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑MTCONNECT‑ADAPTER](https://github.com/JuanenRac/HYDRA-UMC-MTCONNECT-ADAPTER)|0.2.8|用于机床和机器人健康监测的标准化接口。|

### 🌉 外部自动化桥接

|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-ROS2.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑ROS2](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-ROS2)|0.2.3|双向 ROS 2 协调边界：用于观察的主题、用于检查的服务以及用于单元任务的可取消操作。|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-OPENPNP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑OPENPNP](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-OPENPNP)|0.3.1|适用于 OpenPnP 和机器人辅助上下料的可追溯 PCB 交接协调器。|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-PRINTER3D.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑PRINTER3D](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-PRINTER3D)|0.2.9|围绕原生 3D 打印机软件的安全桥接；首个适配器在不替换固件的情况下验证 Moonraker 的就绪状态。|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-CNC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑CNC](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-CNC)|0.3.3|CNC 单元辅助协调器；控制器轨迹和机器安全性保持原生状态。|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-LASER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑LASER](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-LASER)|0.3.0|激光单元辅助协调器，无法对激光联锁进行布防、发射或越权。|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-DROIDS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑DROIDS](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-DROIDS)|0.2.3|面向足式和人形机器人的协调边界：具名的行走、拾取和放置动作，受共享安全契约约束。|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-AMR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑AMR](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-AMR)|0.2.5|面向 AGV/AMR 车队的协调边界：坐标系转换和指令词汇；路径规划仍由 AMR 自身的导航负责。|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-UAV.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑UAV](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-UAV)|0.2.6|配备相机的无人机（UAV）协调边界：命名的飞行请求词汇加上确定性的心跳/链路丢失故障保护看门狗。|

### 🛠️ 辅助工具

|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑WATCH](https://github.com/JuanenRac/HYDRA-UMC-WATCH)|0.3.9|具备触觉安全警报的可穿戴紧急仪表板。|
|<img src="icons/repos/HYDRA-UMC-TOOL-CLI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑TOOL‑CLI](https://github.com/JuanenRac/HYDRA-UMC-TOOL-CLI)|0.2.5|用于车队自动化、刷机（flashing）和运维的命令行界面。|
|<img src="icons/repos/HYDRA-UMC-DASHBOARD-AI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DASHBOARD‑AI](https://github.com/JuanenRac/HYDRA-UMC-DASHBOARD-AI)|0.2.9|为 Web 仪表板提供自然语言见解的 AI 扩展。|
|<img src="icons/repos/HYDRA-UMC-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER)|0.6.3|用于检测、安装和手动更新每个生态系统项目的跨平台 GUI/CLI 工具。|
|<img src="icons/repos/HYDRA-UMC-OS-REBUILDER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OS‑REBUILDER](https://github.com/JuanenRac/HYDRA-UMC-OS-REBUILDER)|0.4.2|适用于 Windows 和 Linux 的桌面工具：构建可直接烧录的 CM5 镜像，包含生态系统的当前版本和首次启动配置。|
|<img src="icons/repos/HYDRA-UMC-OPS-AGENT.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OPS‑AGENT](https://github.com/JuanenRac/HYDRA-UMC-OPS-AGENT)|0.2.8|维护事件协调器：收集经过脱敏的状态快照并向 AI 服务商请求诊断；绝不自行应用补丁。|
|<img src="icons/repos/HYDRA-UMC-DEVELOPER-NODE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DEVELOPER‑NODE](https://github.com/JuanenRac/HYDRA-UMC-DEVELOPER-NODE)|0.0.9|开发节点：核查事件证据，运行已批准的复现用例，并按修订版本缓存检出。|
|<img src="icons/repos/HYDRA-UMC-DEV-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DEV‑SERVER](https://github.com/JuanenRac/HYDRA-UMC-DEV-SERVER)|0.3.1|可复现的开发主机：由策略管控的配置与清单目录，将发展为隔离的任务运行器；默认没有部署权限。|
|<img src="icons/repos/HYDRA-UMC-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DOCS](https://github.com/JuanenRac/HYDRA-UMC-DOCS)|0.2.0|生态系统的架构、接口、安全基线、能力矩阵和自动生成的项目目录，以及对比工具。|

\---

# 🔧 URTC

<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/URTC_BANNER.svg" alt="URTC Ecosystem Banner" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-STM32-red.svg" alt="Platform">
  <img src="https://img.shields.io/badge/Bus-CAN%20%2F%20CAN--OTA-orange.svg" alt="Bus">
  <img src="https://img.shields.io/badge/Tools-25%2B%20profiles-blueviolet.svg" alt="Tools">
</p>

**URTC (Universal Robot Tool Controller)** 是一个独立的产品，而不是 HYDRA-UMC 的子系统文件夹：它是针对机器人末端执行器的实时固件及一系列桌面/Web 工具，由独立开发、版本控制和维护。配备 URTC 的换刀装置通过 FDCAN 与 HYDRA-UMC 的单元控制器进行协调，但工具自身的实时行为、看门狗和安全状态属于 URTC 自己的权限——单元控制器无法绕过它，且 URTC 的开发、烧录或诊断也不依赖于 HYDRA-UMC。

**更新器：** [URTC-UPDATER](https://github.com/JuanenRac/URTC-UPDATER) 检测、安装并更新该生态系统的仓库；[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) 则对全部六个生态系统这样做。

<!-- progress:urtc -->
`\[███████████▍░░░░░░░░] 57%` — 根据真实数据计算：其 11 个仓库各自在自己的清单中声明的成熟度和验证依据，以及已发布的版本、测试、通过的 CI 和八种语言的文档。100% 的里程碑是一个完全集成并在真实硬件上运行的生态系统。
<!-- /progress:urtc -->

<!-- status:urtc -->
### 🚦 生态系统状态

针对整个生态系统，根据真实数据计算，绝不手写；90 % 以上的仓库达标为绿灯，60 % 以上为黄灯，30 % 以上为橙灯。

| 领域 | 状态 | 进度 | 说明 |
| --- | :---: | --- | --- |
| 软件 | 🟡 | `████████▎░ 82%` | 11 个仓库中有 9 个至少达到可用阶段，依据是各自清单中声明的成熟度。 |
| 测试 | 🟢 | `██████████ 100%` | 11 个仓库中有 11 个有自动化测试。 |
| 持续集成 | 🟢 | `██████████ 100%` | 11 个仓库中有 11 个在主分支上最近一次 CI 运行为绿色。 |
| 已发布版本 | 🟢 | `██████████ 100%` | 11 个仓库中有 11 个至少发布过一个版本。 |
| 文档 | 🟢 | `██████████ 100%` | 11 个仓库中有 11 个提供八种语言的 README。 |
| 仿真 | 🟢 | `██████████ 100%` | 11 个仓库中有 11 个至少在仿真器中验证过。 |
| 真实硬件 | 🔴 | `░░░░░░░░░░ 0%` | 依赖硬件的 9 个仓库中有 0 个在台架或现场验证过；其余从未在真实设备上运行。 |
| 生产 | 🔴 | `▉░░░░░░░░░ 9%` | 11 个仓库中有 1 个已成熟或已投入生产。 |
<!-- /status:urtc -->

## 🏗️ URTC 的工作原理

1. **工具固件**：URTC 专有的 STM32 固件运行 25 种以上的专用工具配置文件（夹爪、分配器、探针、主轴等），每种工具都有其自己的时序、限制和故障行为。
2. **现场更新**：CAN-OTA 通过工具已经在使用的同一条 CAN 总线推送新的固件镜像，并提供全芯片 SWD/JTAG 路径（URTC-FLASHER）作为后备方案，该方案绝不依赖于工具自身固件的存活状态。
3. **实时诊断**：URTC-TESTER 无需完整的车间设置，即可根据其声明的配置文件验证工具的实时 CAN 行为；URTC-WEB-STUDIO 则通过 Web Serial 从浏览器标签页执行相同的操作，无需安装任何软件。
4. **存储与生命周期**：URTC-SMART-RACK 在作业之间存放工具，在交接前预热工具，并针对每个物理工具（而非工具类型）维护生命周期审计追踪（循环次数、故障、最后校准）。
5. **主动 QA**：URTC-VISION-TOOL 本身就是一个工具——一个带有集成热成像和 RGB 相机的工具头，用于在线质量检查，而不是螺栓固定在其他工具上的外部摄像头。
6. **共享基础**：**URTC-COMMON** 将工具头的 CAN 协议作为数据保存，并带有生成的代码和一致性向量；**URTC-DOCS** 包含架构、安全基线和能力矩阵。 **URTC-DEVTOOLS** 将整个家族共享的仓库工具作为一个带版本的集合保存。

## 🛠️ 技术栈

* **固件**：STM32、FDCAN（与单元控制器共享总线）、CAN-OTA、SWD/JTAG 后备。
* **桌面工具**：用于刷机和诊断的跨平台 GUI 客户端（URTC-FLASHER、URTC-TESTER）。
* **浏览器工具**：用于零安装硬件测试的 Web Serial API（URTC-WEB-STUDIO）。
* **生命周期数据**：非易失性的每个工具审计追踪，与 HYDRA-UMC 自身的 F-RAM 完整性方法共享。

## 🔒 安全性

每个工具配置文件都带有其自己的看门狗和故障行为，独立于单元控制器自身的 E-STOP 层——失去其时间预算或 CAN 心搏（heartbeat）的工具会自行进入其声明的安全状态，而无需等待外部命令。URTC-SMART-RACK 的预热受限于其配置文件所声明的每个工具热限制，并在车间用于决定工具是否仍适合使用的同一生命周期追踪中进行审计。

## 📁 URTC 项目目录

|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/URTC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC](https://github.com/JuanenRac/URTC)|0.5.7|面向各类专用工具头的 Universal Robot Tool Controller 固件。|
|<img src="icons/repos/URTC-FLASHER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑FLASHER](https://github.com/JuanenRac/URTC-FLASHER)|0.6.8|用于 CAN-OTA 和全芯片 SWD/JTAG 固件更新的 GUI 工具。|
|<img src="icons/repos/URTC-TESTER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑TESTER](https://github.com/JuanenRac/URTC-TESTER)|0.6.7|用于在 CAN 上实时验证 URTC 工具配置文件的诊断工具。|
|<img src="icons/repos/URTC-WEB-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑WEB‑STUDIO](https://github.com/JuanenRac/URTC-WEB-STUDIO)|0.6.0|用于即时硬件测试和分析的基于浏览器的 Web Serial 工具。|
|<img src="icons/repos/URTC-SMART-RACK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑SMART‑RACK](https://github.com/JuanenRac/URTC-SMART-RACK)|0.3.3|具备自动预热和生命周期审计功能的智能工具存储。|
|<img src="icons/repos/URTC-VISION-TOOL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑VISION‑TOOL](https://github.com/JuanenRac/URTC-VISION-TOOL)|0.2.7|集成热成像和 RGB 相机以实现主动 QA 的工具头。|
|<img src="icons/repos/URTC-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑UPDATER](https://github.com/JuanenRac/URTC-UPDATER)|0.4.0|根据自身的清单检测、安装和更新机器上的 URTC 仓库。|
|<img src="icons/repos/URTC-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑DOCS](https://github.com/JuanenRac/URTC-DOCS)|0.2.5|URTC 的架构、接口、安全基线、能力矩阵、CAN 协议说明和自动生成的项目目录。|
|<img src="icons/repos/URTC-COMMON.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑COMMON](https://github.com/JuanenRac/URTC-COMMON)|0.3.9|以数据形式描述的工具头 CAN 协议：规范、生成的 C、TypeScript 和 Python 代码、一致性向量和传输层。|
|<img src="icons/repos/URTC-GATEWAY.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑GATEWAY](https://github.com/JuanenRac/URTC-GATEWAY)|0.1.6|URTC CAN 总线前的网关：允许的标识符列表、速率限制和会话密钥。|
|<img src="icons/repos/URTC-DEVTOOLS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑DEVTOOLS](https://github.com/JuanenRac/URTC-DEVTOOLS)|0.1.2|URTC 家族共享的仓库工具，作为一个带版本的集合，每个仓库中有一个锁定文件。|

\---

# 🛡️ A.R.M.O.R.

<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/ARMOR_BANNER.svg" alt="A.R.M.O.R. Ecosystem Banner" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Visibility-Public-brightgreen.svg" alt="Public repositories">
  <img src="https://img.shields.io/badge/Platform-ESP32--S3%20%7C%20Jetson-red.svg" alt="Platform">
  <img src="https://img.shields.io/badge/Stack-TypeScript%20%7C%20Kotlin%20%7C%20C%2B%2B-blueviolet.svg" alt="Stack">
</p>

**A.R.M.O.R. (Autonomous Radar \& Multimodal Observation Range)** 是一个独立的公开周界安全与家庭自动化生态系统——除了相同的作者和相同的工程惯例（版本化清单、共享消息契约、八语言接口）外，与 HYDRA-UMC 或 URTC 无关。其现场节点监视物业的周界以及太阳能/电气设施；其中央服务器和客户端允许操作员查看其报告的内容并采取行动。以下版本和成熟度说明直接来自各个仓库自身的清单和能力矩阵，这与 HYDRA-UMC 仪表板已经使用的诚实原则完全一致。

**更新器：** [ARMOR-UPDATER](https://github.com/JuanenRac/ARMOR-UPDATER) 检测、安装并更新该生态系统的仓库；[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) 则对全部六个生态系统这样做。

<!-- progress:armor -->
`\[█████████████▊░░░░░░] 69%` — 根据真实数据计算：其 21 个仓库各自在自己的清单中声明的成熟度和验证依据，以及已发布的版本、测试、通过的 CI 和八种语言的文档。100% 的里程碑是一个完全集成并在真实硬件上运行的生态系统。
<!-- /progress:armor -->

<!-- status:armor -->
### 🚦 生态系统状态

针对整个生态系统，根据真实数据计算，绝不手写；90 % 以上的仓库达标为绿灯，60 % 以上为黄灯，30 % 以上为橙灯。

| 领域 | 状态 | 进度 | 说明 |
| --- | :---: | --- | --- |
| 软件 | 🟢 | `█████████░ 90%` | 21 个仓库中有 19 个至少达到可用阶段，依据是各自清单中声明的成熟度。 |
| 测试 | 🟢 | `██████████ 100%` | 21 个仓库中有 21 个有自动化测试。 |
| 持续集成 | 🟢 | `██████████ 100%` | 21 个仓库中有 21 个在主分支上最近一次 CI 运行为绿色。 |
| 已发布版本 | 🟢 | `██████████ 100%` | 21 个仓库中有 21 个至少发布过一个版本。 |
| 文档 | 🟢 | `██████████ 100%` | 21 个仓库中有 21 个提供八种语言的 README。 |
| 仿真 | 🟢 | `██████████ 100%` | 21 个仓库中有 21 个至少在仿真器中验证过。 |
| 真实硬件 | 🟠 | `███▌░░░░░░ 35%` | 依赖硬件的 17 个仓库中有 6 个在台架或现场验证过；其余从未在真实设备上运行。 |
| 生产 | 🟠 | `█████▊░░░░ 57%` | 21 个仓库中有 12 个已成熟或已投入生产。 |
<!-- /status:armor -->

## 🏗️ A.R.M.O.R. 是如何构建的

1. **共享契约**：**ARMOR-COMMON** 拥有消息含义——JSON Schema、Python 验证器以及所有其他仓库消费且从不重新定义的生成的 TypeScript/Kotlin 类型。
2. **现场节点**：用于雷达/存在感测的 ESP32-S3 固件（**ARMOR-NODE-RADAR**）、太阳能逆变器和电池监控（**ARMOR-NODE-SOLAR**）、带开关控制的电量计量（**ARMOR-NODE-ELECTRICAL**）以及房屋的报警面板（**ARMOR-NODE-ALARM**）；Python 代理（**ARMOR-NETWORK**）从已连接的机器上监视房屋自身的局域网和互联网连通性。
3. **中央协调器**：**ARMOR-SERVER** 保存状态、用户、警报、自动化和相机证据；**ARMOR-SERVER-AI** 和 **ARMOR-VOICE-AI** 添加了可解释的视觉策略和离线语音意图，这些意图绝不会自行触发任何动作。
4. **操作员客户端**：**ARMOR-STUDIO**（Web 端）和 **ARMOR-ANDROID-CONTROL**（移动端）、**ARMOR-IOS-CONTROL**（iPhone）和极简手表 **ARMOR-WATCH** 是中央服务器的客户端，绝不直接连接现场网络。**ARMOR-NODE-HMI** 是墙上的触摸屏面板（Guition JC1060P470C (ESP32-P4)），显示系统状态、布防、撤防和确认，并将成为语音助理的驻留地。**ARMOR-NODE-SOLAR-HMI** 是第二块壁挂屏幕（7 英寸 ESP32-P4 开发板），用于按服务器掌握的情况显示电池和逆变器：它可在真实电路板上运行，并从服务器读取数据。
5. **部署与测试**：**ARMOR-DEVOPS** 部署整个服务图；**ARMOR-SIMULATOR** 在没有真实硬件的情况下重放场景和可重复的故障；**ARMOR-HARDWARE** 承载外壳设计及其台架验收矩阵。
6. **生态系统运维**：**ARMOR-UPDATER** 在机器上发现、安装和更新每个 A.R.M.O.R. 仓库，采用与 HYDRA-UMC-UPDATER 相同的通过验证实现原子化的设计；**ARMOR-DOCS** 是规范的架构文档和能力矩阵。**ARMOR-STUDIO** 还可以使用生态系统发布密钥签名的软件包更新中央机器上的服务，在安装前检查每个签名。

## 🔒 诚实与安全

A.R.M.O.R. 遵循 HYDRA-UMC 自身仪表板已经应用的相同规则：一项声明只有经过验证才是真实的，每个仓库都明确说明了哪些内容已经在真实硬件上运行过，哪些还没有。目前，该生态系统中的任何组件都不控制市电（mains electricity）或物理访问；现场节点负责观察和报告，任何未来的开关控制能力在启用之前都经过了设计和审查。

## 📁 A.R.M.O.R. 项目目录

### 🧱 平台基础与契约
|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/ARMOR-COMMON.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑COMMON](https://github.com/JuanenRac/ARMOR-COMMON)|0.8.3.1|消息契约、验证器、一致性向量、生成的类型、OpenAPI、共享启动器。|
|<img src="icons/repos/ARMOR-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑DOCS](https://github.com/JuanenRac/ARMOR-DOCS)|0.8.3.3|规范文档和能力矩阵。|
|<img src="icons/repos/ARMOR-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑UPDATER](https://github.com/JuanenRac/ARMOR-UPDATER)|0.3.0|检测、安装和更新生态系统自身的仓库（通过验证实现原子化，无需 GITHUB\_TOKEN）。|
|<img src="icons/repos/ARMOR-DEVOPS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑DEVOPS](https://github.com/JuanenRac/ARMOR-DEVOPS)|0.8.0.6|Compose 拓扑、测试台安装程序、备份与恢复、TLS 配置、自有 MQTT 代理、观测和语音服务以及管理代理。|
|<img src="icons/repos/ARMOR-SIMULATOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑SIMULATOR](https://github.com/JuanenRac/ARMOR-SIMULATOR)|0.4.3|场景和可重复故障。|

### 📡 现场节点
|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/ARMOR-NODE-RADAR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑RADAR](https://github.com/JuanenRac/ARMOR-NODE-RADAR)|0.8.2.3|ESP32-S3 现场节点固件：支持 LD2450、LD2461 和人体存在传感器的解码，可从 GitHub 更新，并提供实时地图。|
|<img src="icons/repos/ARMOR-NODE-SOLAR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑SOLAR](https://github.com/JuanenRac/ARMOR-NODE-SOLAR)|0.8.1.7|太阳能网关节点：ESP32-S3 固件、面板，以及 Voltronic / MPP Solar 逆变器和 Pylontech、ANT-BMS 电池的协议。|
|<img src="icons/repos/ARMOR-NODE-ELECTRICAL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑ELECTRICAL](https://github.com/JuanenRac/ARMOR-NODE-ELECTRICAL)|0.6.9|电气节点：通过一条串行线路读取 PZEM 电表的固件、网页面板和 MQTT、电表数据帧以及开合操作规则。|
|<img src="icons/repos/ARMOR-NODE-ALARM.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑ALARM](https://github.com/JuanenRac/ARMOR-NODE-ALARM)|0.6.8|报警节点与面板：有线防区、警笛、Zigbee 设备，以及布防、延时、报警和 PIN 规则；服务器离线时仍继续守护。|
|<img src="icons/repos/ARMOR-NODE-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑HMI](https://github.com/JuanenRac/ARMOR-NODE-HMI)|0.6.3|适用于 Guition JC1060P470C (ESP32-P4) 的触摸面板：在壁挂屏幕上显示系统状态，布防、撤防、确认，以及按键通话语音。|
|<img src="icons/repos/ARMOR-NODE-SOLAR-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑SOLAR‑HMI](https://github.com/JuanenRac/ARMOR-NODE-SOLAR-HMI)|0.3.6|太阳能触摸屏：在基于 ESP32-P4 的 7 英寸壁挂屏上显示电池和逆变器。可在真实电路板上运行，包括网络更新和语音。|
|<img src="icons/repos/ARMOR-HARDWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑HARDWARE](https://github.com/JuanenRac/ARMOR-HARDWARE)|0.3.3|外壳设计（雷达角落外壳；太阳能、电气和报警节点的勾选框）以及台架验收矩阵。|

### 🧠 核心服务
|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/ARMOR-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑SERVER](https://github.com/JuanenRac/ARMOR-SERVER)|0.8.4.7|中央服务器：持久化状态、用户、事件、报警、设备、自动化、摄像头、已签名的节点更新、通知和远程访问。|
|<img src="icons/repos/ARMOR-SERVER-AI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑SERVER‑AI](https://github.com/JuanenRac/ARMOR-SERVER-AI)|0.3.9|运动监视服务、视觉配置文件选择、可解释的融合策略、引擎注册表。|
|<img src="icons/repos/ARMOR-VISION.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑VISION](https://github.com/JuanenRac/ARMOR-VISION)|0.2.2|相机区域、遮罩和检测规则（徘徊、每次访问一个事件）；暂无检测器模型。|
|<img src="icons/repos/ARMOR-VOICE-AI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑VOICE‑AI](https://github.com/JuanenRac/ARMOR-VOICE-AI)|0.4.3|离线语音服务：八种语言的十五条命令、壁挂面板的语音交互、通过签名令牌确认的布防和撤防。|
|<img src="icons/repos/ARMOR-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NETWORK](https://github.com/JuanenRac/ARMOR-NETWORK)|0.2.2|本地网络监控：网络中的设备、互联网状态以及发生的变化；只观察，不干预。|

### 💠 操作员客户端
|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/ARMOR-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO)|0.8.4.8|运维控制台：报警、设备、自动化、历史记录、PTZ、雷达地图、太阳能和电气菜单、节点更新以及 2D/3D 设计器。|
|<img src="icons/repos/ARMOR-ANDROID-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑ANDROID‑CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL)|0.8.2.1|Android 操作端：布防与撤防、报警、设备、实时雷达、太阳能、历史记录、通知、语音助手以及节点配置器。|
|<img src="icons/repos/ARMOR-IOS-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑IOS‑CONTROL](https://github.com/JuanenRac/ARMOR-IOS-CONTROL)|0.1.6|iPhone 操作员客户端：状态、布防、告警、报警面板、摄像头和助理，提供八种语言。|
|<img src="icons/repos/ARMOR-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑WATCH](https://github.com/JuanenRac/ARMOR-WATCH)|0.0.7|极简手表客户端：显示手机发来的告警通知，一次点按即可确认告警；手表上不保存会话，也不保存密钥。|

\---

# ⚡ EH3D FABRICATION SUITE

<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/EH3D_BANNER.svg" alt="EH3D Fabrication Suite Banner" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Desktop%20%7C%20Embedded-blue.svg" alt="Platform">
  <img src="https://img.shields.io/badge/Stack-C%2B%2B%20%7C%20Python%20%7C%20Qt-orange.svg" alt="Stack">
  <img src="https://img.shields.io/badge/Hardware-HYDRA--UMC%20%7C%20Bungard%20%7C%20ESP32-green.svg" alt="Hardware">
</p>

**EH3D Fabrication Suite** 是一个专门的、多仓库的软件生态系统，专为印制电路板（PCB）快速原型制作、CAM 刀具路径准备、计算机视觉检查、贴片机（PnP）管理以及多机 CNC/激光控制而定制。它提供与 **HYDRA-UMC** 硬件节点（STM32H7 + Jetson Orin NX + Hailo NPU）的原生互操作性，同时拥有一支车间机械车队，包括工业铣削系统（通过 ESP32-S3 RS-232 网关连接的 Bungard CCD）、CNC 雕刻机（JuanenCNC）和二极管激光雕刻机（JuanenLaser）。

**更新器：** [EH3D-UPDATER](https://github.com/JuanenRac/EH3D-UPDATER) 检测、安装并更新该生态系统的仓库；[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) 则对全部六个生态系统这样做。

<!-- progress:eh3d -->
`\[██████████░░░░░░░░░░] 50%` — 根据真实数据计算：其 43 个仓库各自在自己的清单中声明的成熟度和验证依据，以及已发布的版本、测试、通过的 CI 和八种语言的文档。100% 的里程碑是一个完全集成并在真实硬件上运行的生态系统。
<!-- /progress:eh3d -->

<!-- status:eh3d -->
### 🚦 生态系统状态

针对整个生态系统，根据真实数据计算，绝不手写；90 % 以上的仓库达标为绿灯，60 % 以上为黄灯，30 % 以上为橙灯。

| 领域 | 状态 | 进度 | 说明 |
| --- | :---: | --- | --- |
| 软件 | 🟠 | `█████▎░░░░ 53%` | 43 个仓库中有 23 个至少达到可用阶段，依据是各自清单中声明的成熟度。 |
| 测试 | 🟢 | `█████████▏ 91%` | 43 个仓库中有 39 个有自动化测试。 |
| 持续集成 | 🟢 | `██████████ 100%` | 43 个仓库中有 43 个在主分支上最近一次 CI 运行为绿色。 |
| 已发布版本 | 🟢 | `██████████ 100%` | 43 个仓库中有 43 个至少发布过一个版本。 |
| 文档 | 🟢 | `██████████ 100%` | 43 个仓库中有 43 个提供八种语言的 README。 |
| 仿真 | 🟡 | `███████▉░░ 79%` | 43 个仓库中有 34 个至少在仿真器中验证过。 |
| 真实硬件 | 🔴 | `░░░░░░░░░░ 0%` | 依赖硬件的 17 个仓库中有 0 个在台架或现场验证过；其余从未在真实设备上运行。 |
| 生产 | 🔴 | `░░░░░░░░░░ 0%` | 43 个仓库中有 0 个已成熟或已投入生产。 |
<!-- /status:eh3d -->

## 🏗️ EH3D Fabrication Suite 的工作原理

1. **中央管理**：**EH3D-SUITE-LAUNCHER** 通过清单找到套件的程序并启动它们，管理统一的 `.eh3dproj` 项目文件；网络上机器（HYDRA-UMC 和 ESP32 网关）的发现以及更新的统筹在计划中。
2. **CAM 处理管道**：专用的 CAD/CAM 工具处理各个制造阶段：

   * **EH3D-ISOCAM**：对 Gerber 层铜箔做隔离，使用精确偏移和多道走刀；铜区去除和 Voronoi 策略在计划中。
   * **EH3D-DRILLPRO**：Excellon/NC 钻孔处理、钻头表和深孔钻孔循环。
   * **EH3D-ROUTEPRO**：板边铣削、夹持凸耳（tab）创建和斜坡切入（ramping entry）策略。
   * **EH3D-BUNGARD-GUI**：Bungard CCD 机器的现代界面：启动器，以及显示作业平面图和等轴测图的查看器。
   * **EH3D-PHOENIX-LASER**：用于激光切割的光栅抖动（dithering）算法和矢量功率调制。
   * **EH3D-STENCILCAM**：用于 SMD 焊膏钢网生成的阻焊膏掩模（pastemask）处理。
3. **执行与实时控制**：**EH3D-PHOENIX-CNC** 在一个窗口中驱动机器（点动、置零、G 代码运行、路径显示；目前针对模拟机器），是机器控制程序的基础，并与通过机器节点规划和运行钻孔与铣削任务的 **EH3D-SERVER**、用于地形 Z 探测的 **EH3D-AUTOLEVEL** 以及用于手持置零（G54/G55）和慢动微调（jogging）的 **EH3D-NODE-HMI-GUI** 集成。
4. **边缘 AI 与检测**：**EH3D-VISION-STUDIO** 利用 HYDRA-UMC 的 Hailo NPU 执行实时相机对准、自动基准点（fiducial）检测和工具磨损检测。
5. **组装与辅助数据**：**EH3D-PHOENIX-PNP** 管理质心贴片（Pick \& Place）坐标和供料器（feeder），而 **EH3D-TOOL-MANAGER** 在所有 CAM 模块中维护统一的刀具库（tool crib）数据库。**EH3D-NODE-PNP-FEEDER** 驱动机器的料带供料器，**EH3D-NODE-PNP-HEAD** 控制其贴装头的吸嘴、真空和 Z 轴（两者均处于脚手架阶段，仅在模拟器中试过）。
6. **3D打印**：**EH3D-PHOENIX-3DP** 负责准备3D打印：读取STL、OBJ和3MF模型，以拒绝不安全温度的限制将其切片为G-code，并把任务发送到Moonraker和OctoPrint打印机，或通过 **EH3D-SERVER** 发送；目前仅在模拟器上试过。

## 📁 EH3D Fabrication Suite 项目目录

### 💠 核心控制与操作员客户端
|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-SUITE-LAUNCHER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑SUITE‑LAUNCHER](https://github.com/JuanenRac/EH3D-SUITE-LAUNCHER)|0.1.6|通过清单找到套件的程序并启动它们，保存最近的项目以及带各文件 SHA-256 的项目文件（.eh3dproj）；窗口和网络上机器的发现在计划中。|
|<img src="icons/repos/EH3D-COMMON.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑COMMON](https://github.com/JuanenRac/EH3D-COMMON)|0.5.4|共享数据模型：带完整性校验的 .eh3dproj 项目容器、机器遥测类型，以及每个 ESP32 节点复用的固件基础。|
|<img src="icons/repos/EH3D-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DOCS](https://github.com/JuanenRac/EH3D-DOCS)|0.2.1|生态系统文档、组装指南、网关技术规范和集成手册。|
|<img src="icons/repos/EH3D-SPEC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑SPEC](https://github.com/JuanenRac/EH3D-SPEC)|1.1.0|`.eh3d` 项目文件规范 1.0：用一个文件保存整个项目，每个程序一个分支，附带 JSON Schema、一致性测试向量和校验器。|
|<img src="icons/repos/EH3D-CORE-LIBS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑CORE‑LIBS](https://github.com/JuanenRac/EH3D-CORE-LIBS)|0.2.3|用 Rust 编写的 Gerber RS-274X、Excellon 钻孔文件和 G 代码（GRBL、Marlin 与 PlanetCNC 方言）读取器，可容忍损坏的文件。|
|<img src="icons/repos/EH3D-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑UPDATER](https://github.com/JuanenRac/EH3D-UPDATER)|0.1.5|检测、安装和更新生态系统自身的仓库（通过验证实现原子化，无需 GITHUB\_TOKEN）。|
|<img src="icons/repos/EH3D-HYDRA-BRIDGE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑HYDRA‑BRIDGE](https://github.com/JuanenRac/EH3D-HYDRA-BRIDGE)|0.0.6|EH3D 与 HYDRA-UMC 两个生态系统之间的适配器(规划中,尚无代码)。|
|<img src="icons/repos/EH3D-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑SERVER](https://github.com/JuanenRac/EH3D-SERVER)|0.4.6|带有 REST 和 websocket 接口的 Rust 服务器：管理用户、机器和作业，使用 DRILLPRO 和 ROUTEPRO 的库规划钻孔和铣削作业，每台机器同一时间只运行一个作业。|
|<img src="icons/repos/EH3D-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑STUDIO](https://github.com/JuanenRac/EH3D-STUDIO)|0.3.7|EH3D-SERVER 的 Rust Web 客户端。|

### 💠 钻孔／铣边／铣削项目：
|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-DRILLPRO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DRILLPRO](https://github.com/JuanenRac/EH3D-DRILLPRO)|0.3.5|用 Rust 重新实现 Bungard CCD 机器经典 DOS 软件的钻孔流程：八种语言的文本模式界面，可用模拟器或真实机器。|
|<img src="icons/repos/EH3D-ROUTEPRO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑ROUTEPRO](https://github.com/JuanenRac/EH3D-ROUTEPRO)|0.3.2|用 Rust 重新实现 Bungard CCD 机器经典 DOS 软件的铣削流程，输入为 HP-GL 绘图文件：八种语言的文本模式界面，可用模拟器或真实机器。|
|<img src="icons/repos/EH3D-BUNGARD-GUI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑BUNGARD‑GUI](https://github.com/JuanenRac/EH3D-BUNGARD-GUI)|0.4.8|Bungard CCD 机器的现代界面：经典钻孔和铣削程序的启动器，以及显示工作台上作业的查看器。|
|<img src="icons/repos/EH3D-PHOENIX-CNC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑CNC](https://github.com/JuanenRac/EH3D-PHOENIX-CNC)|0.3.7|EH3D 机器控制程序的共享基础：一个驱动模拟机器的窗口，支持点动、置零、G 代码运行和路径显示，提供八种语言。|
|<img src="icons/repos/EH3D-TOOL-MANAGER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑TOOL‑MANAGER](https://github.com/JuanenRac/EH3D-TOOL-MANAGER)|0.1.9|跨所有 EH3D CAM 工具跟踪磨损小时数、切削预设和进给速率的共享刀具库数据库。|

### 💠 激光项目：
|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-PHOENIX-LASER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑LASER](https://github.com/JuanenRac/EH3D-PHOENIX-LASER)|0.2.8|用于图像抖动、光栅/矢量转换和动态 PWM 功率控制的激光 CAM 应用。|

### 💠 CAM 项目：
|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-ISOCAM.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑ISOCAM](https://github.com/JuanenRac/EH3D-ISOCAM)|0.3.1|Gerber 层铜箔的隔离铣削：铜箔的精确偏移、多道走刀、检查刀具切不到的窄缝并输出 G 代码；窗口、铜区去除和 Voronoi 策略在计划中。|
|<img src="icons/repos/EH3D-CAM-DEBUGGER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑CAM‑DEBUGGER](https://github.com/JuanenRac/EH3D-CAM-DEBUGGER)|0.1.9|在 G 代码程序到达机器之前进行检查：按机器加速度计算时间，并对快速进入材料、超出工作台、主轴停转时切削和刀头经过夹具给出警报；3D 模拟在计划中。|

### 💠 Gerber 项目：
|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-GERBERVIEWER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑GERBERVIEWER](https://github.com/JuanenRac/EH3D-GERBERVIEWER)|0.2.0|用于 Gerber 图层对齐和快速可视化的轻量级 CAM 检查工具。|

### 💠 贴片（Pick&Place）项目：
|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-STENCILCAM.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑STENCILCAM](https://github.com/JuanenRac/EH3D-STENCILCAM)|0.2.5|生成用于激光和绘图仪 SMD 钢网制造的切割刀具路径的阻焊膏掩模转换实用程序。|
|<img src="icons/repos/EH3D-PHOENIX-PNP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑PNP](https://github.com/JuanenRac/EH3D-PHOENIX-PNP)|0.2.8|贴片装配：KiCad 和 CSV 位置文件、供料器，以及一到六个吸嘴贴装头的贴装顺序；摄像头和机器控制在计划中。|

### 💠 节点项目：
|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-NODE-BUNGARD.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑BUNGARD](https://github.com/JuanenRac/EH3D-NODE-BUNGARD)|0.2.0|用于 Bungard CCD 机器机箱的 ESP32-S3 节点：通过以太网或 Wi-Fi 访问其控制单元的 RS-232，机器的指示灯和主轴驱动器在同一块板上。|
|<img src="icons/repos/EH3D-NODE-BUNGARD-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑BUNGARD‑HMI](https://github.com/JuanenRac/EH3D-NODE-BUNGARD-HMI)|0.2.5|基于 ESP32-P4 的 10.1 英寸触摸屏，用于控制 Bungard CCD 机器：桌面程序的各个界面、八种语言的语音提示与语音指令，以及不经过屏幕的硬件急停。|
|<img src="icons/repos/EH3D-NODE-BUNGARD-AUX.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑BUNGARD‑AUX](https://github.com/JuanenRac/EH3D-NODE-BUNGARD-AUX)|0.1.8|用于 Bungard CCD 机器钻头的 ESP32-S3 节点：其摄像头（OV2640 或 OV5640）的视频以 IP 摄像头形式（RTSP 和 ONVIF）提供，用激光测量工作台高度，测量主轴转速和温度，并带有保护输出。|
|<img src="icons/repos/EH3D-NODE-HMI-GUI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑HMI‑GUI](https://github.com/JuanenRac/EH3D-NODE-HMI-GUI)|0.2.4|通用的 ESP32-P4/ESP32-C6 10 英寸触摸屏／移动手动控制器，支持实时点动、归零设置（G54/G55）和急停。|
|<img src="icons/repos/EH3D-NODE-PNP-FEEDER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑PNP‑FEEDER](https://github.com/JuanenRac/EH3D-NODE-PNP-FEEDER)|0.0.8|贴片机料带供料器的 ESP32-S3 节点：通过带帧的 RS-485 总线驱动最多 32 个智能供料器组成的链路，检测料穴、张力和卡料，并向 EH3D-SERVER 报告（主机测试的核心和模拟器；固件尚未编写，未连接任何硬件）。|
|<img src="icons/repos/EH3D-NODE-PNP-HEAD.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑PNP‑HEAD](https://github.com/JuanenRac/EH3D-NODE-PNP-HEAD)|0.0.8|贴片机吸嘴头的 ESP32-S3 节点：Z 轴和旋转轴、带压力检测的真空泵和阀门、吹气、照明和安全联锁，并向 EH3D-SERVER 报告（主机测试的核心和模拟器；固件尚未编写，未连接任何硬件）。|

### 💠 PHOENIX 项目：
|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-PHOENIX-PCB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑PCB](https://github.com/JuanenRac/EH3D-PHOENIX-PCB)|0.3.5|EDA 环境：原理图捕获、PCB 布局、验证工具、电路仿真，以及面向开关电源（SMPS）和射频的专用模块。|
|<img src="icons/repos/EH3D-PHOENIX-CAD.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑CAD](https://github.com/JuanenRac/EH3D-PHOENIX-CAD)|0.2.6|专注于外壳、机箱和散热器设计的参数化机械 CAD。|
|<img src="icons/repos/EH3D-PHOENIX-3DP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑3DP](https://github.com/JuanenRac/EH3D-PHOENIX-3DP)|0.2.2|准备3D打印：读取STL、OBJ和3MF模型，内置120个打印机配置文件，切片为带安全温度限制的G-code，并与Moonraker、OctoPrint及EH3D-SERVER通信（仅在模拟器上试过）。|
|<img src="icons/repos/EH3D-DESIGN-VERIFIER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DESIGN‑VERIFIER](https://github.com/JuanenRac/EH3D-DESIGN-VERIFIER)|0.1.1|用于交叉验证和设计质量控制的综合工程验证器。|
|<img src="icons/repos/EH3D-VALIDATION-LAB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑VALIDATION‑LAB](https://github.com/JuanenRac/EH3D-VALIDATION-LAB)|0.1.0|负责管理参考用例和系统回归测试的测试环境。|
|<img src="icons/repos/EH3D-DESIGN-HISTORY.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DESIGN‑HISTORY](https://github.com/JuanenRac/EH3D-DESIGN-HISTORY)|0.1.0|保存设计语义历史和逻辑演进的版本控制系统。|
|<img src="icons/repos/EH3D-PROJECT-PASSPORT.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PROJECT‑PASSPORT](https://github.com/JuanenRac/EH3D-PROJECT-PASSPORT)|0.1.1|生成可存档、可复现的技术护照，用于项目的完整审计。|
|<img src="icons/repos/EH3D-COMPONENT-INTELLIGENCE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑COMPONENT‑INTELLIGENCE](https://github.com/JuanenRac/EH3D-COMPONENT-INTELLIGENCE)|0.0.9|富含电子元器件元数据的高级技术数据库。|
|<img src="icons/repos/EH3D-MANUFACTURING-PROFILE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑MANUFACTURING‑PROFILE](https://github.com/JuanenRac/EH3D-MANUFACTURING-PROFILE)|0.1.0|管理各工厂机器能力和供应商技术限制的配置文件管理器。|
|<img src="icons/repos/EH3D-THERMAL-LAB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑THERMAL‑LAB](https://github.com/JuanenRac/EH3D-THERMAL-LAB)|0.0.8|与实体设计直接耦合的渐进式热仿真实验室。|
|<img src="icons/repos/EH3D-LAB-BRIDGE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑LAB‑BRIDGE](https://github.com/JuanenRac/EH3D-LAB-BRIDGE)|0.1.0|在仿真数据与实际实验室测量之间直接建立桥梁的关联模块。|
|<img src="icons/repos/EH3D-DESIGN-EXPLORER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DESIGN‑EXPLORER](https://github.com/JuanenRac/EH3D-DESIGN-EXPLORER)|0.1.1|用于比较和分析设计备选方案或分支的探索环境。|

### 💠 ANDROID/IOS 项目：
|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-ANDROID-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑ANDROID‑CONTROL](https://github.com/JuanenRac/EH3D-ANDROID-CONTROL)|0.3.4|EH3D-SERVER 的 Android 应用客户端。|
|<img src="icons/repos/EH3D-IOS-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑IOS‑CONTROL](https://github.com/JuanenRac/EH3D-IOS-CONTROL)|0.3.3|EH3D-SERVER 的 iOS 应用客户端。|
|<img src="icons/repos/EH3D-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑WATCH](https://github.com/JuanenRac/EH3D-WATCH)|0.0.4|手表客户端：显示机器状态，只请求暂停其任务，从不执行紧急停止；仅在模拟器上试过。|

### 🛠️ 辅助工具
|仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|描⁠述⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-VISION-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑VISION‑STUDIO](https://github.com/JuanenRac/EH3D-VISION-STUDIO)|0.2.4|在图像中找到圆形基准点，把像素转换为毫米，校正镜头畸变并计算电路板的旋转和平移；实时摄像头、神经网络和窗口在计划中。|
|<img src="icons/repos/EH3D-AUTOLEVEL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑AUTOLEVEL](https://github.com/JuanenRac/EH3D-AUTOLEVEL)|0.2.4|地形高度网格处理器（Z 探测）和用于表面补偿的 G代码插值。|


---

# 📻 SYNWAVE

<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/SYNWAVE_BANNER.svg" alt="SYNWAVE Ecosystem Banner" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-FPGA%20%7C%20ESP32--P4%20%7C%20Linux-D90429.svg" alt="Platform">
  <img src="https://img.shields.io/badge/Stack-C%2B%2B%20%7C%20Rust%20%7C%20TypeScript-8F98A3.svg" alt="Stack">
  <img src="https://img.shields.io/badge/Status-Scaffolding-lightgrey.svg" alt="Status">
</p>

**SYNWAVE** 是一个数字 FM 与 DAB 发射机和激励器项目：服务器、Web Studio、本地面板、手机与手表客户端、信号链、FPGA、射频及周边硬件。频率和功率是设计目标，不是实测结果。

**更新器:**[SYNWAVE-UPDATER](https://github.com/JuanenRac/SYNWAVE-UPDATER)(早期版本)负责发现、安装和更新该生态系统的仓库,[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) 把工作交给它。并非所有仓库都已发布版本;对于尚未发布版本的仓库,它在默认通道上没有可安装的内容。

<!-- progress:synwave -->
`\[█████████░░░░░░░░░░░] 45%` — 根据真实数据计算：其 27 个仓库各自在自己的清单中声明的成熟度和验证依据，以及已发布的版本、测试、通过的 CI 和八种语言的文档。100% 的里程碑是一个完全集成并在真实硬件上运行的生态系统。
<!-- /progress:synwave -->

<!-- status:synwave -->
### 🚦 生态系统状态

针对整个生态系统，根据真实数据计算，绝不手写；90 % 以上的仓库达标为绿灯，60 % 以上为黄灯，30 % 以上为橙灯。

| 领域 | 状态 | 进度 | 说明 |
| --- | :---: | --- | --- |
| 软件 | 🟠 | `████▊░░░░░ 48%` | 27 个仓库中有 13 个至少达到可用阶段，依据是各自清单中声明的成熟度。 |
| 测试 | 🟡 | `███████▊░░ 78%` | 27 个仓库中有 21 个有自动化测试。 |
| 持续集成 | 🟢 | `██████████ 100%` | 27 个仓库中有 27 个在主分支上最近一次 CI 运行为绿色。 |
| 已发布版本 | 🟢 | `█████████▎ 93%` | 27 个仓库中有 25 个至少发布过一个版本。 |
| 文档 | 🟢 | `██████████ 100%` | 27 个仓库中有 27 个提供八种语言的 README。 |
| 仿真 | 🟡 | `████████▏░ 81%` | 27 个仓库中有 22 个至少在仿真器中验证过。 |
| 真实硬件 | 🔴 | `█▍░░░░░░░░ 14%` | 依赖硬件的 7 个仓库中有 1 个在台架或现场验证过；其余从未在真实设备上运行。 |
| 生产 | 🔴 | `░░░░░░░░░░ 0%` | 27 个仓库中有 0 个已成熟或已投入生产。 |
<!-- /status:synwave -->

> [!IMPORTANT]
> **早期开发阶段。** 软件在没有硬件的情况下开发和测试。默认不发射任何信号，也没有在真实硬件上运行过。

## 🏗️ SYNWAVE 的构成

- **服务器与客户端**：SYNWAVE-SERVER（TypeScript）向 Web Studio、应用和 SDK 提供 HTTP、WebSocket 和 MQTT。
- **信号链**：媒体接入、编码、复用和编排，之后进入 FPGA 级以及带发射许可的射频控制。
- **硬件**：载板、功放级、电源和控制器固件仍在设计中，并非已完成的设计。
- **无硬件时**：设备以仿真方式运行。

## 📁 SYNWAVE 项目目录

### 平台与客户端
| 仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 说⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-CORE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑CORE](https://github.com/JuanenRac/SYNWAVE-CORE) | 0.0.8 | SYNWAVE 的共享模型：其他仓库所依赖的契约和定义。 |
| <img src="icons/repos/SYNWAVE-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑DOCS](https://github.com/JuanenRac/SYNWAVE-DOCS) | 0.0.9 | SYNWAVE 的公开文档，以及绘制品牌图形并生成所有仓库 README 的工具。 |
| <img src="icons/repos/SYNWAVE-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑SERVER](https://github.com/JuanenRac/SYNWAVE-SERVER) | 0.1.7 | SYNWAVE 的服务器：客户端获取 API、状态和编排功能的唯一入口。 |
| <img src="icons/repos/SYNWAVE-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑STUDIO](https://github.com/JuanenRac/SYNWAVE-STUDIO) | 0.1.7 | 用于在电脑上配置和操作 SYNWAVE 的 Web 应用。 |
| <img src="icons/repos/SYNWAVE-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑HMI](https://github.com/JuanenRac/SYNWAVE-HMI) | 0.1.1 | 设备的本地控制台，运行在 ESP32-P4 触摸屏上。 |
| <img src="icons/repos/SYNWAVE-HMI-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑HMI‑NETWORK](https://github.com/JuanenRac/SYNWAVE-HMI-NETWORK) | 0.0.1* | 本地屏幕的网络版本，运行在带以太网的 ESP32-P4 触摸屏上。 |
| <img src="icons/repos/SYNWAVE-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑ANDROID](https://github.com/JuanenRac/SYNWAVE-ANDROID) | 0.0.7 | 用手机或平板监控和控制 SYNWAVE 的 Android 应用。 |
| <img src="icons/repos/SYNWAVE-IOS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑IOS](https://github.com/JuanenRac/SYNWAVE-IOS) | 0.0.1* | 用于监控和操作 SYNWAVE 的 iPhone 应用；尚未在设备上试用。 |
| <img src="icons/repos/SYNWAVE-WATCH-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑WATCH‑ANDROID](https://github.com/JuanenRac/SYNWAVE-WATCH-ANDROID) | 0.0.3 | 在手腕上查看警报和简要状态的 Wear OS 应用。 |

### 信号与控制链
| 仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 说⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-MEDIA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑MEDIA](https://github.com/JuanenRac/SYNWAVE-MEDIA) | 0.0.5 | 媒体接入：编码之前的信号源、缓冲、重采样和元数据。 |
| <img src="icons/repos/SYNWAVE-ENCODER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑ENCODER](https://github.com/JuanenRac/SYNWAVE-ENCODER) | 0.0.9 | SYNWAVE 项目自主开发的编码引擎。 |
| <img src="icons/repos/SYNWAVE-MUX.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑MUX](https://github.com/JuanenRac/SYNWAVE-MUX) | 0.1.2 | 按广播标准进行复用，面向 FM 和 DAB。 |
| <img src="icons/repos/SYNWAVE-BROADCAST.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑BROADCAST](https://github.com/JuanenRac/SYNWAVE-BROADCAST) | 0.0.5 | 播出业务的排期与协调：配置档、连续性和故障切换。 |
| <img src="icons/repos/SYNWAVE-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑CONTROL](https://github.com/JuanenRac/SYNWAVE-CONTROL) | 0.0.7 | 服务与硬件之间的边界：抽象层、驱动和监督。 |
| <img src="icons/repos/SYNWAVE-FPGA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑FPGA](https://github.com/JuanenRac/SYNWAVE-FPGA) | 0.0.7 | FPGA 设计：信号通路的实时部分及其硬件保护。 |
| <img src="icons/repos/SYNWAVE-RF.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑RF](https://github.com/JuanenRac/SYNWAVE-RF) | 0.0.3 | 射频控制：配置档、发射许可、校准数据和遥测。 |
| <img src="icons/repos/SYNWAVE-RF-ANALYZER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑RF‑ANALYZER](https://github.com/JuanenRac/SYNWAVE-RF-ANALYZER) | 0.0.7 | 对从输出信号耦合出的采样进行采集和测量。 |

### 硬件与固件
| 仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 说⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-HARDWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑HARDWARE](https://github.com/JuanenRac/SYNWAVE-HARDWARE) | 0.0.1 | 载板设计文件：转换器、时钟、低电平射频和联锁。 |
| <img src="icons/repos/SYNWAVE-PA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑PA](https://github.com/JuanenRac/SYNWAVE-PA) | 0.0.2 | FM 与 DAB 独立功放级及其滤波和散热的设计。 |
| <img src="icons/repos/SYNWAVE-POWER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑POWER](https://github.com/JuanenRac/SYNWAVE-POWER) | 0.0.2 | 电源、直流配电、保护和上电时序的设计。 |
| <img src="icons/repos/SYNWAVE-FIRMWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑FIRMWARE](https://github.com/JuanenRac/SYNWAVE-FIRMWARE) | 0.0.3 | 模块内控制器的固件：功放模块、电源和辅助监督器。 |

### 支持
| 仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 说⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-OS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑OS](https://github.com/JuanenRac/SYNWAVE-OS) | 0.0.9 | 计算模块的 Linux 镜像，包含服务、更新和恢复功能。 |
| <img src="icons/repos/SYNWAVE-INFRA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑INFRA](https://github.com/JuanenRac/SYNWAVE-INFRA) | 0.0.2 | 交付：打包、签名、组件清单、部署和回滚。 |
| <img src="icons/repos/SYNWAVE-TOOLS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑TOOLS](https://github.com/JuanenRac/SYNWAVE-TOOLS) | 0.0.7 | 开发工具：校验器、诊断、日志分析和实验室辅助工具。 |
| <img src="icons/repos/SYNWAVE-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑UPDATER](https://github.com/JuanenRac/SYNWAVE-UPDATER) | 0.0.4 | 检测、安装和更新 SYNWAVE 仓库；目前为早期版本。 |
| <img src="icons/repos/SYNWAVE-TEST.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑TEST](https://github.com/JuanenRac/SYNWAVE-TEST) | 0.0.7 | 面向整个生态系统的模拟器、一致性向量和测试台。 |
| <img src="icons/repos/SYNWAVE-SDK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑SDK](https://github.com/JuanenRac/SYNWAVE-SDK) | 0.0.7 | 供调用 SYNWAVE 公共 API 的程序使用的客户端库。 |

---

# 📡 NEXUSWAVE

<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/NEXUSWAVE_BANNER.svg" alt="NEXUSWAVE Ecosystem Banner" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-ESP32--P4%20%7C%20Linux%20%7C%20Web-0284C7.svg" alt="Platform">
  <img src="https://img.shields.io/badge/Stack-C%2B%2B%20%7C%20Python%20%7C%20TypeScript-8F98A3.svg" alt="Stack">
  <img src="https://img.shields.io/badge/Status-Scaffolding-lightgrey.svg" alt="Status">
</p>

**NEXUSWAVE** 是一个模拟 FM 广播平台项目：IP 音频、处理、MPX 基带上的立体声 MPX 与 RDS，通过现场节点进行监测和发射机管理，并配有服务器和 Web Studio。它不产生也不放大射频信号。

**更新器:**[NEXUSWAVE-UPDATER](https://github.com/JuanenRac/NEXUSWAVE-UPDATER)(早期版本)负责发现、安装和更新该生态系统的仓库,[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) 把工作交给它。并非所有仓库都已发布版本;对于尚未发布版本的仓库,它在默认通道上没有可安装的内容。

<!-- progress:nexuswave -->
`\[██████████▎░░░░░░░░░] 51%` — 根据真实数据计算：其 25 个仓库各自在自己的清单中声明的成熟度和验证依据，以及已发布的版本、测试、通过的 CI 和八种语言的文档。100% 的里程碑是一个完全集成并在真实硬件上运行的生态系统。
<!-- /progress:nexuswave -->

<!-- status:nexuswave -->
### 🚦 生态系统状态

针对整个生态系统，根据真实数据计算，绝不手写；90 % 以上的仓库达标为绿灯，60 % 以上为黄灯，30 % 以上为橙灯。

| 领域 | 状态 | 进度 | 说明 |
| --- | :---: | --- | --- |
| 软件 | 🟡 | `███████▋░░ 76%` | 25 个仓库中有 19 个至少达到可用阶段，依据是各自清单中声明的成熟度。 |
| 测试 | 🟢 | `█████████▎ 92%` | 25 个仓库中有 23 个有自动化测试。 |
| 持续集成 | 🟢 | `██████████ 100%` | 25 个仓库中有 25 个在主分支上最近一次 CI 运行为绿色。 |
| 已发布版本 | 🟢 | `█████████▎ 92%` | 25 个仓库中有 23 个至少发布过一个版本。 |
| 文档 | 🟢 | `██████████ 100%` | 25 个仓库中有 25 个提供八种语言的 README。 |
| 仿真 | 🟡 | `████████▊░ 88%` | 25 个仓库中有 22 个至少在仿真器中验证过。 |
| 真实硬件 | 🔴 | `█▏░░░░░░░░ 11%` | 依赖硬件的 9 个仓库中有 1 个在台架或现场验证过；其余从未在真实设备上运行。 |
| 生产 | 🔴 | `░░░░░░░░░░ 0%` | 25 个仓库中有 0 个已成熟或已投入生产。 |
<!-- /status:nexuswave -->

> [!IMPORTANT]
> **早期开发阶段。** 软件在没有硬件的情况下开发和测试。尚未设计任何电路板，也没有在真实硬件上运行过。

## 🏗️ NEXUSWAVE 的构成

- **节点**：现场节点把 IP 音频变为带 RDS 的立体声 MPX，处理音频、监测信号并管理兼容的发射机。
- **服务器与客户端**：NEXUSWAVE-SERVER（TypeScript）通过 HTTP、WebSocket 和 MQTT 与节点、Web Studio、应用和 SDK 通信。
- **自主性**：服务器不是单点故障；每个节点的设计目标是在没有服务器时继续工作。
- **无硬件时**：节点模拟器按契约输出消息。

## 📁 NEXUSWAVE 项目目录

### 平台基础与契约
| 仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 说⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-CORE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑CORE](https://github.com/JuanenRac/NEXUSWAVE-CORE) | 0.0.6 | NEXUSWAVE 的共享契约、模型与模式。 |
| <img src="icons/repos/NEXUSWAVE-API.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑API](https://github.com/JuanenRac/NEXUSWAVE-API) | 0.0.7 | NEXUSWAVE 带版本的 HTTP、WebSocket 与 MQTT 契约。 |
| <img src="icons/repos/NEXUSWAVE-SDK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑SDK](https://github.com/JuanenRac/NEXUSWAVE-SDK) | 0.0.7 | NEXUSWAVE API 的客户端库。 |
| <img src="icons/repos/NEXUSWAVE-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑DOCS](https://github.com/JuanenRac/NEXUSWAVE-DOCS) | 0.0.6 | NEXUSWAVE 的文档、品牌与 README 生成器。 |
| <img src="icons/repos/NEXUSWAVE-TEST.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑TEST](https://github.com/JuanenRac/NEXUSWAVE-TEST) | 0.0.4 | NEXUSWAVE 的模拟器、一致性向量与测试台。 |

### 音频、节点与硬件
| 仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 说⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-AUDIO-DSP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑AUDIO‑DSP](https://github.com/JuanenRac/NEXUSWAVE-AUDIO-DSP) | 0.0.6 | 可复用的 DSP 算法与 MPX、RDS 引擎。 |
| <img src="icons/repos/NEXUSWAVE-FIRMWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑FIRMWARE](https://github.com/JuanenRac/NEXUSWAVE-FIRMWARE) | 0.0.7 | NEXUSWAVE 节点的通用嵌入式软件。 |
| <img src="icons/repos/NEXUSWAVE-NODE-IP-MPX.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑IP‑MPX](https://github.com/JuanenRac/NEXUSWAVE-NODE-IP-MPX) | 0.0.8 | IP 音频到立体声 MPX 与 RDS。 |
| <img src="icons/repos/NEXUSWAVE-NODE-RDS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑RDS](https://github.com/JuanenRac/NEXUSWAVE-NODE-RDS) | 0.0.8 | RDS 生成节点。 |
| <img src="icons/repos/NEXUSWAVE-NODE-AUDIO-PROCESSOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑AUDIO‑PROCESSOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-AUDIO-PROCESSOR) | 0.0.6 | 音频处理与音源冗余节点。 |
| <img src="icons/repos/NEXUSWAVE-NODE-MONITOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑MONITOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-MONITOR) | 0.0.7 | 音频、MPX 与 RDS 监测分析节点。 |
| <img src="icons/repos/NEXUSWAVE-NODE-TRANSMITTER-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑TRANSMITTER‑CONTROL](https://github.com/JuanenRac/NEXUSWAVE-NODE-TRANSMITTER-CONTROL) | 0.0.6 | 发射机遥测、告警与授权控制。 |
| <img src="icons/repos/NEXUSWAVE-HARDWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑HARDWARE](https://github.com/JuanenRac/NEXUSWAVE-HARDWARE) | 0.0.2 | 电子、结构与模拟 MPX 链路。 |
| <img src="icons/repos/NEXUSWAVE-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑HMI](https://github.com/JuanenRac/NEXUSWAVE-HMI) | 0.1.0 | 本地操作触摸屏。 |
| <img src="icons/repos/NEXUSWAVE-HMI-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑HMI‑NETWORK](https://github.com/JuanenRac/NEXUSWAVE-HMI-NETWORK) | 0.0.1* | 本地屏幕的网络版本，运行在带以太网的 ESP32-P4 触摸屏上。 |

### 服务器与服务
| 仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 说⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑SERVER](https://github.com/JuanenRac/NEXUSWAVE-SERVER) | 0.1.0 | NEXUSWAVE 的 API 服务器。 |
| <img src="icons/repos/NEXUSWAVE-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NETWORK](https://github.com/JuanenRac/NEXUSWAVE-NETWORK) | 0.0.3 | 传输、发现与安全通信。 |
| <img src="icons/repos/NEXUSWAVE-MONITORING.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑MONITORING](https://github.com/JuanenRac/NEXUSWAVE-MONITORING) | 0.0.7 | 服务器的遥测与告警服务。 |

### 客户端与工具
| 仓⁠库⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 说⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-UI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑UI](https://github.com/JuanenRac/NEXUSWAVE-UI) | 0.0.4 | 共享网页组件与设计规则。 |
| <img src="icons/repos/NEXUSWAVE-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑STUDIO](https://github.com/JuanenRac/NEXUSWAVE-STUDIO) | 0.1.2 | NEXUSWAVE 网页控制台。 |
| <img src="icons/repos/NEXUSWAVE-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑ANDROID](https://github.com/JuanenRac/NEXUSWAVE-ANDROID) | 0.0.6 | Android 远程操作与监控。 |
| <img src="icons/repos/NEXUSWAVE-IOS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑IOS](https://github.com/JuanenRac/NEXUSWAVE-IOS) | 0.0.1* | 在 iPhone 上进行远程操作和监控；尚未在设备上试用。 |
| <img src="icons/repos/NEXUSWAVE-WATCH-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑WATCH‑ANDROID](https://github.com/JuanenRac/NEXUSWAVE-WATCH-ANDROID) | 0.0.3 | Wear OS 手表上的状态与告警。 |
| <img src="icons/repos/NEXUSWAVE-TOOLS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑TOOLS](https://github.com/JuanenRac/NEXUSWAVE-TOOLS) | 0.0.5 | 测试、诊断与维护工具。 |
| <img src="icons/repos/NEXUSWAVE-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑UPDATER](https://github.com/JuanenRac/NEXUSWAVE-UPDATER) | 0.0.5 | 检测、安装和更新 NEXUSWAVE 仓库；目前为早期版本。 |

---

# 🧰 TOOLS

<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/TOOLS_BANNER.svg" alt="TOOLS 生态系统横幅" width="100%">
</p>

在六个生态系统之外，还有第七组：可独立运作、并会随时间增长的独立工具。

**更新器:**没有自己的更新器;[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) 是其中一个工具,它把工作交给拥有更新器的六个生态系统各自的更新器。

<!-- progress:electro-hobby-3d -->
`\[██████████░░░░░░░░░░] 50%` — 根据真实数据计算：其 4 个仓库各自在自己的清单中声明的成熟度和验证依据，以及已发布的版本、测试、通过的 CI 和八种语言的文档。100% 的里程碑是一个完全集成并在真实硬件上运行的生态系统。
<!-- /progress:electro-hobby-3d -->

<!-- status:electro-hobby-3d -->
### 🚦 生态系统状态

针对整个生态系统，根据真实数据计算，绝不手写；90 % 以上的仓库达标为绿灯，60 % 以上为黄灯，30 % 以上为橙灯。

| 领域 | 状态 | 进度 | 说明 |
| --- | :---: | --- | --- |
| 软件 | 🟠 | `█████░░░░░ 50%` | 4 个仓库中有 2 个至少达到可用阶段，依据是各自清单中声明的成熟度。 |
| 测试 | 🟡 | `███████▌░░ 75%` | 4 个仓库中有 3 个有自动化测试。 |
| 持续集成 | 🟢 | `██████████ 100%` | 4 个仓库中有 4 个在主分支上最近一次 CI 运行为绿色。 |
| 已发布版本 | 🟢 | `██████████ 100%` | 4 个仓库中有 4 个至少发布过一个版本。 |
| 文档 | 🟢 | `██████████ 100%` | 4 个仓库中有 4 个提供八种语言的 README。 |
| 仿真 | 🟠 | `█████░░░░░ 50%` | 4 个仓库中有 2 个至少在仿真器中验证过。 |
| 真实硬件 | 🟢 | `██████████ 100%` | 依赖硬件的 2 个仓库中有 2 个在台架或现场验证过；其余从未在真实设备上运行。 |
| 生产 | 🔴 | `░░░░░░░░░░ 0%` | 4 个仓库中有 0 个已成熟或已投入生产。 |
<!-- /status:electro-hobby-3d -->

## 🧭 Tools 组涵盖的内容

该组收录位于各生态系统之上、且不依赖其中任何一个的程序。**Actions 监视器**在一个本地页面上监视所有仓库的工作流,有完整版(含哨兵)和精简版,两者都可连接 AI 工具;它还提供作为数据的哨兵面板、低配额模式、只读 GitHub App,并可把本档案的中央面板作为基线。**套件更新器**把工作交给各生态系统的更新器。仪表盘为该组提供独立标签页,显示每个工具的版本、发布、CI 和测试,其进度和状态的计算方式与其他六个生态系统相同。

## 📁 TOOLS 项目目录

| 工⁠具⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 版⁠本⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 简⁠介⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/TOOLS-GITHUB-ACTIONS-MONITOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[TOOLS‑GITHUB‑ACTIONS‑MONITOR](https://github.com/JuanenRac/TOOLS-GITHUB-ACTIONS-MONITOR) | 2.2.7 | 监视你所有仓库的 GitHub Actions 工作流，在本地页面上以八种语言显示哪些是红的、卡住的或在等待的，并提供用于 Grafana 的指标。 |
| <img src="icons/repos/TOOLS-GITHUB-ACTIONS-MONITOR-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[TOOLS‑GITHUB‑ACTIONS‑MONITOR‑ANDROID](https://github.com/JuanenRac/TOOLS-GITHUB-ACTIONS-MONITOR-ANDROID) | 0.1.4 | 监控器的 Android 应用：在手机上查看你自己的监控器的状态和警报（初步版本，尚未在手机上试用）。 |
| <img src="icons/repos/TOOLS-GITHUB-ACTIONS-MONITOR-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[TOOLS‑GITHUB‑ACTIONS‑MONITOR‑WATCH](https://github.com/JuanenRac/TOOLS-GITHUB-ACTIONS-MONITOR-WATCH) | 0.0.2 | Android 应用的智能手表（Wear OS）配套应用：一眼查看 CI 状态和警报（仅有框架，尚未构建任何内容）。 |
| <img src="icons/repos/ELECTRO-HOBBY-3D-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ELECTRO‑HOBBY‑3D‑UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) | 0.2.3 | 统一的窗口和命令行，把工作交给各个生态系统的更新器。 |

\---

## 🤝 贡献 (Contributing)

每个生态系统都是其自身项目的独立倡议。每个项目都有自己的贡献指南。有关技术详情，请参考各个独立的仓库。

Issue 标签在所有 HYDRA-UMC 仓库中都是统一标准化的，其来源是本仓库中的 [`.github/labels.yml`](.github/labels.yml)，并通过 [`.github/workflows/sync-labels.yml`](.github/workflows/sync-labels.yml) 进行同步——只需修改这单个文件即可同时更改所有地方的标签，而无需在每个仓库中手动修改。与下方的仪表板不同，此列表是静态的（真正的 GitHub Actions 矩阵，而非动态发现）——新添加的仓库不仅需要真实的 `hydra-umc.project.json`，还需要在那里添加一个条目。

一个覆盖六个生态系统所有公共仓库的实时状态仪表板——每个仓库通过其自身的清单（`hydra-umc.project.json`、`urtc.project.json`、`armor.project.json`、`eh3d.project.json`、`synwave.project.json`、`nexuswave.project.json`，以及用于跨生态系统仓库的 `electro-hobby-3d.project.json`）被自律发现，直接从每个仓库自身的默认分支读取，没有固定列表——由 [`.github/workflows/build-dashboard.yml`](.github/workflows/build-dashboard.yml) 在项目推送时（通过每个仓库自身的 `dashboard-dispatch.yml`）立即重新生成，并且作为安全网每小时运行两次，通过 GitHub Pages 从 `docs/` 提供服务：[**juanenrac.github.io/JuanenRac**](https://juanenrac.github.io/JuanenRac/)。它展示了技术栈、部署目标和当前版本、每个项目的真实成熟度分类（scaffolding / functional / established / production，每个分类根据该项目自身的 CHANGELOG 决定——参见 [`HYDRA-UMC-UPDATER/registry.py`](https://github.com/JuanenRac/HYDRA-UMC-UPDATER/blob/main/src/hydra_umc_updater/registry.py)）、其角色（API / UI / CLI / 固件 / 库 / 服务 / 工具）、家族/父子树以及关于当前已实现功能的按项目注释。[ecosystem-catalog.json](ecosystem-catalog.json) 在一个地方列出了这些生态系统及其清单，如果两者不一致，仪表板构建将拒绝运行。

仪表板的 **代码** 标签页显示每个仓库的代码、注释、测试和文档行数,包括代码、测试与文档的堆叠条形图、编程语言构成、每日历史,以及可按仓库、生态系统和类型排序与筛选的表格。其 **变更** 视图读取每个仓库的 CHANGELOG:版本、条目、按可编辑关键词判定的每个条目的类型(修复、新增、安全、文档等)、GitHub 标签的发布节奏、排名、各版本的条目,以及将表格导出为 CSV 或 JSON。[`.github/workflows/code-stats.yml`](.github/workflows/code-stats.yml) 每天使用 [`scripts/code_stats.py`](scripts/code_stats.py) 和 [`code-stats-config.json`](code-stats-config.json) 中的规则在浅克隆上统计一次;详见 [`docs/CODE_STATS.md`](docs/CODE_STATS.md)。 代码行数按七个分组统计：六个生态系统和 Tools（Actions 监控器与套件的更新程序），Tools 同时是一个筛选项和图表中的一个系列。

仪表板会说明它覆盖了什么,并且在 GitHub 拒绝读取时不会停止。在生态系统计数器旁,一张卡片给出所有者的公开仓库数、页面列出的数量以及没有清单的数量(**未分类**卡片会列出它们的名称),通知则列出自上一页以来新增、已归档或已消失的仓库。它对 GitHub API 的读取会被保存:自上次读取以来没有变化的仓库不会重新读取,未变化的响应(ETag)不消耗配额;配额用尽或 GitHub 无响应时,页面会保留最后一次正常的响应并标明其时效,而不是让构建失败([`docs/GITHUB_READS.md`](docs/GITHUB_READS.md))。什么是红色构建只有一个定义,即 [`scripts/ci_rules.py`](scripts/ci_rules.py),并与本地 Actions 监视器用同样的用例进行测试([`docs/CI_RED_CONTRACT.md`](docs/CI_RED_CONTRACT.md))。

**构建**标签页新增了工作流的速度(成功运行的 p50 和 p95)、运行在队列中的等待时间,以及在同一提交上先失败后通过的工作流,定义与本地 Actions 监视器相同。**脚本**标签页新增了工作流检查器的结果,采用监视器的三个级别(信息、警告、错误),按生态系统、类型和规则统计;其五条规则可以在 `code-stats-config.json` 中关闭或调整级别。概览显示 **Tools** 组(Actions 监视器和套件的更新器),包含每个工具的版本、进度条和筛选器,个人资料徽章统计六个生态系统加上 Tools。 排队时间是整次运行的（从创建到开始），而不是像本地监控器那样按作业统计，因此无需额外读取 API。

## 🧭 GitHub 协作

[GitHub 协作模型](docs/GITHUB_COLLABORATION.md) 定义了一个中央 Wiki、一个生态系统 Project、Discussion 范围、发布标准以及共享的自动化边界。集中维护的 [issue 表单](.github/ISSUE_TEMPLATE/) 和 [PR 模板](.github/PULL_REQUEST_TEMPLATE.md) 使得软件、硬件验证和文档工作具有可追溯性，而无需重复编写项目手册。

社区健康工作流程默认有意设置为手动和乾跑（dry-run）模式。配置 `COMMUNITY\_HEALTH\_SYNC\_TOKEN` 后，它只能将这些受管理的模板复制到发布 HYDRA-UMC 清单的每个仓库中；它绝不会删除特定于项目的模板。

**Copyright (C) 2026 JuanenRac (Electro Hobby 3D)** - GPL-3.0 License.

