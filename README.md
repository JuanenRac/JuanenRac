<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/ELECTRO_HOBBY_3D_BANNER.svg" alt="Electro Hobby 3D Banner" width="100%">
</p>

# Electro Hobby 3D 🤖🚀

<p align="center">
  🇺🇸 <b>English</b> |
  <a href="README_spa.md">🇪🇸 Español</a> |
  <a href="README_fra.md">🇫🇷 Français</a> |
  <a href="README_ita.md">🇮🇹 Italiano</a> |
  <a href="README_deu.md">🇩🇪 Deutsch</a> |
  <a href="README_zho.md">🇨🇳 简体中文</a> |
  <a href="README_jpn.md">🇯🇵 日本語</a> |
  <a href="README_por.md">🇵🇹 Português</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0-blue.svg" alt="License GPL 3.0">
  <img src="https://img.shields.io/badge/Hardware-CERN%20OHL--S-orange.svg" alt="Hardware CERN OHL">
  <img src="https://img.shields.io/badge/Ecosystems-6%20%2B%20Tools-00E5FF.svg" alt="Six ecosystems and the Tools group">
</p>

Six independent engineering ecosystems, one author. **HYDRA-UMC** is a multi-layered industrial robotics platform, from real-time firmware to cognitive AI. **URTC** is its universal robot-tool subsystem: real-time firmware and desktop/web tooling for a robot's own end-effector, developed as its own product with independent versioning and maintenance tools. **A.R.M.O.R.** is a separate, public perimeter-security and home-automation ecosystem - radar presence detection, solar and electrical monitoring, and a central coordinator with web and mobile clients. **EH3D Fabrication Suite** is an integrated software ecosystem for PCB prototyping, CAM processing, computer vision inspection, Pick & Place management, and CNC/Laser control interfacing with HYDRA-UMC hardware and specialized workshop machinery. **SYNWAVE** and **NEXUSWAVE** are two radio broadcasting ecosystems at their first stage: SYNWAVE for digital FM and DAB transmitters, NEXUSWAVE for analog FM on the MPX baseband. Both are at an early stage and nothing in them has been tried on real hardware.


## 🚦 Project status

Each line is one part of this repository and the light says how far it is today. It is written from what the repository can show (tests, builds, runs), not from what is planned.

🟢 Done and verified · 🟡 Works, with known limits · 🟠 Partly done or not verified yet · 🔴 Not done or not working

| Area | State | What it means here |
|---|---|---|
| Dashboard and monitors | 🟡 | The status dashboard is rebuilt by GitHub Actions when its own code changes or when someone starts the build. No workflow runs on a timer: the CI watch, the health matrix, the link check and the release digest run only when started by hand. |
| Tests | 🟢 | 965 tests pass (`python -m unittest discover -s tests`): the catalogue, the monitors, the banners, the roadmap seed of the seven boards (HYDRA-UMC, URTC, A.R.M.O.R., EH3D, SYNWAVE, NEXUSWAVE and Tools), the README parity and the dashboard (its tabs, charts, sentinel and the seven groups at the same level). |
| Catalogue and versions | 🟢 | The Version (the last published release; `*` marks the manifest version of a repository with no release yet) and the Description of every project table are filled by scripts, and the CI fails if either drifts. |
| Progress bars | 🟢 | The percentage of every ecosystem is calculated by `scripts/ecosystem_progress.py` from the maturity and the evidence that each repository declares in its own manifest, plus its published releases, tests, green CI and documentation in eight languages, and refreshed with the dashboard; the 100% milestone is still a fully integrated ecosystem working on real hardware. |
| Eight-language parity | 🟢 | The eight README files keep the same sections, the same GitHub links and the same number of table rows, and a test fails when one of them drifts. |
| Real hardware | 🟢 | Not applicable: this repository holds the profile and its automation, nothing here runs on hardware. |
| Documentation | 🟢 | README in eight languages with the six ecosystems, the guide to the collaboration on GitHub and the community files. |

**Tried on real equipment, beyond what the status tables count:** HYDRA-UMC has been tried on the bench, not in daily use. The URTC firmware and tools have been tried on an STM32F303 board. The Android app of the monitor has been used on a real phone. Not tried or not confirmed: iOS and Hailo. No circuit board of our own design has been assembled, and nothing is certified.

## 🧭 About Electro Hobby 3D and its updater

**Electro Hobby 3D** is the workshop of JuanenRac: electronics, robotics and software that are designed, built, programmed and tested in one place. Every repository describes itself with a manifest, carries its own documentation and says what has and has not been tried on real hardware.

[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) is **the updater of the six ecosystems that have one**: one window and one command line that hand over to the updater of each ecosystem, and those are the ones that discover, install and update its repositories. Every ecosystem below names its own updater.

| Ecosystem | What it is | Updater |
|---|---|---|
| **HYDRA-UMC** | Industrial robotics and machine control, from real-time firmware to cognitive AI | [HYDRA-UMC-UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER) |
| **URTC** | Firmware and tools for a robot's end-effectors | [URTC-UPDATER](https://github.com/JuanenRac/URTC-UPDATER) |
| **A.R.M.O.R.** | Perimeter security and home automation | [ARMOR-UPDATER](https://github.com/JuanenRac/ARMOR-UPDATER) |
| **EH3D Fabrication Suite** | PCB prototyping, CAM, CNC and laser, pick and place | [EH3D-UPDATER](https://github.com/JuanenRac/EH3D-UPDATER) |
| **SYNWAVE** | Digital FM and DAB transmitter and exciter | [SYNWAVE-UPDATER](https://github.com/JuanenRac/SYNWAVE-UPDATER) |
| **NEXUSWAVE** | Analog FM broadcast platform on MPX baseband | [NEXUSWAVE-UPDATER](https://github.com/JuanenRac/NEXUSWAVE-UPDATER) |

A seventh group, **Tools**, has its own section below.

---

# 🐙 HYDRA-UMC

<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/HYDRA_BANNER.svg" alt="HYDRA-UMC Ecosystem Banner" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-STM32H757%20%7C%20Jetson%20Orin%20NX-red.svg" alt="Platform">
  <img src="https://img.shields.io/badge/AI-Jetson%20Orin%20NX%20%7C%20Hailo--8-green.svg" alt="AI Power">
  <img src="https://img.shields.io/badge/Stack-React%20%7C%20Flutter%20%7C%20Python-blueviolet.svg" alt="Stack">
</p>

Welcome to the **HYDRA-UMC Ecosystem**, a multi-layered industrial robotics platform spanning from low-level real-time firmware to high-level cognitive AI. This organization hosts many specialized projects designed to work in perfect synchrony for micro-factory automation and swarm robotics.

**Updater:** [HYDRA-UMC-UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER) detects, installs and updates the repositories of this ecosystem; [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) does it for all six.

## 📈 Ecosystem Progress

<!-- progress:hydra-umc -->
`[████████████░░░░░░░░] 60%` — Calculated from real data: the maturity and the evidence that each of its 59 repositories declares in its own manifest, plus its published releases, its tests, its green CI and its documentation in eight languages. The 100% milestone is a fully integrated ecosystem operating on real hardware.
<!-- /progress:hydra-umc -->

<!-- status:hydra-umc -->
### 🚦 Ecosystem status

Calculated for the whole ecosystem from real data, never typed by hand; a light turns green from 90 % of the repositories, yellow from 60 %, orange from 30 %.

| Area | Status | Progress | Note |
| --- | :---: | --- | --- |
| Software | 🟢 | `█████████▊ 97%` | 57 of 59 repositories are at least functional, by the maturity each declares in its own manifest. |
| Tests | 🟢 | `██████████ 100%` | 59 of 59 repositories have automated tests. |
| Continuous integration | 🟢 | `██████████ 100%` | 59 of 59 repositories have the last CI run on the main branch green. |
| Releases | 🟢 | `██████████ 100%` | 59 of 59 repositories have published at least one release. |
| Documentation | 🟢 | `██████████ 100%` | 59 of 59 repositories have the README in the eight languages. |
| Simulation | 🟢 | `██████████ 100%` | 59 of 59 repositories have been checked at least in a simulator. |
| Real hardware | 🔴 | `█▎░░░░░░░░ 13%` | 5 of the 38 repositories that depend on hardware have been checked on a bench or in the field; the rest have never run on the real thing. |
| Production | 🔴 | `▊░░░░░░░░░ 8%` | 5 of 59 repositories are established or in production. |
<!-- /status:hydra-umc -->

> [!IMPORTANT]
> 🛠️ **Project on hold — building the real hardware.** Active development is paused while the physical robotics cell (frames, wiring, the real Jetson Orin NX and STM32H757 boards) gets built for real, so the next phase of work has actual hardware to run and validate against, not just a bar going up. Work picks back up once that build is in place.

---

## 🚀 Key Features & Scalability

- **Multi-Robot Scalability**: Supports up to 8 distributed robotic units (3, 4, 5, and 6-DOF today; scaling up to 7, 8, 9-DOF and Dual-Robot architectures in future releases).
- **Expandable Local Stage**: The main HYDRA-UMC board takes plug-in axis cards (TMC5160 drivers over SPI) in its three PCIe ports, giving a **6-axis Local Stage** for auxiliary tasks, including secondary robots, ATC (Automatic Tool Changer) revolvers, conveyor belt synchronization, or XYZ table gantries.

---

## 🏗️ Ecosystem Architecture

The v1.1 ecosystem is a layered product platform: it builds on established Linux and Raspberry Pi technology instead of creating a new operating system or replacing vendor APIs.

1.  **Platform base**: An NVIDIA Jetson Orin NX 16 GB host runs Linux and the standard services; the Raspberry Pi CM5 with Raspberry Pi OS ARM64 is the bench pilot that HYDRA-UMC-OS packages today.
2.  **Platform and contracts**: **HYDRA-UMC-OS** packages reproducible profiles, services, diagnostics and updates on Raspberry Pi OS; **HYDRA-UMC-SDK** publishes versioned contracts, thin clients and conformance fixtures.
3.  **Real-time execution**: **HYDRA-UMC** firmware owns motion limits, watchdogs and safe stop on STM32H757/MCU; the tool itself, and its own real-time authority over the end-effector, belongs to the separate **URTC** ecosystem below.
4.  **Coordination and operations**: Server services, job dispatching, telemetry and configuration coordinate devices without bypassing the MCU safety boundary.
5.  **Operator interfaces**: Studio, Suite, DSI, web, desktop, mobile and CLI clients use the SDK contracts.
6.  **Perception and intelligence**: Vision, Hailo and cognitive services propose observations or plans; they have no physical safety authority.
7.  **Engineering, industrial and data**: Digital Twin, HIL/physics, OPC-UA/MQTT/MTConnect gateways and data services validate and integrate the system.

For implementation guidance, start with the public architecture and service documentation in **HYDRA-UMC-OS**, then use the contracts and conformance rules in **HYDRA-UMC-SDK**. The MCU safety authority is preserved throughout every flow.

---

## 🛠️ Technology Stack & Tools

The ecosystem leverages a modern, high-performance stack for mission-critical reliability:

### 💠 Embedded & Real-Time (Execution)
- **Microcontrollers**: STM32H757 (Cortex-M7 480 MHz + Cortex-M4 240 MHz), STM32G474 (170MHz), STM32F303.
- **Frameworks**: FreeRTOS (AMP mode), CMSIS-DSP, STM32 HAL/LL.
- **Protocols**: FDCAN (1Mbps/5Mbps), CAN-OTA, SPI (H757 ↔ Jetson), I2C, UART.
- **Kinematics**: S-Curve Profile Generation, Real-time Inverse Kinematics (IK).

### 🧠 Edge AI & Perception (Intelligence)
- **Accelerators**: NVIDIA Jetson Orin NX 16 GB (100 TOPS), Hailo-8 (26 TOPS) for 8x Camera Vision.
- **Models**: YOLOv10 (Detection), OpenVLA (Action), Whisper (Voice), Llama-3 (Reasoning).
- **Inter-node**: gRPC over Protobuf and high-speed SPI-DMA metadata exchange.

### 🌐 Backend & Coordination (Coordination)
- **Runtimes**: Node.js 20+ (API), Rust 1.80+ (Orchestrator), Go (CLI).
- **Infrastructure**: Express, Fastify, Socket.io (WebSocket), gRPC.
- **Database**: InfluxDB/TimescaleDB (Telemetry), Redis (State), SQLite.

### 💻 Dashboards & User Interface (Interface)
- **Web**: React 19, Vite, Three.js (3D Viewport), Tailwind CSS.
- **Native**: Python 3.12/PySide6 (Suite), Kotlin (Android Native), Flutter 3.x (iOS & DSI).

---

## 📋 System Requirements

- **Compute Node**: NVIDIA Jetson Orin NX 16 GB with NVMe/eMMC storage.
- **AI Hardware**: Hailo-8 M.2 modules (Key M).
- **Fieldbus**: Gigabit Ethernet for LAN and FDCAN (ISO 11898-1:2015) for actuators.
- **Client OS**: Android 10+, iOS 15+, Windows 10/11 (High-DPI), Ubuntu 22.04 LTS.

---

## 🔒 Industrial Safety & Security

- **E-STOP Layer**: Hard-wired emergency line + High-priority CAN emergency frames (<1ms).
- **AI Safety**: 3D Safety Zones with automatic motor torque-cut upon human intrusion.
- **Cybersecurity**: JWT-based stateless auth + mTLS for secure inter-node traffic.
- **Integrity**: Non-volatile F-RAM for tool lifecycle audit and state recovery.

---

## 🔧 Hardware Hacking: Building Your Own Carrier

The Robot Controller Board hosts an **NVIDIA Jetson Orin NX 16 GB** module on its own connector, linked over SPI to the STM32H757, which is the master of that link; the **Raspberry Pi CM5**, whose dual Hirose DF40 connector is a fixed, official, public pinout (Table 5 of Raspberry Pi's own CM5 datasheet), remains the bench-pilot path. A compatible third-party carrier is a real, achievable project, not a reverse-engineering exercise:

- **Start here**: [`HYDRA-UMC/docs/PINOUT_CM5_CARRIER.TXT`](https://github.com/JuanenRac/HYDRA-UMC/blob/main/docs/PINOUT_CM5_CARRIER.TXT) - which of CM5's fixed pins this board actually uses (Ethernet, the 2 native USB3 SuperSpeed PHYs, the CM5-side cooling fan header) and why, reorganized by function from the official pinout table.
- **The easy on-ramp**: the standard **Raspberry Pi 40-pin GPIO header** (the same "B+" layout unchanged since 2014) is broken out on this board exactly like any Raspberry Pi - existing RPi HATs and GPIO tooling work unmodified. A handful of positions that this board's own STM32 link already uses are silkscreened/noted so you know which ones to skip.
- **Going further**: [`docs/architecture.md`](https://github.com/JuanenRac/HYDRA-UMC/blob/main/docs/architecture.md) covers how the Jetson Orin NX, the STM32H757 "Kinematic Brain" and the STM32G474 "Robot Controller" talk to each other (the SPI link with the H757 as master, FDCAN1 and the CM7↔CM4 IPC mailbox) - the layer a carrier redesign would need to preserve if it's meant to stay compatible with this project's own firmware.
- Every pinout doc states plainly whether it's **CONFIRMED** (taken directly from an official datasheet table) or **PROPOSED** (this project's own routing choice, open to a different one on a derivative carrier) - read that status line before treating a signal assignment as fixed.

This isn't a guided tutorial (there's no single "right" carrier for every use case) - it's the real reference material an experienced hardware designer needs to start from a known-good pin map instead of a datasheet alone.

---

## 📁 HYDRA-UMC Project Catalog

New to the ecosystem? `./starter-kit.sh` (or `starter-kit.bat` on
Windows) clones 13 core repositories - a hand-picked starting set - as
siblings in one directory: the standard layout every cross-repo script
here already assumes. A second argument clones a whole ecosystem instead,
discovered live by its manifest: `hydra-umc`, `urtc`, `armor`, `eh3d` or `all`
(for example `./starter-kit.sh ~/work armor`). Re-running it is safe:
anything already cloned is left untouched. From there, each ecosystem's
own updater - or [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER)
for all six - can check versions and build/update any other project.

### 🧱 Platform Foundation & Contracts
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/HYDRA-UMC-OS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OS](https://github.com/JuanenRac/HYDRA-UMC-OS) | 0.7.2 | Raspberry Pi OS platform layer for the CM5: profiles, configuration, diagnostics, services and updates; not a new distribution. |
| <img src="icons/repos/HYDRA-UMC-SDK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SDK](https://github.com/JuanenRac/HYDRA-UMC-SDK) | 0.8.0.2 | Shared versioned contracts, thin clients and conformance fixtures for services, UIs and CM5 adapters; it does not replace vendor APIs. |
| <img src="icons/repos/HYDRA-UMC-CONNECTOR-HUB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑CONNECTOR‑HUB](https://github.com/JuanenRac/HYDRA-UMC-CONNECTOR-HUB) | 0.2.4 | Declarative registry and validator of adapter manifests for external-machine connectors. |

### 💠 Core Control & Operator Clients
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/HYDRA-UMC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC](https://github.com/JuanenRac/HYDRA-UMC) | 0.3.7 | Core motion control firmware for STM32H757/G474 with S-Curve kinematics. |
| <img src="icons/repos/HYDRA-UMC-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SERVER](https://github.com/JuanenRac/HYDRA-UMC-SERVER) | 0.8.4.0 | Headless Node.js API and WebSocket backend for robotic orchestration. |
| <img src="icons/repos/HYDRA-UMC-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑STUDIO](https://github.com/JuanenRac/HYDRA-UMC-STUDIO) | 0.8.3.2 | Advanced React-based web dashboard for 3D robot monitoring and control. |
| <img src="icons/repos/HYDRA-UMC-STUDIO-KIT.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑STUDIO‑KIT](https://github.com/JuanenRac/HYDRA-UMC-STUDIO-KIT) | 0.0.7 | Shared TypeScript kit of the HYDRA-UMC web clients: session, HTTP client, connection history, preferences and tours. |
| <img src="icons/repos/HYDRA-UMC-SUITE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SUITE](https://github.com/JuanenRac/HYDRA-UMC-SUITE) | 0.8.1.5 | High-performance Python/Qt desktop application for industrial automation. |
| <img src="icons/repos/HYDRA-UMC-DSI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DSI](https://github.com/JuanenRac/HYDRA-UMC-DSI) | 0.4.4 | Dedicated Flutter-based touch interface for 7" industrial displays (CM5). |
| <img src="icons/repos/HYDRA-UMC-ANDROID-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑ANDROID‑CONTROL](https://github.com/JuanenRac/HYDRA-UMC-ANDROID-CONTROL) | 0.8.1.5 | Native Kotlin mobile app with biometric login for remote robot management. |
| <img src="icons/repos/HYDRA-UMC-IOS-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑IOS‑CONTROL](https://github.com/JuanenRac/HYDRA-UMC-IOS-CONTROL) | 0.4.2 | Flutter mobile app for iOS/iPadOS with real-time WebSocket sync. |
| <img src="icons/repos/HYDRA-UMC-EDITOR-URDF.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑EDITOR‑URDF](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-URDF) | 0.2.5 | Graphical URDF editor to validate and push robot models to the catalog. |
| <img src="icons/repos/HYDRA-UMC-EDITOR-STL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑EDITOR‑STL](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-STL) | 0.2.5 | Desktop STL model editor - transform, replace, remove and add real parts in the shared model catalog. |
| <img src="icons/repos/HYDRA-UMC-MESHES.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑MESHES](https://github.com/JuanenRac/HYDRA-UMC-MESHES) | 0.1.4 | Shared 3D meshes (STL and GLB) of the desktop and web apps, published once as a release package with checksums. |

### 👁️ Vision AI Node (Hailo-8 Optimized)
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/HYDRA-UMC-VISION-NODE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VISION‑NODE](https://github.com/JuanenRac/HYDRA-UMC-VISION-NODE) | 0.2.7 | High-speed perception node for 8x simultaneous USB 3.0 camera streams. |
| <img src="icons/repos/HYDRA-UMC-VISION-STREAMER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VISION‑STREAMER](https://github.com/JuanenRac/HYDRA-UMC-VISION-STREAMER) | 0.2.9 | Optimized GStreamer/MediaMTX pipeline for industrial video relay. |
| <img src="icons/repos/HYDRA-UMC-DETECTION-HEF.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DETECTION‑HEF](https://github.com/JuanenRac/HYDRA-UMC-DETECTION-HEF) | 0.2.5 | Library of hardware-accelerated YOLO models for SMD and component QA. |
| <img src="icons/repos/HYDRA-UMC-SAFETY-ZONES.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SAFETY‑ZONES](https://github.com/JuanenRac/HYDRA-UMC-SAFETY-ZONES) | 0.3.0 | Real-time AI intrusion detection for robotic work volume protection. |
| <img src="icons/repos/HYDRA-UMC-VISUAL-SERVOING-API.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VISUAL‑SERVOING‑API](https://github.com/JuanenRac/HYDRA-UMC-VISUAL-SERVOING-API) | 0.2.9 | Image-based kinematic feedback for sub-millimetric pose correction. |

### 🧠 Cognitive AI Node (Jetson Orin NX Optimized)
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/HYDRA-UMC-COGNITIVE-NODE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑COGNITIVE‑NODE](https://github.com/JuanenRac/HYDRA-UMC-COGNITIVE-NODE) | 0.2.5 | Semantic reasoning node for logical mission planning and voice control. |
| <img src="icons/repos/HYDRA-UMC-VLA-ENGINE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VLA‑ENGINE](https://github.com/JuanenRac/HYDRA-UMC-VLA-ENGINE) | 0.2.8 | Vision-Language-Action model implementation for complex task execution. |
| <img src="icons/repos/HYDRA-UMC-VOICE-UI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VOICE‑UI](https://github.com/JuanenRac/HYDRA-UMC-VOICE-UI) | 0.2.9 | Local, private STT/TTS pipeline for natural language operator interaction. |
| <img src="icons/repos/HYDRA-UMC-SEMANTIC-PLANNER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SEMANTIC‑PLANNER](https://github.com/JuanenRac/HYDRA-UMC-SEMANTIC-PLANNER) | 0.2.4 | LLM-based mission orchestrator with context-aware error recovery. |
| <img src="icons/repos/HYDRA-UMC-DOCS-QA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DOCS‑QA](https://github.com/JuanenRac/HYDRA-UMC-DOCS-QA) | 0.2.4 | RAG-based AI assistant trained on technical manuals and source code. |
| <img src="icons/repos/HYDRA-UMC-LOCAL-TECHNICIAN.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑LOCAL‑TECHNICIAN](https://github.com/JuanenRac/HYDRA-UMC-LOCAL-TECHNICIAN) | 0.2.7 | Local, policy-gated AI maintenance technician: risk levels and a tool allowlist; a retrieved document can never trigger a tool call. |

### 🐝 Orchestration & Swarm
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/HYDRA-UMC-ORCHESTRATOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑ORCHESTRATOR](https://github.com/JuanenRac/HYDRA-UMC-ORCHESTRATOR) | 0.3.1 | Fleet manager for multi-robot coordination and collision avoidance. |
| <img src="icons/repos/HYDRA-UMC-SWARM-SYNC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SWARM‑SYNC](https://github.com/JuanenRac/HYDRA-UMC-SWARM-SYNC) | 0.2.4 | PTP (Precision Time Protocol) sync for nanosecond robot synchronization. |
| <img src="icons/repos/HYDRA-UMC-PATH-PLANNER-3D.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑PATH‑PLANNER‑3D](https://github.com/JuanenRac/HYDRA-UMC-PATH-PLANNER-3D) | 0.1.8 | Distributed path optimizer for shared workspace robotic enjambres. |
| <img src="icons/repos/HYDRA-UMC-JOB-DISPATCHER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑JOB‑DISPATCHER](https://github.com/JuanenRac/HYDRA-UMC-JOB-DISPATCHER) | 0.3.4 | Priority-based task scheduler for heterogeneous robot fleets. |
| <img src="icons/repos/HYDRA-UMC-NODE-HEALING.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑NODE‑HEALING](https://github.com/JuanenRac/HYDRA-UMC-NODE-HEALING) | 0.2.9 | High-availability monitor with transparent mission failover. |

### 🎮 Digital Twin & Simulation
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/HYDRA-UMC-TWIN.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑TWIN](https://github.com/JuanenRac/HYDRA-UMC-TWIN) | 0.2.3 | High-fidelity physics simulation engine for risk-free robot testing. |
| <img src="icons/repos/HYDRA-UMC-PHYSICS-REPLICA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑PHYSICS‑REPLICA](https://github.com/JuanenRac/HYDRA-UMC-PHYSICS-REPLICA) | 0.1.8 | Real-world physics simulation (MuJoCo/PhysX) of URDF chains. |
| <img src="icons/repos/HYDRA-UMC-HIL-BRIDGE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑HIL‑BRIDGE](https://github.com/JuanenRac/HYDRA-UMC-HIL-BRIDGE) | 0.2.1 | Hardware-in-the-loop interface for real-vs-virtual command syncing. |
| <img src="icons/repos/HYDRA-UMC-SYNTHETIC-DATA-GEN.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SYNTHETIC‑DATA‑GEN](https://github.com/JuanenRac/HYDRA-UMC-SYNTHETIC-DATA-GEN) | 0.1.9 | Procedural generator of training datasets for Vision nodes. |

### 📊 Data & Analytics
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/HYDRA-UMC-DATALAKE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DATALAKE](https://github.com/JuanenRac/HYDRA-UMC-DATALAKE) | 0.3.0 | Big Data storage for massive industrial robotic data. |
| <img src="icons/repos/HYDRA-UMC-TELEMETRY-COLLECTOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑TELEMETRY‑COLLECTOR](https://github.com/JuanenRac/HYDRA-UMC-TELEMETRY-COLLECTOR) | 0.2.6 | High-throughput ingester for CAN, WebSocket, and system logs. |
| <img src="icons/repos/HYDRA-UMC-ANOMALY-DETECTOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑ANOMALY‑DETECTOR](https://github.com/JuanenRac/HYDRA-UMC-ANOMALY-DETECTOR) | 0.2.9 | Predictive maintenance engine based on motor vibration signatures. |
| <img src="icons/repos/HYDRA-UMC-PRODUCTION-REPORTS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑PRODUCTION‑REPORTS](https://github.com/JuanenRac/HYDRA-UMC-PRODUCTION-REPORTS) | 0.2.6 | Automated OEE and KPI generation for industrial plant management. |

### 🏭 Industrial Gateway
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/HYDRA-UMC-GATEWAY-INDUSTRIAL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑GATEWAY‑INDUSTRIAL](https://github.com/JuanenRac/HYDRA-UMC-GATEWAY-INDUSTRIAL) | 0.2.5 | Industry 4.0 interoperability bridge for factory standards (OPC-UA/MQTT). |
| <img src="icons/repos/HYDRA-UMC-OPCUA-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OPCUA‑SERVER](https://github.com/JuanenRac/HYDRA-UMC-OPCUA-SERVER) | 0.3.3 | Mapping of HydraState robotic objects to standard OPC-UA nodes. |
| <img src="icons/repos/HYDRA-UMC-MQTT-BROKER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑MQTT‑BROKER](https://github.com/JuanenRac/HYDRA-UMC-MQTT-BROKER) | 0.2.6 | Telemetry bridge for IoT integrations and external dashboards. |
| <img src="icons/repos/HYDRA-UMC-MTCONNECT-ADAPTER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑MTCONNECT‑ADAPTER](https://github.com/JuanenRac/HYDRA-UMC-MTCONNECT-ADAPTER) | 0.2.8 | Standardized interface for machine tool and robot health monitoring. |

### 🌉 External Automation Bridges
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/HYDRA-UMC-BRIDGE-ROS2.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑ROS2](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-ROS2) | 0.2.3 | Bidirectional ROS 2 coordination boundary: topics for observation, services for inspection and cancellable actions for cell jobs. |
| <img src="icons/repos/HYDRA-UMC-BRIDGE-OPENPNP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑OPENPNP](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-OPENPNP) | 0.3.1 | Traceable PCB hand-off coordinator for OpenPnP and robot-assisted loading or unloading. |
| <img src="icons/repos/HYDRA-UMC-BRIDGE-PRINTER3D.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑PRINTER3D](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-PRINTER3D) | 0.2.9 | Safe bridge around native 3D-printer software; first adapter validates Moonraker readiness without replacing firmware. |
| <img src="icons/repos/HYDRA-UMC-BRIDGE-CNC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑CNC](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-CNC) | 0.3.3 | CNC cell auxiliary coordinator; controller trajectory and machine safety remain native. |
| <img src="icons/repos/HYDRA-UMC-BRIDGE-LASER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑LASER](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-LASER) | 0.3.0 | Laser-cell auxiliary coordinator that cannot arm, fire or override laser interlocks. |
| <img src="icons/repos/HYDRA-UMC-BRIDGE-DROIDS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑DROIDS](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-DROIDS) | 0.2.3 | Coordination boundary for legged and humanoid droids: named walk, pick and place actions gated by the shared safety contract. |
| <img src="icons/repos/HYDRA-UMC-BRIDGE-AMR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑AMR](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-AMR) | 0.2.5 | Coordination boundary for AGV/AMR fleets: frame transform and an order vocabulary; path planning stays with the AMR's own navigation. |
| <img src="icons/repos/HYDRA-UMC-BRIDGE-UAV.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑UAV](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-UAV) | 0.2.6 | Coordination boundary for camera-equipped UAVs: named flight-request vocabulary plus a deterministic heartbeat/link-loss failsafe watchdog. |

### 🛠️ Complementary Tools
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/HYDRA-UMC-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑WATCH](https://github.com/JuanenRac/HYDRA-UMC-WATCH) | 0.3.9 | Wearable emergency dashboard with haptic safety alerts. |
| <img src="icons/repos/HYDRA-UMC-TOOL-CLI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑TOOL‑CLI](https://github.com/JuanenRac/HYDRA-UMC-TOOL-CLI) | 0.2.5 | Command-line interface for fleet automation, flashing, and devops. |
| <img src="icons/repos/HYDRA-UMC-DASHBOARD-AI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DASHBOARD‑AI](https://github.com/JuanenRac/HYDRA-UMC-DASHBOARD-AI) | 0.2.9 | AI extension for web dashboards providing natural language insights. |
| <img src="icons/repos/HYDRA-UMC-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER) | 0.6.3 | Cross-platform GUI/CLI tool to detect, install, and manually update every ecosystem project. |
| <img src="icons/repos/HYDRA-UMC-OS-REBUILDER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OS‑REBUILDER](https://github.com/JuanenRac/HYDRA-UMC-OS-REBUILDER) | 0.4.2 | Desktop tool for Windows and Linux that builds a ready-to-flash CM5 image with the ecosystem's current versions and first-boot setup. |
| <img src="icons/repos/HYDRA-UMC-OPS-AGENT.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OPS‑AGENT](https://github.com/JuanenRac/HYDRA-UMC-OPS-AGENT) | 0.2.8 | Maintenance-incident coordinator: collects a sanitized health snapshot and asks an AI provider for a diagnosis; it never applies a patch. |
| <img src="icons/repos/HYDRA-UMC-DEVELOPER-NODE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DEVELOPER‑NODE](https://github.com/JuanenRac/HYDRA-UMC-DEVELOPER-NODE) | 0.0.9 | Developer node: checks incident evidence, runs approved repro cases and keeps a cache of checkouts by revision. |
| <img src="icons/repos/HYDRA-UMC-DEV-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DEV‑SERVER](https://github.com/JuanenRac/HYDRA-UMC-DEV-SERVER) | 0.3.1 | Reproducible development host: policy-gated configuration and manifest inventory, growing into an isolated task runner; no deploy rights. |
| <img src="icons/repos/HYDRA-UMC-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DOCS](https://github.com/JuanenRac/HYDRA-UMC-DOCS) | 0.2.0 | Architecture, interfaces, security baseline, capability matrix and generated project catalogue of the ecosystem, plus comparison tools. |

---

# 🔧 URTC

<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/URTC_BANNER.svg" alt="URTC Ecosystem Banner" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-STM32-red.svg" alt="Platform">
  <img src="https://img.shields.io/badge/Bus-CAN%20%2F%20CAN--OTA-orange.svg" alt="Bus">
  <img src="https://img.shields.io/badge/Tools-25%2B%20profiles-blueviolet.svg" alt="Tools">
</p>

**URTC (Universal Robot Tool Controller)** is its own product, not a HYDRA-UMC subsystem folder: real-time firmware and a family of desktop/web tools for a robot's end-effector, developed, versioned and maintained independently. A URTC-equipped tool changer coordinates with HYDRA-UMC's cell controller over FDCAN, but the tool's own real-time behaviour, watchdog and safe state are URTC's own authority - the cell controller cannot bypass it, and URTC does not depend on HYDRA-UMC to be developed, flashed or diagnosed.

**Updater:** [URTC-UPDATER](https://github.com/JuanenRac/URTC-UPDATER) detects, installs and updates the repositories of this ecosystem; [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) does it for all six.

<!-- progress:urtc -->
`[███████████▍░░░░░░░░] 57%` — Calculated from real data: the maturity and the evidence that each of its 11 repositories declares in its own manifest, plus its published releases, its tests, its green CI and its documentation in eight languages. The 100% milestone is a fully integrated ecosystem operating on real hardware.
<!-- /progress:urtc -->

<!-- status:urtc -->
### 🚦 Ecosystem status

Calculated for the whole ecosystem from real data, never typed by hand; a light turns green from 90 % of the repositories, yellow from 60 %, orange from 30 %.

| Area | Status | Progress | Note |
| --- | :---: | --- | --- |
| Software | 🟡 | `████████▎░ 82%` | 9 of 11 repositories are at least functional, by the maturity each declares in its own manifest. |
| Tests | 🟢 | `██████████ 100%` | 11 of 11 repositories have automated tests. |
| Continuous integration | 🟢 | `██████████ 100%` | 11 of 11 repositories have the last CI run on the main branch green. |
| Releases | 🟢 | `██████████ 100%` | 11 of 11 repositories have published at least one release. |
| Documentation | 🟢 | `██████████ 100%` | 11 of 11 repositories have the README in the eight languages. |
| Simulation | 🟢 | `██████████ 100%` | 11 of 11 repositories have been checked at least in a simulator. |
| Real hardware | 🔴 | `░░░░░░░░░░ 0%` | 0 of the 9 repositories that depend on hardware have been checked on a bench or in the field; the rest have never run on the real thing. |
| Production | 🔴 | `▉░░░░░░░░░ 9%` | 1 of 11 repositories are established or in production. |
<!-- /status:urtc -->

## 🏗️ How URTC Works

1. **Tool firmware**: URTC's own STM32 firmware runs each of 25+ specialized tool profiles (grippers, dispensers, probes, spindles and more), each with its own timing, limits and fault behaviour.
2. **Field update**: CAN-OTA pushes a new firmware image over the same CAN bus the tool already uses, with a full-chip SWD/JTAG path (URTC-FLASHER) as the fallback that never depends on the tool's own firmware being alive.
3. **Live diagnostics**: URTC-TESTER validates a tool's real-time CAN behaviour against its declared profile without a full workshop setup; URTC-WEB-STUDIO does the same from a browser tab over Web Serial, with nothing to install.
4. **Storage and lifecycle**: URTC-SMART-RACK holds tools between jobs, pre-heats one before a hand-off and keeps a lifecycle audit trail (cycles, faults, last calibration) per physical tool, not per tool type.
5. **Active QA**: URTC-VISION-TOOL is itself a tool - a toolhead with its own thermal and RGB cameras for in-process quality inspection, not an external camera bolted onto another tool.
6. **Shared base**: **URTC-COMMON** holds the CAN protocol of the tool head as data, with generated code and conformance vectors; **URTC-DOCS** holds the architecture, security baseline and capability matrix. **URTC-DEVTOOLS** keeps the repository tools that the whole family shares as one versioned set.

## 🛠️ Technology Stack

- **Firmware**: STM32, FDCAN (shared bus with the cell controller), CAN-OTA, SWD/JTAG fallback.
- **Desktop tooling**: cross-platform GUI clients for flashing and diagnostics (URTC-FLASHER, URTC-TESTER).
- **Browser tooling**: the Web Serial API for zero-install hardware testing (URTC-WEB-STUDIO).
- **Lifecycle data**: non-volatile per-tool audit trail, shared with HYDRA-UMC's own F-RAM integrity approach.

## 🔒 Safety

Each tool profile carries its own watchdog and fault behaviour, independent of the cell controller's own E-STOP layer - a tool that loses its own timing budget or CAN heartbeat goes to its declared safe state on its own, rather than waiting for an external command. URTC-SMART-RACK's pre-heating is bounded by the same per-tool thermal limits its profile declares, audited in the same lifecycle trail a workshop uses to decide whether a tool is still fit for service.

## 📁 URTC Project Catalog

| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/URTC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC](https://github.com/JuanenRac/URTC) | 0.5.7 | Universal Robot Tool Controller firmware for specialized tool heads. |
| <img src="icons/repos/URTC-FLASHER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑FLASHER](https://github.com/JuanenRac/URTC-FLASHER) | 0.6.8 | GUI tool for CAN-OTA and full-chip SWD/JTAG firmware updates. |
| <img src="icons/repos/URTC-TESTER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑TESTER](https://github.com/JuanenRac/URTC-TESTER) | 0.6.7 | Diagnostic tool for real-time validation of URTC tool profiles over CAN. |
| <img src="icons/repos/URTC-WEB-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑WEB‑STUDIO](https://github.com/JuanenRac/URTC-WEB-STUDIO) | 0.6.0 | Browser-based Web Serial tool for instant hardware testing and analysis. |
| <img src="icons/repos/URTC-SMART-RACK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑SMART‑RACK](https://github.com/JuanenRac/URTC-SMART-RACK) | 0.3.3 | Intelligent tool storage with automatic pre-heating and lifecycle audit. |
| <img src="icons/repos/URTC-VISION-TOOL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑VISION‑TOOL](https://github.com/JuanenRac/URTC-VISION-TOOL) | 0.2.7 | Toolhead with integrated thermal and RGB cameras for active QA. |
| <img src="icons/repos/URTC-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑UPDATER](https://github.com/JuanenRac/URTC-UPDATER) | 0.4.0 | Detects, installs and updates the URTC repositories on a machine from their own manifests. |
| <img src="icons/repos/URTC-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑DOCS](https://github.com/JuanenRac/URTC-DOCS) | 0.2.5 | Architecture, interfaces, security baseline, capability matrix, CAN protocol notes and generated project catalogue of URTC. |
| <img src="icons/repos/URTC-COMMON.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑COMMON](https://github.com/JuanenRac/URTC-COMMON) | 0.3.9 | The CAN protocol of the tool head as data: specification, generated C, TypeScript and Python code, conformance vectors and transports. |
| <img src="icons/repos/URTC-GATEWAY.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑GATEWAY](https://github.com/JuanenRac/URTC-GATEWAY) | 0.1.6 | Gateway in front of the URTC CAN bus: allowed identifier list, rate limit and session key. |
| <img src="icons/repos/URTC-DEVTOOLS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑DEVTOOLS](https://github.com/JuanenRac/URTC-DEVTOOLS) | 0.1.2 | The shared repository tools of the URTC family as one versioned set, with a lock file in each repository. |

---

# 🛡️ A.R.M.O.R.

<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/ARMOR_BANNER.svg" alt="A.R.M.O.R. Ecosystem Banner" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Visibility-Public-brightgreen.svg" alt="Public repositories">
  <img src="https://img.shields.io/badge/Platform-ESP32--S3%20%7C%20Jetson-red.svg" alt="Platform">
  <img src="https://img.shields.io/badge/Stack-TypeScript%20%7C%20Kotlin%20%7C%20C%2B%2B-blueviolet.svg" alt="Stack">
</p>

**A.R.M.O.R. (Autonomous Radar & Multimodal Observation Range)** is a separate, public perimeter-security and home-automation ecosystem - no relation to HYDRA-UMC or URTC beyond the same author and the same engineering conventions (versioned manifests, a shared message contract, eight-language interfaces). Its field nodes watch a property's perimeter and its solar/electrical installation; its central server and clients let an operator see and act on what they report. The version and maturity notes below come straight from each repository's own manifest and capability matrix, the same honesty convention HYDRA-UMC's dashboard already uses.

**Updater:** [ARMOR-UPDATER](https://github.com/JuanenRac/ARMOR-UPDATER) detects, installs and updates the repositories of this ecosystem; [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) does it for all six.

<!-- progress:armor -->
`[█████████████▊░░░░░░] 69%` — Calculated from real data: the maturity and the evidence that each of its 21 repositories declares in its own manifest, plus its published releases, its tests, its green CI and its documentation in eight languages. The 100% milestone is a fully integrated ecosystem operating on real hardware.
<!-- /progress:armor -->

<!-- status:armor -->
### 🚦 Ecosystem status

Calculated for the whole ecosystem from real data, never typed by hand; a light turns green from 90 % of the repositories, yellow from 60 %, orange from 30 %.

| Area | Status | Progress | Note |
| --- | :---: | --- | --- |
| Software | 🟢 | `█████████░ 90%` | 19 of 21 repositories are at least functional, by the maturity each declares in its own manifest. |
| Tests | 🟢 | `██████████ 100%` | 21 of 21 repositories have automated tests. |
| Continuous integration | 🟢 | `██████████ 100%` | 21 of 21 repositories have the last CI run on the main branch green. |
| Releases | 🟢 | `██████████ 100%` | 21 of 21 repositories have published at least one release. |
| Documentation | 🟢 | `██████████ 100%` | 21 of 21 repositories have the README in the eight languages. |
| Simulation | 🟢 | `██████████ 100%` | 21 of 21 repositories have been checked at least in a simulator. |
| Real hardware | 🟠 | `███▌░░░░░░ 35%` | 6 of the 17 repositories that depend on hardware have been checked on a bench or in the field; the rest have never run on the real thing. |
| Production | 🟠 | `█████▊░░░░ 57%` | 12 of 21 repositories are established or in production. |
<!-- /status:armor -->

## 🏗️ How A.R.M.O.R. Is Built

1. **Shared contract**: **ARMOR-COMMON** owns the message meaning - JSON Schema, a Python validator and generated TypeScript/Kotlin types every other repository consumes, never redefines.
2. **Field nodes**: ESP32-S3 firmware for radar/presence sensing (**ARMOR-NODE-RADAR**), solar inverter and battery monitoring (**ARMOR-NODE-SOLAR**), electrical metering with switching (**ARMOR-NODE-ELECTRICAL**), and the house's alarm panel (**ARMOR-NODE-ALARM**); a Python agent (**ARMOR-NETWORK**) watches the house's own local network and internet reachability from a machine already on it.
3. **Central coordinator**: **ARMOR-SERVER** holds state, users, alarms, automations and camera evidence; **ARMOR-SERVER-AI** and **ARMOR-VOICE-AI** add an explainable visual policy and offline voice intents that never actuate anything on their own.
4. **Operator clients**: **ARMOR-STUDIO** (web), **ARMOR-ANDROID-CONTROL** (mobile), **ARMOR-IOS-CONTROL** (iPhone) and the minimal watch **ARMOR-WATCH** are clients of the central server, never of the field network directly. **ARMOR-NODE-HMI** is a touch panel on the wall (a Guition JC1060P470C (ESP32-P4)) that shows the state, arms and acknowledges, and will be where the voice assistant lives. **ARMOR-NODE-SOLAR-HMI** is a second wall screen (a 7-inch ESP32-P4 board) for the batteries and inverters as the server knows them: it runs on its real board and reads them from the server.
5. **Deployment and testing**: **ARMOR-DEVOPS** deploys the whole service graph; **ARMOR-SIMULATOR** replays scenarios and repeatable faults without real hardware; **ARMOR-HARDWARE** carries the enclosure design and its bench acceptance matrix.
6. **Ecosystem operations**: **ARMOR-UPDATER** discovers, installs and updates every A.R.M.O.R. repository on a machine, the same atomic-by-verification design as HYDRA-UMC-UPDATER; **ARMOR-DOCS** is the canonical architecture documentation and capability matrix. **ARMOR-STUDIO** can also update the services on the central machine from packages signed with the ecosystem's release key, checking each signature before installing.

## 🔒 Honesty and Safety

A.R.M.O.R. follows the same rule HYDRA-UMC's own dashboard already applies: a claim is real only when it is verified, and every repository says plainly what has and hasn't been run on real hardware yet. Nothing in this ecosystem currently controls mains electricity or physical access; field nodes observe and report, and any future switching capability is designed and reviewed before it is ever enabled.

## 📁 A.R.M.O.R. Project Catalog

### 🧱 Platform Foundation & Contracts
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/ARMOR-COMMON.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑COMMON](https://github.com/JuanenRac/ARMOR-COMMON) | 0.8.3.1 | Message contracts, validators, conformance vectors, generated types, OpenAPI, shared launcher. |
| <img src="icons/repos/ARMOR-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑DOCS](https://github.com/JuanenRac/ARMOR-DOCS) | 0.8.3.3 | Canonical documentation and the capability matrix. |
| <img src="icons/repos/ARMOR-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑UPDATER](https://github.com/JuanenRac/ARMOR-UPDATER) | 0.3.0 | Detects, installs and updates the ecosystem's own repositories (atomic-by-verification, no GITHUB_TOKEN required). |
| <img src="icons/repos/ARMOR-DEVOPS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑DEVOPS](https://github.com/JuanenRac/ARMOR-DEVOPS) | 0.8.0.6 | Compose topology, test-bench installer, backup and restore, TLS profile, own MQTT broker, observation and voice services, admin agent. |
| <img src="icons/repos/ARMOR-SIMULATOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑SIMULATOR](https://github.com/JuanenRac/ARMOR-SIMULATOR) | 0.4.3 | Scenarios and repeatable faults. |

### 📡 Field Nodes
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/ARMOR-NODE-RADAR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑RADAR](https://github.com/JuanenRac/ARMOR-NODE-RADAR) | 0.8.2.3 | ESP32-S3 field-node firmware with decoders for the LD2450, LD2461 and presence sensors, GitHub updates and a live map. |
| <img src="icons/repos/ARMOR-NODE-SOLAR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑SOLAR](https://github.com/JuanenRac/ARMOR-NODE-SOLAR) | 0.8.1.7 | Solar gateway node: ESP32-S3 firmware, panel and protocols of Voltronic / MPP Solar inverters and Pylontech and ANT-BMS batteries. |
| <img src="icons/repos/ARMOR-NODE-ELECTRICAL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑ELECTRICAL](https://github.com/JuanenRac/ARMOR-NODE-ELECTRICAL) | 0.6.9 | Electrical node: firmware with PZEM meters on one serial line, web panel and MQTT, the meters' frames and the switching rules. |
| <img src="icons/repos/ARMOR-NODE-ALARM.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑ALARM](https://github.com/JuanenRac/ARMOR-NODE-ALARM) | 0.6.8 | Alarm node and panel: wired zones, siren, Zigbee devices and the rules of arming, delays, alarm and PIN; it guards without the server. |
| <img src="icons/repos/ARMOR-NODE-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑HMI](https://github.com/JuanenRac/ARMOR-NODE-HMI) | 0.6.3 | Touch panel for the Guition JC1060P470C (ESP32-P4): system state on a wall screen, arm/disarm/acknowledge and push-to-talk voice. |
| <img src="icons/repos/ARMOR-NODE-SOLAR-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑SOLAR‑HMI](https://github.com/JuanenRac/ARMOR-NODE-SOLAR-HMI) | 0.3.6 | Solar touch screen: batteries and inverters on a 7-inch ESP32-P4 wall screen. Runs on its real board, network updates and voice included. |
| <img src="icons/repos/ARMOR-HARDWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑HARDWARE](https://github.com/JuanenRac/ARMOR-HARDWARE) | 0.3.3 | Enclosure designs (the radar corner enclosure; a checked box for the solar, electrical and alarm nodes) and the bench acceptance matrix. |

### 🧠 Core Services
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/ARMOR-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑SERVER](https://github.com/JuanenRac/ARMOR-SERVER) | 0.8.4.7 | Central server: persisted state, users, events, alarms, devices, automations, cameras, signed node updates, notifications and remote access. |
| <img src="icons/repos/ARMOR-SERVER-AI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑SERVER‑AI](https://github.com/JuanenRac/ARMOR-SERVER-AI) | 0.3.9 | Motion-watching service, visual profile selection, explainable fusion policy, engine registry. |
| <img src="icons/repos/ARMOR-VISION.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑VISION](https://github.com/JuanenRac/ARMOR-VISION) | 0.2.2 | Camera zones, masks and detection rules (loitering, one event per visit); no detector model yet. |
| <img src="icons/repos/ARMOR-VOICE-AI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑VOICE‑AI](https://github.com/JuanenRac/ARMOR-VOICE-AI) | 0.4.3 | Offline voice service: fifteen commands in eight languages, the wall panel's spoken turns, arm and disarm confirmed with a signed token. |
| <img src="icons/repos/ARMOR-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NETWORK](https://github.com/JuanenRac/ARMOR-NETWORK) | 0.2.2 | Local network monitor: devices on the network, state of the internet and what changes; it only observes. |

### 💠 Operator Clients
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/ARMOR-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) | 0.8.4.8 | Operations console: alarms, devices, automations, history, PTZ, radar map, solar and electrical menus, node updates and a 2D/3D designer. |
| <img src="icons/repos/ARMOR-ANDROID-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑ANDROID‑CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL) | 0.8.2.1 | Android operator client: arm and disarm, alarms, devices, live radar, solar, history, notifications, voice assistant and node configurator. |
| <img src="icons/repos/ARMOR-IOS-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑IOS‑CONTROL](https://github.com/JuanenRac/ARMOR-IOS-CONTROL) | 0.1.6 | iPhone operator client: status, arming, alarms, alarm panels, cameras and the assistant, in eight languages. |
| <img src="icons/repos/ARMOR-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑WATCH](https://github.com/JuanenRac/ARMOR-WATCH) | 0.0.7 | Minimal watch client: shows the alarm notices the phone sends and confirms an alarm with one tap; no session or keys on the watch. |

---

# ⚡ EH3D FABRICATION SUITE

<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/EH3D_BANNER.svg" alt="EH3D Fabrication Suite Banner" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Desktop%20%7C%20Embedded-blue.svg" alt="Platform">
  <img src="https://img.shields.io/badge/Stack-C%2B%2B%20%7C%20Python%20%7C%20Qt-orange.svg" alt="Stack">
  <img src="https://img.shields.io/badge/Hardware-HYDRA--UMC%20%7C%20Bungard%20%7C%20ESP32-green.svg" alt="Hardware">
</p>

**EH3D Fabrication Suite** is a dedicated, multi-repository software ecosystem tailored for rapid Printed Circuit Board (PCB) prototyping, CAM toolpath preparation, computer vision inspection, Pick & Place (PnP) management, and multi-machine CNC/Laser control. It provides native interoperability with **HYDRA-UMC** hardware nodes (STM32H7 + Jetson Orin NX + Hailo NPU) alongside a workshop machine fleet comprising industrial milling systems (Bungard CCD via ESP32-S3 RS-232 gateways), CNC routers (JuanenCNC), and diode laser engravers (JuanenLaser).

**Updater:** [EH3D-UPDATER](https://github.com/JuanenRac/EH3D-UPDATER) detects, installs and updates the repositories of this ecosystem; [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) does it for all six.

<!-- progress:eh3d -->
`[██████████░░░░░░░░░░] 50%` — Calculated from real data: the maturity and the evidence that each of its 43 repositories declares in its own manifest, plus its published releases, its tests, its green CI and its documentation in eight languages. The 100% milestone is a fully integrated ecosystem operating on real hardware.
<!-- /progress:eh3d -->

<!-- status:eh3d -->
### 🚦 Ecosystem status

Calculated for the whole ecosystem from real data, never typed by hand; a light turns green from 90 % of the repositories, yellow from 60 %, orange from 30 %.

| Area | Status | Progress | Note |
| --- | :---: | --- | --- |
| Software | 🟠 | `█████▎░░░░ 53%` | 23 of 43 repositories are at least functional, by the maturity each declares in its own manifest. |
| Tests | 🟢 | `█████████▏ 91%` | 39 of 43 repositories have automated tests. |
| Continuous integration | 🟢 | `██████████ 100%` | 43 of 43 repositories have the last CI run on the main branch green. |
| Releases | 🟢 | `██████████ 100%` | 43 of 43 repositories have published at least one release. |
| Documentation | 🟢 | `██████████ 100%` | 43 of 43 repositories have the README in the eight languages. |
| Simulation | 🟡 | `███████▉░░ 79%` | 34 of 43 repositories have been checked at least in a simulator. |
| Real hardware | 🔴 | `░░░░░░░░░░ 0%` | 0 of the 17 repositories that depend on hardware have been checked on a bench or in the field; the rest have never run on the real thing. |
| Production | 🔴 | `░░░░░░░░░░ 0%` | 0 of 43 repositories are established or in production. |
<!-- /status:eh3d -->

## 🏗️ How EH3D Fabrication Suite Works

1. **Central Management**: **EH3D-SUITE-LAUNCHER** finds the programs of the suite by their manifests, starts them and manages the unified `.eh3dproj` project file; the discovery of the machines on the network (HYDRA-UMC and ESP32 gateways) and the orchestration of the updates are planned.
2. **CAM Processing Pipeline**: Specialized CAD/CAM tools handle individual fabrication stages:
   - **EH3D-ISOCAM**: Isolation of the copper of Gerber layers with exact offsets and several passes; the copper rubout and the Voronoi strategy are planned.
   - **EH3D-DRILLPRO**: Excellon/NC Drill processing, drill bit tables, and deep hole drilling cycles.
   - **EH3D-ROUTEPRO**: Board edge milling, tab creation, and ramping entry strategies.
   - **EH3D-BUNGARD-GUI**: Modern interface for the Bungard CCD machines: a launcher and a viewer with the plan and isometric views of the job.
   - **EH3D-PHOENIX-LASER**: Raster dithering algorithms and vector power modulation for laser cutting.
   - **EH3D-STENCILCAM**: Pastemask processing for SMD solder paste stencil generation.
3. **Execution & Real-Time Control**: **EH3D-PHOENIX-CNC** drives a machine from one window (jog, zero setting, G-code run, path view; today against a simulated machine) and is the base of the machine-control programs, integrated with **EH3D-SERVER**, which plans and runs drilling and routing jobs through the machine's node, with **EH3D-AUTOLEVEL** for topographic Z-probing and **EH3D-NODE-HMI-GUI** for handheld zero-setting (G54/G55) and jogging.
4. **Edge AI & Inspection**: **EH3D-VISION-STUDIO** leverages HYDRA-UMC's Hailo NPU to perform real-time camera alignment, automatic fiducial detection, and tool wear inspection.
5. **Assembly & Auxiliary Data**: **EH3D-PHOENIX-PNP** manages centroid Pick & Place coordinates and feeders, while **EH3D-TOOL-MANAGER** maintains a unified tool crib database across all CAM modules. **EH3D-NODE-PNP-FEEDER** drives the tape feeders of the machine and **EH3D-NODE-PNP-HEAD** runs the nozzles, vacuum and Z axis of its head (both are scaffolding, tried only against simulators).
6. **3D Printing**: **EH3D-PHOENIX-3DP** prepares 3D prints: it reads STL, OBJ and 3MF models, slices them into G-code with limits that refuse an unsafe temperature, and sends the jobs to Moonraker and OctoPrint printers or through **EH3D-SERVER**; today it has only been tried against simulators.

## 📁 EH3D Fabrication Suite Project Catalog

### 💠 Core Control & Operator Clients
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/EH3D-SUITE-LAUNCHER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑SUITE‑LAUNCHER](https://github.com/JuanenRac/EH3D-SUITE-LAUNCHER) | 0.1.6 | Finds the programs of the suite by their manifests, starts them and keeps the recent projects and the project file (.eh3dproj) with the SHA-256 of its files; the window and the discovery of machines on the network are planned. |
| <img src="icons/repos/EH3D-COMMON.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑COMMON](https://github.com/JuanenRac/EH3D-COMMON) | 0.5.4 | Shared data model: the .eh3dproj project container with integrity checks, machine telemetry types, and the firmware base copied by every ESP32 node. |
| <img src="icons/repos/EH3D-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DOCS](https://github.com/JuanenRac/EH3D-DOCS) | 0.2.1 | Ecosystem documentation, assembly guides, gateway technical specs, and integration manuals. |
| <img src="icons/repos/EH3D-SPEC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑SPEC](https://github.com/JuanenRac/EH3D-SPEC) | 1.1.0 | Specification 1.0 of the `.eh3d` project file: one file for a whole project with a branch per program, with JSON Schemas, conformance vectors and a validator. |
| <img src="icons/repos/EH3D-CORE-LIBS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑CORE‑LIBS](https://github.com/JuanenRac/EH3D-CORE-LIBS) | 0.2.3 | Rust readers for Gerber RS-274X, Excellon drill files and G-code (GRBL, Marlin and PlanetCNC dialects), tolerant of damaged files. |
| <img src="icons/repos/EH3D-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑UPDATER](https://github.com/JuanenRac/EH3D-UPDATER) | 0.1.5 | Detects, installs and updates the ecosystem's own repositories (atomic-by-verification, no GITHUB_TOKEN required). |
| <img src="icons/repos/EH3D-HYDRA-BRIDGE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑HYDRA‑BRIDGE](https://github.com/JuanenRac/EH3D-HYDRA-BRIDGE) | 0.0.6 | Adapter between the EH3D and HYDRA-UMC ecosystems (planned; no code yet). |
| <img src="icons/repos/EH3D-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑SERVER](https://github.com/JuanenRac/EH3D-SERVER) | 0.4.6 | Rust server with a REST and websocket interface: users, machines and jobs (drilling, routing and free G-code, with pause and resume, GRBL machines and the spindle of the machine), planning of the jobs with the DRILLPRO and ROUTEPRO libraries, one job at a time per machine, and updates of itself and of the Studio from GitHub. |
| <img src="icons/repos/EH3D-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑STUDIO](https://github.com/JuanenRac/EH3D-STUDIO) | 0.3.7 | Web client for EH3D-SERVER: machines, jobs (drilling, routing and G-code), the drill head, the fleet and the updates. |


### 💠 Drill/Router/Milling projects:
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/EH3D-DRILLPRO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DRILLPRO](https://github.com/JuanenRac/EH3D-DRILLPRO) | 0.3.5 | Rust re-implementation of the drilling workflow of the classic DOS software for Bungard CCD machines: text-mode interface in eight languages, simulator or real machine. |
| <img src="icons/repos/EH3D-ROUTEPRO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑ROUTEPRO](https://github.com/JuanenRac/EH3D-ROUTEPRO) | 0.3.2 | Rust re-implementation of the routing workflow of the classic DOS software for Bungard CCD machines, from HP-GL plot files: text-mode interface in eight languages, simulator or real machine. |
| <img src="icons/repos/EH3D-BUNGARD-GUI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑BUNGARD‑GUI](https://github.com/JuanenRac/EH3D-BUNGARD-GUI) | 0.4.8 | Modern interface for Bungard CCD machines in 37 languages: a launcher for the classic drilling and routing programs and a viewer of the job on the table with editing (choose, copy, cut, paste, delete, undo), the tool changer of the ATC models and a library of more than 160 board and sheet materials. |
| <img src="icons/repos/EH3D-PHOENIX-CNC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑CNC](https://github.com/JuanenRac/EH3D-PHOENIX-CNC) | 0.3.7 | Shared base of the EH3D machine-control programs: a window that drives a simulated machine with jog pad, zero setting, G-code run and path view, in eight languages. |
| <img src="icons/repos/EH3D-TOOL-MANAGER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑TOOL‑MANAGER](https://github.com/JuanenRac/EH3D-TOOL-MANAGER) | 0.1.9 | Shared tool crib database tracking wear hours, cutting presets, and feeds across all EH3D CAM tools. |


### 💠 Laser projects:
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/EH3D-PHOENIX-LASER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑LASER](https://github.com/JuanenRac/EH3D-PHOENIX-LASER) | 0.2.8 | Laser CAM app for image dithering, raster/vector conversion, and dynamic PWM power control. |


### 💠 CAM projects:
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/EH3D-ISOCAM.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑ISOCAM](https://github.com/JuanenRac/EH3D-ISOCAM) | 0.3.1 | Isolation milling of the copper of a Gerber layer: exact offsets of the copper, several tools and passes, copper rubout, direction and order of the cuts, drills and outline, alignment holes, design rules, solder mask, G-code and HP-GL; the window is planned. |
| <img src="icons/repos/EH3D-CAM-DEBUGGER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑CAM‑DEBUGGER](https://github.com/JuanenRac/EH3D-CAM-DEBUGGER) | 0.1.9 | Checks a G-code program before it reaches a machine: its time with the acceleration of the machine and alerts for rapid moves into the material, moves outside the table, cuts with the spindle off and heads over clamps; the 3D simulation is planned. |


### 💠 Gerber projects:
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/EH3D-GERBERVIEWER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑GERBERVIEWER](https://github.com/JuanenRac/EH3D-GERBERVIEWER) | 0.2.0 | Lightweight CAM inspection tool for Gerber layer alignment and rapid visualization. |


### 💠 Pick&Place projects:
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/EH3D-STENCILCAM.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑STENCILCAM](https://github.com/JuanenRac/EH3D-STENCILCAM) | 0.2.5 | Pastemask conversion utility generating cutting toolpaths for laser and plotter SMD stencil fabrication. |
| <img src="icons/repos/EH3D-PHOENIX-PNP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑PNP](https://github.com/JuanenRac/EH3D-PHOENIX-PNP) | 0.2.8 | Pick and place assembly: KiCad and CSV position files, feeders, and the order of the placements for a head with one to six nozzles; the camera and the control of the machine are planned. |


### 💠 Node projects:
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/EH3D-NODE-BUNGARD.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑BUNGARD](https://github.com/JuanenRac/EH3D-NODE-BUNGARD) | 0.2.0 | ESP32-S3 node for the box of a Bungard CCD machine: RS-232 of its control unit over Ethernet or Wi-Fi, with the machine's lamps and the spindle drive on the same board. |
| <img src="icons/repos/EH3D-NODE-BUNGARD-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑BUNGARD‑HMI](https://github.com/JuanenRac/EH3D-NODE-BUNGARD-HMI) | 0.2.5 | 10.1-inch touch screen on an ESP32-P4 that controls a Bungard CCD machine: the screens of the desktop program, texts in 37 languages, spoken alerts and orders, resuming a stopped job through the server, and a hardware stop that does not go through the screen. |
| <img src="icons/repos/EH3D-NODE-BUNGARD-AUX.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑BUNGARD‑AUX](https://github.com/JuanenRac/EH3D-NODE-BUNGARD-AUX) | 0.1.8 | ESP32-S3 node for the drill head of a Bungard CCD machine: the video of its camera (OV2640 or OV5640) as an IP camera (RTSP and ONVIF), the height of the table measured with a laser, the speed and the temperature of the spindle, and a protect output. |
| <img src="icons/repos/EH3D-NODE-HMI-GUI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑HMI‑GUI](https://github.com/JuanenRac/EH3D-NODE-HMI-GUI) | 0.2.4 | General purpose ESP32-P4/ESP32-C6 Touchscreen 10 inch/mobile manual controller for real-time jogging, zero setting (G54/G55), and E-STOP, in 37 languages. |
| <img src="icons/repos/EH3D-NODE-PNP-FEEDER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑PNP‑FEEDER](https://github.com/JuanenRac/EH3D-NODE-PNP-FEEDER) | 0.0.8 | ESP32-S3 pick-and-place tape feeder node: drives a chain of up to 32 smart feeders over a framed RS-485 bus with pocket, tension and jam detection, and reports to EH3D-SERVER (host-tested core and simulator; firmware not written, nothing connected to hardware). |
| <img src="icons/repos/EH3D-NODE-PNP-HEAD.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑PNP‑HEAD](https://github.com/JuanenRac/EH3D-NODE-PNP-HEAD) | 0.0.8 | ESP32-S3 pick-and-place nozzle head node: Z and rotation axes, vacuum pump and valves with pressure sensing, blow-off, lighting and safety interlocks, reporting to EH3D-SERVER (host-tested core and simulator; firmware not written, nothing connected to hardware). |


### 💠 PHOENIX projects:
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/EH3D-PHOENIX-PCB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑PCB](https://github.com/JuanenRac/EH3D-PHOENIX-PCB) | 0.3.5 | EDA Environment: schematic capture, PCB layout, verification tools, circuit simulation, and specialized modules for SMPS and RF. |
| <img src="icons/repos/EH3D-PHOENIX-CAD.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑CAD](https://github.com/JuanenRac/EH3D-PHOENIX-CAD) | 0.2.6 | Parametric mechanical CAD focused on the design of enclosures, chassis, and thermal heat sinks. |
| <img src="icons/repos/EH3D-PHOENIX-3DP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑3DP](https://github.com/JuanenRac/EH3D-PHOENIX-3DP) | 0.2.2 | Prepares 3D prints: reads STL, OBJ and 3MF models, holds 120 printer profiles, slices into G-code with safe temperature limits and talks to Moonraker, OctoPrint and EH3D-SERVER (tried only on simulators). |
| <img src="icons/repos/EH3D-DESIGN-VERIFIER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DESIGN‑VERIFIER](https://github.com/JuanenRac/EH3D-DESIGN-VERIFIER) | 0.1.1 | Comprehensive engineering verifier for cross-validations and design quality control. |
| <img src="icons/repos/EH3D-VALIDATION-LAB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑VALIDATION‑LAB](https://github.com/JuanenRac/EH3D-VALIDATION-LAB) | 0.1.0 | Testing environment responsible for managing reference use cases and system regression tests. |
| <img src="icons/repos/EH3D-DESIGN-HISTORY.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DESIGN‑HISTORY](https://github.com/JuanenRac/EH3D-DESIGN-HISTORY) | 0.1.0 | Version control system that stores the semantic history and logical evolution of the design. |
| <img src="icons/repos/EH3D-PROJECT-PASSPORT.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PROJECT‑PASSPORT](https://github.com/JuanenRac/EH3D-PROJECT-PASSPORT) | 0.1.1 | Generator of the storable and reproducible technical passport for complete project auditing. |
| <img src="icons/repos/EH3D-COMPONENT-INTELLIGENCE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑COMPONENT‑INTELLIGENCE](https://github.com/JuanenRac/EH3D-COMPONENT-INTELLIGENCE) | 0.0.9 | Advanced technical database enriched with metadata regarding electronic components. |
| <img src="icons/repos/EH3D-MANUFACTURING-PROFILE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑MANUFACTURING‑PROFILE](https://github.com/JuanenRac/EH3D-MANUFACTURING-PROFILE) | 0.1.0 | Profile manager for specific factory machinery capabilities and supplier technical constraints. |
| <img src="icons/repos/EH3D-THERMAL-LAB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑THERMAL‑LAB](https://github.com/JuanenRac/EH3D-THERMAL-LAB) | 0.0.8 | Progressive thermal simulation laboratory directly coupled with the physical design. |
| <img src="icons/repos/EH3D-LAB-BRIDGE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑LAB‑BRIDGE](https://github.com/JuanenRac/EH3D-LAB-BRIDGE) | 0.1.0 | Correlation module serving as a direct bridge between simulation datasets and real laboratory measurements. |
| <img src="icons/repos/EH3D-DESIGN-EXPLORER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DESIGN‑EXPLORER](https://github.com/JuanenRac/EH3D-DESIGN-EXPLORER) | 0.1.1 | Exploration environment for comparing and analyzing design alternatives or branches. |


### 💠 ANDROID/IOS projects:
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/EH3D-ANDROID-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑ANDROID‑CONTROL](https://github.com/JuanenRac/EH3D-ANDROID-CONTROL) | 0.3.4 | Android APP client of EH3D-SERVER: monitoring, preparing jobs (drilling, routing and G-code), resuming stopped jobs and the sensors of the drill head. |
| <img src="icons/repos/EH3D-IOS-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑IOS‑CONTROL](https://github.com/JuanenRac/EH3D-IOS-CONTROL) | 0.3.3 | IOS APP client of EH3D-SERVER: the same as the Android app, as a port of its code (not compiled here). |
| <img src="icons/repos/EH3D-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑WATCH](https://github.com/JuanenRac/EH3D-WATCH) | 0.0.4 | Watch client: shows the state of the machines and only asks to pause their jobs, never an emergency stop; tried against a simulator only. |


### 🛠️ Complementary Tools
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/EH3D-VISION-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑VISION‑STUDIO](https://github.com/JuanenRac/EH3D-VISION-STUDIO) | 0.2.4 | Finds round fiducial marks in an image, turns pixels into millimetres, corrects the distortion of the lens and works out the turn and the shift of a board; the live camera, the neural network and the window are planned. |
| <img src="icons/repos/EH3D-AUTOLEVEL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑AUTOLEVEL](https://github.com/JuanenRac/EH3D-AUTOLEVEL) | 0.2.4 | Topographic height mesh processor (Z-Probing) and G-code interpolation for surface compensation. |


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

**SYNWAVE** is a project for a digital FM and DAB transmitter and exciter: server, web studio, local panel, mobile and watch clients, the signal chain, FPGA, RF and the hardware around them. Frequencies and powers are design targets, not measured results.

**Updater:** [SYNWAVE-UPDATER](https://github.com/JuanenRac/SYNWAVE-UPDATER) (early version) finds, installs and updates the repositories of this ecosystem, and [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) hands over to it. Not every repository has a release yet; on its default channel there is nothing to install for those that have none.

<!-- progress:synwave -->
`[█████████░░░░░░░░░░░] 45%` — Calculated from real data: the maturity and the evidence that each of its 27 repositories declares in its own manifest, plus its published releases, its tests, its green CI and its documentation in eight languages. The 100% milestone is a fully integrated ecosystem operating on real hardware.
<!-- /progress:synwave -->

<!-- status:synwave -->
### 🚦 Ecosystem status

Calculated for the whole ecosystem from real data, never typed by hand; a light turns green from 90 % of the repositories, yellow from 60 %, orange from 30 %.

| Area | Status | Progress | Note |
| --- | :---: | --- | --- |
| Software | 🟠 | `████▊░░░░░ 48%` | 13 of 27 repositories are at least functional, by the maturity each declares in its own manifest. |
| Tests | 🟡 | `███████▊░░ 78%` | 21 of 27 repositories have automated tests. |
| Continuous integration | 🟢 | `██████████ 100%` | 27 of 27 repositories have the last CI run on the main branch green. |
| Releases | 🟢 | `█████████▎ 93%` | 25 of 27 repositories have published at least one release. |
| Documentation | 🟢 | `██████████ 100%` | 27 of 27 repositories have the README in the eight languages. |
| Simulation | 🟡 | `████████▏░ 81%` | 22 of 27 repositories have been checked at least in a simulator. |
| Real hardware | 🔴 | `█▍░░░░░░░░ 14%` | 1 of the 7 repositories that depend on hardware have been checked on a bench or in the field; the rest have never run on the real thing. |
| Production | 🔴 | `░░░░░░░░░░ 0%` | 0 of 27 repositories are established or in production. |
<!-- /status:synwave -->

> [!IMPORTANT]
> **Early development.** The software is being built and tested without hardware. Nothing transmits by default and nothing has run on real hardware.

## 🏗️ How SYNWAVE Is Built

- **Server and clients**: SYNWAVE-SERVER (TypeScript) exposes HTTP, WebSocket and MQTT to the web Studio, the apps and the SDK.
- **Signal chain**: media ingest, encoding, multiplexing and scheduling, then the FPGA stage and RF control with permission to transmit.
- **Hardware**: carrier board, amplifier stages, power supplies and controller firmware are design work, not finished designs.
- **Without hardware**: the devices are simulated.

## 📁 SYNWAVE Project Catalog

### Platform and clients
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-CORE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑CORE](https://github.com/JuanenRac/SYNWAVE-CORE) | 0.0.8 | The shared model of SYNWAVE: the contracts and definitions the other repositories build on. |
| <img src="icons/repos/SYNWAVE-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑DOCS](https://github.com/JuanenRac/SYNWAVE-DOCS) | 0.0.9 | The public documentation of SYNWAVE and the tools that draw the brand and write the README files of every repository. |
| <img src="icons/repos/SYNWAVE-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑SERVER](https://github.com/JuanenRac/SYNWAVE-SERVER) | 0.1.7 | The server of SYNWAVE: the single point that clients talk to for API, state and orchestration. |
| <img src="icons/repos/SYNWAVE-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑STUDIO](https://github.com/JuanenRac/SYNWAVE-STUDIO) | 0.1.7 | The web application to configure and operate SYNWAVE from a computer. |
| <img src="icons/repos/SYNWAVE-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑HMI](https://github.com/JuanenRac/SYNWAVE-HMI) | 0.1.1 | The local console of the equipment, on an ESP32-P4 touch display. |
| <img src="icons/repos/SYNWAVE-HMI-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑HMI‑NETWORK](https://github.com/JuanenRac/SYNWAVE-HMI-NETWORK) | 0.0.1* | The network version of the local screen, on an ESP32-P4 touch display with Ethernet. |
| <img src="icons/repos/SYNWAVE-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑ANDROID](https://github.com/JuanenRac/SYNWAVE-ANDROID) | 0.0.7 | The Android application to supervise and control SYNWAVE from a phone or tablet. |
| <img src="icons/repos/SYNWAVE-IOS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑IOS](https://github.com/JuanenRac/SYNWAVE-IOS) | 0.0.1* | The iPhone application to supervise and control SYNWAVE; not tried on a device. |
| <img src="icons/repos/SYNWAVE-WATCH-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑WATCH‑ANDROID](https://github.com/JuanenRac/SYNWAVE-WATCH-ANDROID) | 0.0.3 | The Wear OS application for alerts and a short status summary on the wrist. |

### Signal and control chain
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-MEDIA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑MEDIA](https://github.com/JuanenRac/SYNWAVE-MEDIA) | 0.0.5 | Media ingest: sources, buffers, resampling and metadata before encoding. |
| <img src="icons/repos/SYNWAVE-ENCODER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑ENCODER](https://github.com/JuanenRac/SYNWAVE-ENCODER) | 0.0.9 | The encoding engines of SYNWAVE, developed by the project. |
| <img src="icons/repos/SYNWAVE-MUX.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑MUX](https://github.com/JuanenRac/SYNWAVE-MUX) | 0.1.2 | Multiplexing per broadcast standard, for FM and DAB. |
| <img src="icons/repos/SYNWAVE-BROADCAST.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑BROADCAST](https://github.com/JuanenRac/SYNWAVE-BROADCAST) | 0.0.5 | Scheduling and coordination of the services on air: profiles, continuity and failover. |
| <img src="icons/repos/SYNWAVE-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑CONTROL](https://github.com/JuanenRac/SYNWAVE-CONTROL) | 0.0.7 | The boundary between the services and the hardware: abstraction, drivers and supervision. |
| <img src="icons/repos/SYNWAVE-FPGA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑FPGA](https://github.com/JuanenRac/SYNWAVE-FPGA) | 0.0.7 | The FPGA design: the real-time part of the signal path and its hardware guards. |
| <img src="icons/repos/SYNWAVE-RF.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑RF](https://github.com/JuanenRac/SYNWAVE-RF) | 0.0.3 | RF control: profiles, permission to transmit, calibration data and telemetry. |
| <img src="icons/repos/SYNWAVE-RF-ANALYZER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑RF‑ANALYZER](https://github.com/JuanenRac/SYNWAVE-RF-ANALYZER) | 0.0.7 | Acquisition and measurement on a coupled sample of the output signal. |

### Hardware and firmware
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-HARDWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑HARDWARE](https://github.com/JuanenRac/SYNWAVE-HARDWARE) | 0.0.1 | The design files of the carrier board: converters, clocks, low-level RF and interlock. |
| <img src="icons/repos/SYNWAVE-PA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑PA](https://github.com/JuanenRac/SYNWAVE-PA) | 0.0.2 | The design of separate FM and DAB power amplifier stages with their filters and cooling. |
| <img src="icons/repos/SYNWAVE-POWER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑POWER](https://github.com/JuanenRac/SYNWAVE-POWER) | 0.0.2 | The design of the power supplies, DC distribution, protections and power-up order. |
| <img src="icons/repos/SYNWAVE-FIRMWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑FIRMWARE](https://github.com/JuanenRac/SYNWAVE-FIRMWARE) | 0.0.3 | The firmware of the controllers inside the modules: amplifier pallets, supplies and auxiliary supervisor. |

### Support
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-OS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑OS](https://github.com/JuanenRac/SYNWAVE-OS) | 0.0.9 | The Linux image of the compute module, with its services, updates and recovery. |
| <img src="icons/repos/SYNWAVE-INFRA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑INFRA](https://github.com/JuanenRac/SYNWAVE-INFRA) | 0.0.2 | Delivery: packaging, signing, component lists, deployment and rollback. |
| <img src="icons/repos/SYNWAVE-TOOLS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑TOOLS](https://github.com/JuanenRac/SYNWAVE-TOOLS) | 0.0.7 | Developer tools: validators, diagnostics, log analysis and laboratory helpers. |
| <img src="icons/repos/SYNWAVE-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑UPDATER](https://github.com/JuanenRac/SYNWAVE-UPDATER) | 0.0.4 | Finds, installs and updates the SYNWAVE repositories; an early version. |
| <img src="icons/repos/SYNWAVE-TEST.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑TEST](https://github.com/JuanenRac/SYNWAVE-TEST) | 0.0.7 | Simulators, conformance vectors and test benches for the whole ecosystem. |
| <img src="icons/repos/SYNWAVE-SDK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑SDK](https://github.com/JuanenRac/SYNWAVE-SDK) | 0.0.7 | Client libraries for programs that use the public API of SYNWAVE. |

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

**NEXUSWAVE** is a project for an analog FM broadcast platform: IP audio, processing, stereo MPX and RDS on the MPX baseband, monitoring and transmitter supervision through field nodes, a server and a web studio. It does not generate or amplify RF.

**Updater:** [NEXUSWAVE-UPDATER](https://github.com/JuanenRac/NEXUSWAVE-UPDATER) (early version) finds, installs and updates the repositories of this ecosystem, and [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) hands over to it. Not every repository has a release yet; on its default channel there is nothing to install for those that have none.

<!-- progress:nexuswave -->
`[██████████▎░░░░░░░░░] 51%` — Calculated from real data: the maturity and the evidence that each of its 25 repositories declares in its own manifest, plus its published releases, its tests, its green CI and its documentation in eight languages. The 100% milestone is a fully integrated ecosystem operating on real hardware.
<!-- /progress:nexuswave -->

<!-- status:nexuswave -->
### 🚦 Ecosystem status

Calculated for the whole ecosystem from real data, never typed by hand; a light turns green from 90 % of the repositories, yellow from 60 %, orange from 30 %.

| Area | Status | Progress | Note |
| --- | :---: | --- | --- |
| Software | 🟡 | `███████▋░░ 76%` | 19 of 25 repositories are at least functional, by the maturity each declares in its own manifest. |
| Tests | 🟢 | `█████████▎ 92%` | 23 of 25 repositories have automated tests. |
| Continuous integration | 🟢 | `██████████ 100%` | 25 of 25 repositories have the last CI run on the main branch green. |
| Releases | 🟢 | `█████████▎ 92%` | 23 of 25 repositories have published at least one release. |
| Documentation | 🟢 | `██████████ 100%` | 25 of 25 repositories have the README in the eight languages. |
| Simulation | 🟡 | `████████▊░ 88%` | 22 of 25 repositories have been checked at least in a simulator. |
| Real hardware | 🔴 | `█▏░░░░░░░░ 11%` | 1 of the 9 repositories that depend on hardware have been checked on a bench or in the field; the rest have never run on the real thing. |
| Production | 🔴 | `░░░░░░░░░░ 0%` | 0 of 25 repositories are established or in production. |
<!-- /status:nexuswave -->

> [!IMPORTANT]
> **Early development.** The software is being built and tested without hardware. No board has been designed and nothing has run on real hardware.

## 🏗️ How NEXUSWAVE Is Built

- **Nodes**: field nodes turn IP audio into stereo MPX with RDS, process audio, monitor the signal and supervise compatible transmitters.
- **Server and clients**: NEXUSWAVE-SERVER (TypeScript) speaks HTTP, WebSocket and MQTT with nodes, the web Studio, the apps and the SDK.
- **Autonomy**: the server is not a single point of failure; each node is meant to keep working without it.
- **Without hardware**: a node simulator writes the messages of the contract.

## 📁 NEXUSWAVE Project Catalog

### Platform foundation and contracts
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-CORE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑CORE](https://github.com/JuanenRac/NEXUSWAVE-CORE) | 0.0.6 | Shared contracts, models and schemas of NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-API.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑API](https://github.com/JuanenRac/NEXUSWAVE-API) | 0.0.7 | Versioned HTTP, WebSocket and MQTT contract of NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-SDK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑SDK](https://github.com/JuanenRac/NEXUSWAVE-SDK) | 0.0.7 | Client libraries of the NEXUSWAVE API. |
| <img src="icons/repos/NEXUSWAVE-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑DOCS](https://github.com/JuanenRac/NEXUSWAVE-DOCS) | 0.0.6 | Documentation, brand and README generator of NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-TEST.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑TEST](https://github.com/JuanenRac/NEXUSWAVE-TEST) | 0.0.4 | Simulators, conformance vectors and benches of NEXUSWAVE. |

### Audio, nodes and hardware
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-AUDIO-DSP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑AUDIO‑DSP](https://github.com/JuanenRac/NEXUSWAVE-AUDIO-DSP) | 0.0.6 | Reusable DSP algorithms and the MPX and RDS engines. |
| <img src="icons/repos/NEXUSWAVE-FIRMWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑FIRMWARE](https://github.com/JuanenRac/NEXUSWAVE-FIRMWARE) | 0.0.7 | Common embedded software of the NEXUSWAVE nodes. |
| <img src="icons/repos/NEXUSWAVE-NODE-IP-MPX.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑IP‑MPX](https://github.com/JuanenRac/NEXUSWAVE-NODE-IP-MPX) | 0.0.8 | IP audio to stereo MPX and RDS. |
| <img src="icons/repos/NEXUSWAVE-NODE-RDS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑RDS](https://github.com/JuanenRac/NEXUSWAVE-NODE-RDS) | 0.0.8 | RDS generation node. |
| <img src="icons/repos/NEXUSWAVE-NODE-AUDIO-PROCESSOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑AUDIO‑PROCESSOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-AUDIO-PROCESSOR) | 0.0.6 | Audio processing and source redundancy node. |
| <img src="icons/repos/NEXUSWAVE-NODE-MONITOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑MONITOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-MONITOR) | 0.0.7 | Audio, MPX and RDS monitor and analyser. |
| <img src="icons/repos/NEXUSWAVE-NODE-TRANSMITTER-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑TRANSMITTER‑CONTROL](https://github.com/JuanenRac/NEXUSWAVE-NODE-TRANSMITTER-CONTROL) | 0.0.6 | Transmitter telemetry, alarms and authorised control. |
| <img src="icons/repos/NEXUSWAVE-HARDWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑HARDWARE](https://github.com/JuanenRac/NEXUSWAVE-HARDWARE) | 0.0.2 | Electronics, mechanics and analog MPX chain. |
| <img src="icons/repos/NEXUSWAVE-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑HMI](https://github.com/JuanenRac/NEXUSWAVE-HMI) | 0.1.0 | Local touch screen of operation. |
| <img src="icons/repos/NEXUSWAVE-HMI-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑HMI‑NETWORK](https://github.com/JuanenRac/NEXUSWAVE-HMI-NETWORK) | 0.0.1* | The network version of the local screen, on an ESP32-P4 touch display with Ethernet. |

### Server and services
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑SERVER](https://github.com/JuanenRac/NEXUSWAVE-SERVER) | 0.1.0 | API server of NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NETWORK](https://github.com/JuanenRac/NEXUSWAVE-NETWORK) | 0.0.3 | Transport, discovery and secure communication. |
| <img src="icons/repos/NEXUSWAVE-MONITORING.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑MONITORING](https://github.com/JuanenRac/NEXUSWAVE-MONITORING) | 0.0.7 | Telemetry and alarm service of the server. |

### Clients and tools
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Description&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-UI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑UI](https://github.com/JuanenRac/NEXUSWAVE-UI) | 0.0.4 | Shared web components and design rules. |
| <img src="icons/repos/NEXUSWAVE-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑STUDIO](https://github.com/JuanenRac/NEXUSWAVE-STUDIO) | 0.1.2 | Web console of NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑ANDROID](https://github.com/JuanenRac/NEXUSWAVE-ANDROID) | 0.0.6 | Remote operation and monitoring on Android. |
| <img src="icons/repos/NEXUSWAVE-IOS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑IOS](https://github.com/JuanenRac/NEXUSWAVE-IOS) | 0.0.1* | Remote operation and monitoring on iPhone; not tried on a device. |
| <img src="icons/repos/NEXUSWAVE-WATCH-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑WATCH‑ANDROID](https://github.com/JuanenRac/NEXUSWAVE-WATCH-ANDROID) | 0.0.3 | State and alarms on a Wear OS watch. |
| <img src="icons/repos/NEXUSWAVE-TOOLS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑TOOLS](https://github.com/JuanenRac/NEXUSWAVE-TOOLS) | 0.0.5 | Test, diagnosis and maintenance utilities. |
| <img src="icons/repos/NEXUSWAVE-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑UPDATER](https://github.com/JuanenRac/NEXUSWAVE-UPDATER) | 0.0.5 | Finds, installs and updates the NEXUSWAVE repositories; an early version. |

---

# 🧰 TOOLS

<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/TOOLS_BANNER.svg" alt="TOOLS ecosystem banner" width="100%">
</p>

Outside the six ecosystems there is a seventh group: independent tools that stand on their own and grow over time.

**Updater:** none of its own; [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) is one of its tools and hands over to the updater of each of the six ecosystems that have one.

<!-- progress:electro-hobby-3d -->
`[██████████░░░░░░░░░░] 50%` — Calculated from real data: the maturity and the evidence that each of its 4 repositories declares in its own manifest, plus its published releases, its tests, its green CI and its documentation in eight languages. The 100% milestone is a fully integrated ecosystem operating on real hardware.
<!-- /progress:electro-hobby-3d -->

<!-- status:electro-hobby-3d -->
### 🚦 Ecosystem status

Calculated for the whole ecosystem from real data, never typed by hand; a light turns green from 90 % of the repositories, yellow from 60 %, orange from 30 %.

| Area | Status | Progress | Note |
| --- | :---: | --- | --- |
| Software | 🟠 | `█████░░░░░ 50%` | 2 of 4 repositories are at least functional, by the maturity each declares in its own manifest. |
| Tests | 🟡 | `███████▌░░ 75%` | 3 of 4 repositories have automated tests. |
| Continuous integration | 🟢 | `██████████ 100%` | 4 of 4 repositories have the last CI run on the main branch green. |
| Releases | 🟢 | `██████████ 100%` | 4 of 4 repositories have published at least one release. |
| Documentation | 🟢 | `██████████ 100%` | 4 of 4 repositories have the README in the eight languages. |
| Simulation | 🟠 | `█████░░░░░ 50%` | 2 of 4 repositories have been checked at least in a simulator. |
| Real hardware | 🟢 | `██████████ 100%` | 2 of the 2 repositories that depend on hardware have been checked on a bench or in the field; the rest have never run on the real thing. |
| Production | 🔴 | `░░░░░░░░░░ 0%` | 0 of 4 repositories are established or in production. |
<!-- /status:electro-hobby-3d -->

## 🧭 What the Tools group covers

The group holds the programs that stand above the ecosystems and need none of them. The **Actions monitor** watches the workflows of every repository on one local page, in a complete edition (with the sentinel) and a lite one, and an AI tool can be connected to either; it also offers the sentinel panels as data, a low-quota mode, a read-only GitHub App and the central panel of this profile as a base line. The **updater of the suite** hands over to the updater of each ecosystem. The dashboard gives the group its own tab with the version, release, CI and tests of each tool, and its progress and status are calculated like those of the other six.

## 📁 TOOLS Project Catalog

| Tool&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | What it is&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/TOOLS-GITHUB-ACTIONS-MONITOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[TOOLS‑GITHUB‑ACTIONS‑MONITOR](https://github.com/JuanenRac/TOOLS-GITHUB-ACTIONS-MONITOR) | 2.2.7 | Watches the GitHub Actions workflows of every repository you own and shows what is red, stuck or waiting on one local page, in eight languages, with metrics for Grafana. |
| <img src="icons/repos/TOOLS-GITHUB-ACTIONS-MONITOR-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[TOOLS‑GITHUB‑ACTIONS‑MONITOR‑ANDROID](https://github.com/JuanenRac/TOOLS-GITHUB-ACTIONS-MONITOR-ANDROID) | 0.1.4 | Android app of the monitor: read the state and the alerts of your own monitor on the phone (preliminary; not tried on a phone yet). |
| <img src="icons/repos/TOOLS-GITHUB-ACTIONS-MONITOR-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[TOOLS‑GITHUB‑ACTIONS‑MONITOR‑WATCH](https://github.com/JuanenRac/TOOLS-GITHUB-ACTIONS-MONITOR-WATCH) | 0.0.2 | Smartwatch (Wear OS) companion of the Android app: a glance at the CI state and the alerts (scaffolding only; nothing built yet). |
| <img src="icons/repos/ELECTRO-HOBBY-3D-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ELECTRO‑HOBBY‑3D‑UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) | 0.2.3 | The one window and command line that hand over to the updater of each ecosystem. |

---

## 🤝 Contributing
Each ecosystem is its own initiative with its own projects. Each project has its own contribution guidelines. Please refer to individual repositories for technical details.

Issue labels are standardized across every HYDRA-UMC repo from [`.github/labels.yml`](.github/labels.yml) in this same repo, synced out by [`.github/workflows/sync-labels.yml`](.github/workflows/sync-labels.yml) - edit that one file to change a label everywhere at once, rather than by hand per repo. Unlike the dashboard below, this list is static (a real GitHub Actions matrix, not dynamic discovery) - a newly added repo needs an entry there too, not just a real `hydra-umc.project.json`.

A live status dashboard covering every public repo of the six ecosystems - each one discovered by its own manifest (`hydra-umc.project.json`, `urtc.project.json`, `armor.project.json`, `eh3d.project.json`, `synwave.project.json`, `nexuswave.project.json`, plus `electro-hobby-3d.project.json` for the cross-ecosystem repos), read straight from each repo's own default branch with no fixed list - is regenerated by [`.github/workflows/build-dashboard.yml`](.github/workflows/build-dashboard.yml) immediately when a project pushes (each repo's own `dashboard-dispatch.yml`) and, as a safety net, twice an hour, and served from `docs/` via GitHub Pages: **[juanenrac.github.io/JuanenRac](https://juanenrac.github.io/JuanenRac/)**. It shows stack, deploy target and current version, a real maturity classification per project (scaffolding / functional / established / production, each decided from that project's own CHANGELOG - see [`HYDRA-UMC-UPDATER/registry.py`](https://github.com/JuanenRac/HYDRA-UMC-UPDATER/blob/main/src/hydra_umc_updater/registry.py)), its role (API / UI / CLI / firmware / library / service / tool), a family/parent-child tree and per-project notes on what is implemented today. [`ecosystem-catalog.json`](ecosystem-catalog.json) lists those ecosystems and their manifests in one place, and the dashboard build refuses to run if the two ever disagree.

The **Code** tab of the dashboard shows the lines of code, comments, tests and documentation of every repository, with stacked bars of code, tests and documentation, the mix of programming languages, a daily history and a table that can be sorted and filtered by repository, ecosystem and type. Its **Changes** view reads the CHANGELOG of every repository: versions, entries, the kind of each entry (fix, added, security, documentation...) decided by words that can be edited, the pace of the tags of GitHub, a ranking, the entries of each version and an export of the table as CSV or JSON. [`.github/workflows/code-stats.yml`](.github/workflows/code-stats.yml) counts everything once a day on shallow clones with [`scripts/code_stats.py`](scripts/code_stats.py) and the rules of [`code-stats-config.json`](code-stats-config.json); see [`docs/CODE_STATS.md`](docs/CODE_STATS.md). The lines are counted for seven groups: the six ecosystems and Tools (the Actions monitor and the updater of the suite), which is also a filter and a series of the charts.

The dashboard says what it covers and does not stop when GitHub refuses a read. Next to the ecosystem counters a card gives the public repositories of the owner, how many the page lists and how many have no manifest (the **Unclassified** card names them), and a notice lists the repositories that are new, archived or gone since the last page. Its reads of the GitHub API are saved: a repository that was not pushed since its last read is not read again, an unchanged answer (ETag) costs no quota, and when the quota is spent or GitHub does not answer, the page keeps the last good answer, marked with its age, instead of failing the build ([`docs/GITHUB_READS.md`](docs/GITHUB_READS.md)). What a red build is has one definition, [`scripts/ci_rules.py`](scripts/ci_rules.py), tested on the same cases as the local Actions monitor ([`docs/CI_RED_CONTRACT.md`](docs/CI_RED_CONTRACT.md)).

The **Builds** tab adds the speed of the workflows (p50 and p95 of the successful runs), the time a run waits in the queue and the workflows that fail and then pass on the very same commit, with the same definitions as the local Actions monitor. The **Scripts** tab adds the findings of a workflow linter with the three levels of the monitor (information, warning, error), counted per ecosystem, type and rule; its five rules can be switched off or given another level in `code-stats-config.json`; the summary shows the **Tools** group (the Actions monitor and the updater of the suite) with the version of each tool, a progress bar and a filter, and the badge of the profile counts the six ecosystems plus Tools. The time in the queue is that of the whole run (from its creation to its start), not of each job as in the local monitor, so that no extra read of the API is needed.

## 🧭 GitHub Collaboration

The [GitHub collaboration model](docs/GITHUB_COLLABORATION.md) defines one central Wiki, one ecosystem Project, Discussions scope, release criteria and the shared automation boundary. The centrally maintained [issue forms](.github/ISSUE_TEMPLATE/) and [pull-request template](.github/PULL_REQUEST_TEMPLATE.md) make software, hardware-validation and documentation work traceable without duplicating project manuals.

The community-health workflow is intentionally manual and dry-run by default. Once `COMMUNITY_HEALTH_SYNC_TOKEN` is configured, it can copy only these managed templates to every repository that publishes a HYDRA-UMC manifest; it never deletes a project-specific template.

**Copyright (C) 2026 JuanenRac (Electro Hobby 3D)** - GPL-3.0 License.
