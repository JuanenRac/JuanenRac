<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/ELECTRO_HOBBY_3D_BANNER.svg" alt="Electro Hobby 3D Banner" width="100%">
</p>

# Electro Hobby 3D 🤖🚀

<p align="center">
  <a href="README.md">🇺🇸 English</a> |
  <a href="README\_spa.md">🇪🇸 Español</a> |
  <a href="README\_fra.md">🇫🇷 Français</a> |
  <a href="README\_ita.md">🇮🇹 Italiano</a> |
  <b>🇩🇪 Deutsch</b> |
  <a href="README\_zho.md">🇨🇳 简体中文</a> |
  <a href="README\_jpn.md">🇯🇵 日本語</a> |
  <a href="README\_por.md">🇵🇹 Português</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0-blue.svg" alt="License GPL 3.0">
  <img src="https://img.shields.io/badge/Hardware-CERN%20OHL--S-orange.svg" alt="Hardware CERN OHL">
  <img src="https://img.shields.io/badge/Ecosystems-6%20%2B%20Tools-00E5FF.svg" alt="Sechs Ökosysteme und die Werkzeug-Gruppe">
</p>

Sechs unabhängige Ingenieur-Ökosysteme, ein Autor. **HYDRA-UMC** ist eine mehrschichtige industrielle Robotikplattform, die von Echtzeit-Firmware bis hin zu kognitiver KI reicht. **URTC** ist sein universelles Roboter-Werkzeug-Subsystem: Echtzeit-Firmware und Desktop-/Web-Tools für den Endeffektor eines Roboters, entwickelt als eigenständiges Produkt mit unabhängiger Versionierung und Wartungstools. **A.R.M.O.R.** ist ein separates, öffentliches Perimetersicherheits- und Heimautomatisierungs-Ökosystem – Radardraumerfassung, Solar- und Stromüberwachung sowie ein zentraler Koordinator mit Web- und Mobilclients. **EH3D Fabrication Suite** ist ein integriertes Software-Ökosystem für Leiterplatten-Prototyping, CAM-Verarbeitung, Computer-Vision-Inspektion, Pick-\&-Place-Management und CNC-/Laser-Steuerungsschnittstellen, das mit HYDRA-UMC-Hardware und spezialisierten Werkstattmaschinen verbunden ist. **SYNWAVE** und **NEXUSWAVE** sind zwei Rundfunk-Ökosysteme in ihrer ersten Phase: SYNWAVE für digitale FM- und DAB-Sender, NEXUSWAVE für analogen FM-Rundfunk auf dem MPX-Basisband. Beide sind noch Gerüste, und nichts davon wurde auf echter Hardware erprobt.


## 🚦 Projektstatus

Jede Zeile ist ein Teil dieses Repositorys, und die Ampel sagt, wie weit er heute ist. Sie beruht auf dem, was das Repository zeigen kann (Tests, Builds, Läufe), nicht auf dem, was geplant ist.

🟢 Fertig und überprüft · 🟡 Funktioniert, mit bekannten Grenzen · 🟠 Teilweise fertig oder noch nicht überprüft · 🔴 Nicht gemacht oder funktioniert nicht

| Bereich | Stand | Was das hier bedeutet |
|---|---|---|
| Dashboard und Überwachung | 🟡 | GitHub Actions baut das Status-Dashboard neu, wenn sich sein eigener Code ändert oder jemand den Build startet. Kein Ablauf läuft zeitgesteuert: CI-Überwachung, Gesundheitsmatrix, Linkprüfung und Release-Übersicht laufen nur von Hand. |
| Tests | 🟢 | 965 Tests bestehen (`python -m unittest discover -s tests`): der Katalog, die Überwachung, die Banner, die Roadmap-Vorbefüllung der sieben Boards (HYDRA-UMC, URTC, A.R.M.O.R., EH3D, SYNWAVE, NEXUSWAVE und Tools), der Gleichstand der README und das Dashboard (seine Tabs, Diagramme, der Wächter und die sieben Gruppen auf gleicher Stufe). |
| Katalog und Versionen | 🟢 | Version (die zuletzt veröffentlichte Release; `*` kennzeichnet die Manifestversion eines Repositorys ohne Release) und Beschreibung jeder Projekttabelle werden von Skripten gefüllt, und das CI schlägt fehl, wenn eines davon abweicht. |
| Fortschrittsbalken | 🟢 | Der Prozentwert jedes Ökosystems wird von `scripts/ecosystem_progress.py` aus der Reife und dem Nachweis berechnet, die jedes Repository in seinem eigenen Manifest angibt, dazu seine veröffentlichten Versionen, Tests, grünes CI und Dokumentation in acht Sprachen, und mit dem Dashboard erneuert; der 100%-Meilenstein bleibt ein vollständig integriertes Ökosystem auf echter Hardware. |
| Gleichstand in acht Sprachen | 🟢 | Die acht README-Dateien behalten dieselben Abschnitte, dieselben GitHub-Links und dieselbe Zahl von Tabellenzeilen, und ein Test schlägt fehl, wenn eine davon abweicht. |
| Echte Hardware | 🟢 | Nicht zutreffend: Dieses Repository enthält das Profil und seine Automatisierung, nichts hier läuft auf Hardware. |
| Dokumentation | 🟢 | README in acht Sprachen mit den sechs Ökosystemen, die Anleitung zur Zusammenarbeit auf GitHub und die Community-Dateien. |

**Auf echter Hardware erprobt, über die Zählung der Statustabellen hinaus:** HYDRA-UMC wurde am Prüfstand erprobt, nicht im täglichen Gebrauch. Die Firmware und die Werkzeuge von URTC wurden auf einer STM32F303-Platine erprobt. Die Android-App des Monitors wurde auf einem echten Telefon benutzt. Nicht erprobt oder nicht bestätigt: iOS und Hailo. Keine selbst entworfene Leiterplatte wurde bestückt, und nichts ist zertifiziert.

## 🧭 Über Electro Hobby 3D und seinen Updater

**Electro Hobby 3D** ist die Werkstatt von JuanenRac: Elektronik, Robotik und Software, die an einem Ort entworfen, gebaut, programmiert und getestet werden. Jedes Repository beschreibt sich mit einem Manifest, hat seine eigene Dokumentation und sagt, was auf echter Hardware erprobt wurde und was nicht.

[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) ist **der Updater der sechs Ökosysteme, die einen haben**: ein Fenster und eine Befehlszeile, die an den Updater des jeweiligen Ökosystems übergeben; diese entdecken, installieren und aktualisieren dessen Repositories. Jedes Ökosystem unten nennt seinen eigenen.

| Ökosystem | Was es ist | Updater |
|---|---|---|
| **HYDRA-UMC** | Industrierobotik und Maschinensteuerung, von der Echtzeit-Firmware bis zur kognitiven KI | [HYDRA-UMC-UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER) |
| **URTC** | Firmware und Werkzeuge für die Endeffektoren eines Roboters | [URTC-UPDATER](https://github.com/JuanenRac/URTC-UPDATER) |
| **A.R.M.O.R.** | Perimeterschutz und Hausautomation | [ARMOR-UPDATER](https://github.com/JuanenRac/ARMOR-UPDATER) |
| **EH3D Fabrication Suite** | Leiterplatten-Prototyping, CAM, CNC und Laser, Pick and Place | [EH3D-UPDATER](https://github.com/JuanenRac/EH3D-UPDATER) |
| **SYNWAVE** | Digitaler FM- und DAB-Sender mit Exciter | [SYNWAVE-UPDATER](https://github.com/JuanenRac/SYNWAVE-UPDATER) |
| **NEXUSWAVE** | Plattform für analogen FM-Rundfunk auf dem MPX-Basisband | [NEXUSWAVE-UPDATER](https://github.com/JuanenRac/NEXUSWAVE-UPDATER) |

Eine siebte Gruppe, **Werkzeuge (Tools)**, hat unten einen eigenen Abschnitt.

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

Willkommen im **HYDRA-UMC-Ökosystem**, einer mehrschichtigen industriellen Robotikplattform, die von hardwarenaher Echtzeit-Firmware bis hin zu kognitiver KI auf hoher Ebene reicht. Diese Organisation beherbergt viele spezialisierte Projekte, die für die Automatisierung von Mikrofabriken und Schwarmrobotik perfekt synchronisiert arbeiten.

**Updater:** [HYDRA-UMC-UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER) erkennt, installiert und aktualisiert die Repositories dieses Ökosystems; [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) tut das für alle sechs.

## 📈 Ökosystem-Fortschritt

<!-- progress:hydra-umc -->
`\[████████████░░░░░░░░] 60%` — Aus realen Daten berechnet: die Reife und der Nachweis, die jedes seiner 59 Repositories in seinem eigenen Manifest angibt, dazu seine veröffentlichten Versionen, seine Tests, sein grünes CI und seine Dokumentation in acht Sprachen. Der 100%-Meilenstein ist ein vollständig integriertes Ökosystem auf echter Hardware.
<!-- /progress:hydra-umc -->

<!-- status:hydra-umc -->
### 🚦 Status des Ökosystems

Für das gesamte Ökosystem aus realen Daten berechnet, nie von Hand; eine Ampel wird ab 90 % der Repositories grün, ab 60 % gelb und ab 30 % orange.

| Bereich | Status | Fortschritt | Hinweis |
| --- | :---: | --- | --- |
| Software | 🟢 | `█████████▊ 97%` | 57 von 59 Repositories sind mindestens funktionsfähig, nach der Reife, die jedes in seinem eigenen Manifest angibt. |
| Tests | 🟢 | `██████████ 100%` | 59 von 59 Repositories haben automatische Tests. |
| Kontinuierliche Integration | 🟢 | `██████████ 100%` | 59 von 59 Repositories haben den letzten CI-Lauf auf dem Hauptzweig grün. |
| Veröffentlichte Versionen | 🟢 | `██████████ 100%` | 59 von 59 Repositories haben mindestens eine Version veröffentlicht. |
| Dokumentation | 🟢 | `██████████ 100%` | 59 von 59 Repositories haben die README in den acht Sprachen. |
| Simulation | 🟢 | `██████████ 100%` | 59 von 59 Repositories wurden mindestens in einem Simulator geprüft. |
| Echte Hardware | 🔴 | `█▎░░░░░░░░ 13%` | 5 der 38 Repositories, die von Hardware abhängen, wurden auf dem Prüfstand oder im Feld geprüft; der Rest lief nie mit der echten Ausrüstung. |
| Produktion | 🔴 | `▊░░░░░░░░░ 8%` | 5 von 59 Repositories sind etabliert oder im Produktivbetrieb. |
<!-- /status:hydra-umc -->

> \[!IMPORTANT]
> 🛠️ \*\*Projekt pausiert — physische Hardware wird gebaut.\*\* Die aktive Entwicklung ruht, während die physische Robotikzelle (Rahmen, Verkabelung, die echten Jetson Orin NX- und STM32H757-Platinen) real aufgebaut wird. So hat die nächste Arbeitsphase echte Hardware zum Ausführen und Validieren, anstatt nur eines Balkens, der nach oben geht. Die Arbeit wird fortgesetzt, sobald dieser Aufbau steht.

\---

## 🚀 Hauptmerkmale und Skalierbarkeit

* **Multi-Roboter-Skalierbarkeit**: Unterstützt bis zu 8 verteilte Robotereinheiten (derzeit 3, 4, 5 und 6 DOF; Skalierung auf 7, 8, 9 DOF und Dual-Robot-Architekturen in zukünftigen Versionen).
* **Erweiterbare lokale Achsstufe**: Die HYDRA-UMC-Hauptplatine nimmt in ihren drei PCIe-Steckplätzen steckbare Achskarten (TMC5160-Treiber über SPI) auf und bildet so eine **lokale 6-Achsen-Stufe** für Hilfsaufgaben, etwa Zweitroboter, ATC-Revolver (automatischer Werkzeugwechsler), Förderband-Synchronisation oder XYZ-Tischportale.

\---

## 🏗️ Ökosystem-Architektur

Das v1.1-Ökosystem ist eine geschichtete Produktplattform: Es baut auf etablierter Linux- und Raspberry Pi-Technologie auf, anstatt ein neues Betriebssystem zu entwickeln oder Hersteller-APIs zu ersetzen.

1. **Plattformbasis**: Ein NVIDIA-Jetson-Orin-NX-16-GB-Host führt Linux und die Standarddienste aus; das Raspberry Pi CM5 mit Raspberry Pi OS ARM64 ist die Pilotplattform auf dem Prüfstand, die HYDRA-UMC-OS heute paketiert.
2. **Plattform und Verträge**: **HYDRA-UMC-OS** verpackt reproduzierbare Profile, Dienste, Diagnosen und Updates auf Raspberry Pi OS; **HYDRA-UMC-SDK** veröffentlicht versionierte Verträge, Thin Clients und Konformitätstests.
3. **Echtzeitausführung**: Die **HYDRA-UMC**-Firmware verwaltet Bewegungslimits, Watchdogs und sicheren Stopp auf STM32H757/MCU; das Werkzeug selbst und seine eigene Echtzeit-Autorität über den Endeffektor gehören zum separaten **URTC**-Ökosystem unten.
4. **Koordination und Betrieb**: Serverdienste, Auftragsdisposition, Telemetrie und Konfiguration koordinieren Geräte, ohne die MCU-Sicherheitsgrenze zu umgehen.
5. **Bedienerschnittstellen**: Studio-, Suite-, DSI-, Web-, Desktop-, Mobil- und CLI-Clients verwenden die SDK-Verträge.
6. **Wahrnehmung und Intelligenz**: Vision-, Hailo- und kognitive Dienste schlagen Beobachtungen oder Pläne vor; sie haben keine physische Sicherheitsautorität.
7. **Ingenieurwesen, Industrie und Daten**: Digitaler Zwilling, HIL/Physik, OPC-UA/MQTT/MTConnect-Gateways und Datendienste validieren und integrieren das System.

Beginnen Sie für Implementierungsanleitungen mit der öffentlichen Architektur- und Servicedokumentation in **HYDRA-UMC-OS** und verwenden Sie dann die Verträge und Konformitätsregeln in **HYDRA-UMC-SDK**. Die MCU-Sicherheitsautorität wird bei jedem Ablauf gewahrt.

\---

## 🛠️ Technologiestack und Tools

Das Ökosystem nutzt einen modernen, leistungsstarken Stack für mission-critical Zuverlässigkeit:

### 💠 Eingebettet und Echtzeit (Ausführung)

* **Mikrocontroller**: STM32H757 (Cortex-M7 480 MHz + Cortex-M4 240 MHz), STM32G474 (170MHz), STM32F303.
* **Frameworks**: FreeRTOS (AMP-Modus), CMSIS-DSP, STM32 HAL/LL.
* **Protokolle**: FDCAN (1Mbps/5Mbps), CAN-OTA, SPI (H757 ↔ Jetson), I2C, UART.
* **Kinematik**: S-Kurven-Profilgenerierung, Echtzeit-Inverskinematik (IK).

### 🧠 Edge KI und Wahrnehmung (Intelligenz)

* **Beschleuniger**: NVIDIA Jetson Orin NX 16 GB (100 TOPS), Hailo-8 (26 TOPS) für 8x Kameravision.
* **Modelle**: YOLOv10 (Erkennung), OpenVLA (Aktion), Whisper (Sprache), Llama-3 (Schlussfolgerung).
* **Zwischenknoten**: gRPC über Protobuf und High-Speed-SPI-DMA-Metadatenaustausch.

### 🌐 Backend und Koordination (Koordination)

* **Runtimes**: Node.js 20+ (API), Rust 1.80+ (Orchestrator), Go (CLI).
* **Infrastruktur**: Express, Fastify, Socket.io (WebSocket), gRPC.
* **Datenbank**: InfluxDB/TimescaleDB (Telemetrie), Redis (Status), SQLite.

### 💻 Dashboards und Benutzeroberfläche (Schnittstelle)

* **Web**: React 19, Vite, Three.js (3D-Ansichtsfenster), Tailwind CSS.
* **Nativ**: Python 3.12/PySide6 (Suite), Kotlin (Android Nativ), Flutter 3.x (iOS \& DSI).

\---

## 📋 Systemanforderungen

* **Rechenknoten**: NVIDIA Jetson Orin NX 16 GB mit NVMe-/eMMC-Speicher.
* **KI-Hardware**: Hailo-8 M.2-Module (Key M).
* **Feldbus**: Gigabit-Ethernet für LAN und FDCAN (ISO 11898-1:2015) für Aktoren.
* **Client-Betriebssystem**: Android 10+, iOS 15+, Windows 10/11 (High-DPI), Ubuntu 22.04 LTS.

\---

## 🔒 Industrielle Sicherheit

* **E-STOP-Schicht**: Fest verdrahtete Notfallleitung + Prioritäre CAN-Notfall-Frames (<1ms).
* **KI-Sicherheit**: 3D-Sicherheitszonen mit automatischem Motor-Drehmoment-Stopp bei menschlichem Eindringen.
* **Cybersicherheit**: JWT-basierte zustandslose Authentifizierung + mTLS für sicheren Zwischenknotenverkehr.
* **Integrität**: Nichtflüchtiges F-RAM für Werkzeuglebenszyklus-Audit und Statuswiederherstellung.

\---

## 🔧 Hardware-Hacking: Bauen Sie Ihren eigenen Carrier

Die Robot-Controller-Platine trägt ein Modul **NVIDIA Jetson Orin NX 16 GB** auf einem eigenen Steckverbinder, per SPI mit dem STM32H757 verbunden, der der Master dieser Verbindung ist; das **Raspberry Pi CM5**, dessen doppelter Hirose-DF40-Steckverbinder eine feste, offizielle, öffentliche Pinbelegung hat (Tabelle 5 des CM5-Datenblatts von Raspberry Pi), bleibt der Pilotweg auf dem Prüfstand. Ein kompatibles Trägerboard von Dritten ist ein realistisches, erreichbares Projekt und keine Reverse-Engineering-Übung:

* **Hier beginnen**: [`HYDRA-UMC/docs/PINOUT\_CM5\_CARRIER.TXT`](https://github.com/JuanenRac/HYDRA-UMC/blob/main/docs/PINOUT_CM5_CARRIER.TXT) – welche der festen Pins des CM5 diese Platine tatsächlich verwendet (Ethernet, die 2 nativen USB3 SuperSpeed PHYs, die CM5-seitige Lüfter-Stiftleiste) und warum, nach Funktion aus der offiziellen Pinbelegungstabelle neu geordnet.
* **Der einfache Einstieg**: Die standardmäßige **Raspberry Pi 40-Pin-GPIO-Stiftleiste** (dasselbe „B+“-Layout, unverändert seit 2014) ist auf dieser Platine genau wie bei jedem Raspberry Pi herausgeführt – bestehende RPi-HATs und GPIO-Tools funktionieren unverändert. Einige Positionen, die die STM32-Verbindung dieser Platine bereits verwendet, sind aufgedruckt/vermerkt, damit Sie wissen, welche übersprungen werden müssen.
* **Weitergehen**: [`docs/architecture.md`](https://github.com/JuanenRac/HYDRA-UMC/blob/main/docs/architecture.md) beschreibt, wie der Jetson Orin NX, das „Kinematic Brain“ STM32H757 und der „Robot Controller“ STM32G474 miteinander sprechen (die SPI-Verbindung mit der H757 als Master, FDCAN1 und die CM7↔CM4-IPC-Mailbox) – die Schicht, die ein Carrier-Redesign erhalten muss, wenn es mit der Firmware dieses Projekts kompatibel bleiben soll.
* Jedes Pinbelegungsdokument gibt klar an, ob es **BESTÄTIGT** (direkt aus einer offiziellen Datenblatttabelle übernommen) oder **VGESCHLAGEN** ist (die eigene Routing-Wahl dieses Projekts, offen für eine andere auf einem abgeleiteten Carrier) – lesen Sie diese Statuszeile, bevor Sie eine Signalzuordnung als fest betrachten.

Dies ist kein geführtes Tutorial (es gibt keinen einzigen „richtigen“ Carrier für jeden Anwendungsfall) – es ist das reale Referenzmaterial, das ein erfahrener Hardwaredesigner benötigt, um von einer bekannten, guten Pin-Map anstelle eines reinen Datenblatts aus zu starten.

\---

## 📁 HYDRA-UMC Projektkatalog

Neu im Ökosystem? `./starter-kit.sh` (oder `starter-kit.bat` unter Windows) klont 13 Kern-Repositories – ein handverlesenes Startset – als Geschwister in einem Verzeichnis: das Standardlayout, das jedes skriptübergreifende Repo hier bereits voraussetzt. Ein zweites Argument klont stattdessen ein ganzes Ökosystem, das live anhand seines Manifests entdeckt wird: `hydra-umc`, `urtc`, `armor`, `eh3d` oder `all` (zum Beispiel `./starter-kit.sh \~/work armor`). Ein erneutes Ausführen ist sicher: Bereits geklonte Elemente bleiben unverändert. Von dort aus kann der Updater jedes Ökosystems – oder [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) für alle vier – Versionen überprüfen und jedes andere Projekt erstellen/aktualisieren.

### 🧱 Plattform-Grundlage und Verträge

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-OS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OS](https://github.com/JuanenRac/HYDRA-UMC-OS)|0.7.2|Plattformschicht auf Raspberry Pi OS für das CM5: Profile, Konfiguration, Diagnose, Dienste und Updates; keine neue Distribution.|
|<img src="icons/repos/HYDRA-UMC-SDK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SDK](https://github.com/JuanenRac/HYDRA-UMC-SDK)|0.8.0.2|Geteilte versionierte Verträge, Thin Clients und Konformitätstests für Dienste, Benutzeroberflächen und CM5-Adapter; ersetzt keine Hersteller-APIs.|
|<img src="icons/repos/HYDRA-UMC-CONNECTOR-HUB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑CONNECTOR‑HUB](https://github.com/JuanenRac/HYDRA-UMC-CONNECTOR-HUB)|0.2.4|Deklaratives Register und Validator für Adapter-Manifeste von Konnektoren externer Maschinen.|

### 💠 Kernsteuerung und Bediener-Clients

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC](https://github.com/JuanenRac/HYDRA-UMC)|0.3.7|Kern-Bewegungssteuerungs-Firmware für STM32H757/G474 mit S-Kurven-Kinematik.|
|<img src="icons/repos/HYDRA-UMC-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SERVER](https://github.com/JuanenRac/HYDRA-UMC-SERVER)|0.8.4.0|Headless Node.js-API und WebSocket-Backend für die robotergestützte Orchestrierung.|
|<img src="icons/repos/HYDRA-UMC-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑STUDIO](https://github.com/JuanenRac/HYDRA-UMC-STUDIO)|0.8.3.2|Fortgeschrittenes React-basiertes Web-Dashboard zur 3D-Roboterüberwachung und -steuerung.|
|<img src="icons/repos/HYDRA-UMC-STUDIO-KIT.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑STUDIO‑KIT](https://github.com/JuanenRac/HYDRA-UMC-STUDIO-KIT)|0.0.7|Gemeinsames TypeScript-Kit der HYDRA-UMC-Webclients: Sitzung, HTTP-Client, Verbindungsverlauf, Einstellungen und Rundgänge.|
|<img src="icons/repos/HYDRA-UMC-SUITE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SUITE](https://github.com/JuanenRac/HYDRA-UMC-SUITE)|0.8.1.5|Leistungsstarke Python/Qt-Desktop-Anwendung für die Industrieautomation.|
|<img src="icons/repos/HYDRA-UMC-DSI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DSI](https://github.com/JuanenRac/HYDRA-UMC-DSI)|0.4.4|Dedizierte Flutter-basierte Touch-Schnittstelle für 7"-Industrieprodukte (CM5).|
|<img src="icons/repos/HYDRA-UMC-ANDROID-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑ANDROID‑CONTROL](https://github.com/JuanenRac/HYDRA-UMC-ANDROID-CONTROL)|0.8.1.5|Native Kotlin-Mobil-App mit biometrischem Login für die Fernverwaltung von Robotern.|
|<img src="icons/repos/HYDRA-UMC-IOS-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑IOS‑CONTROL](https://github.com/JuanenRac/HYDRA-UMC-IOS-CONTROL)|0.4.2|Flutter-Mobil-App für iOS/iPadOS mit Echtzeit-WebSocket-Synchronisierung.|
|<img src="icons/repos/HYDRA-UMC-EDITOR-URDF.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑EDITOR‑URDF](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-URDF)|0.2.5|Grafischer URDF-Editor zum Validieren und Hochladen von Robotermodellen in den Katalog.|
|<img src="icons/repos/HYDRA-UMC-EDITOR-STL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑EDITOR‑STL](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-STL)|0.2.5|Desktop-STL-Modell-Editor – Transformieren, Ersetzen, Entfernen und Hinzufügen realer Teile im gemeinsamen Modellkatalog.|
| <img src="icons/repos/HYDRA-UMC-MESHES.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑MESHES](https://github.com/JuanenRac/HYDRA-UMC-MESHES) | 0.1.4 | Gemeinsame 3D-Netze (STL und GLB) der Desktop- und Web-Apps, einmal als Release-Paket mit Prüfsummen veröffentlicht. |

### 👁️ Vision-KI-Knoten (Optimiert für Hailo-8)

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-VISION-NODE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VISION‑NODE](https://github.com/JuanenRac/HYDRA-UMC-VISION-NODE)|0.2.7|Hochgeschwindigkeits-Wahrnehmungsknoten für 8 gleichzeitige USB 3.0-Kameraströme.|
|<img src="icons/repos/HYDRA-UMC-VISION-STREAMER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VISION‑STREAMER](https://github.com/JuanenRac/HYDRA-UMC-VISION-STREAMER)|0.2.9|Optimierte GStreamer/MediaMTX-Pipeline für die industrielle Videoübertragung.|
|<img src="icons/repos/HYDRA-UMC-DETECTION-HEF.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DETECTION‑HEF](https://github.com/JuanenRac/HYDRA-UMC-DETECTION-HEF)|0.2.5|Bibliothek hardwarebeschleunigter YOLO-Modelle für SMD- und Bauteil-QS.|
|<img src="icons/repos/HYDRA-UMC-SAFETY-ZONES.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SAFETY‑ZONES](https://github.com/JuanenRac/HYDRA-UMC-SAFETY-ZONES)|0.3.0|Echtzeit-KI-Einbrucherkennung für den Schutz des Roboter-Arbeitsvolumens.|
|<img src="icons/repos/HYDRA-UMC-VISUAL-SERVOING-API.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VISUAL‑SERVOING‑API](https://github.com/JuanenRac/HYDRA-UMC-VISUAL-SERVOING-API)|0.2.9|Bildbasiertes kinematisches Feedback für eine Posenkorrektur im Submillimeterbereich.|

### 🧠 Kognitiver KI-Knoten (Optimiert für Jetson Orin NX)

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-COGNITIVE-NODE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑COGNITIVE‑NODE](https://github.com/JuanenRac/HYDRA-UMC-COGNITIVE-NODE)|0.2.5|Semantischer Argumentationsknoten für logische Missionsplanung und Sprachsteuerung.|
|<img src="icons/repos/HYDRA-UMC-VLA-ENGINE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VLA‑ENGINE](https://github.com/JuanenRac/HYDRA-UMC-VLA-ENGINE)|0.2.8|Vision-Language-Action-Modellimplementierung für komplexe Aufgabenabläufe.|
|<img src="icons/repos/HYDRA-UMC-VOICE-UI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VOICE‑UI](https://github.com/JuanenRac/HYDRA-UMC-VOICE-UI)|0.2.9|Lokale, private STT/TTS-Pipeline für natürliche Sprachinteraktion mit dem Bediener.|
|<img src="icons/repos/HYDRA-UMC-SEMANTIC-PLANNER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SEMANTIC‑PLANNER](https://github.com/JuanenRac/HYDRA-UMC-SEMANTIC-PLANNER)|0.2.4|LLM-basierter Missions-Orchestrator mit kontextbewusster Fehlerbehebung.|
|<img src="icons/repos/HYDRA-UMC-DOCS-QA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DOCS‑QA](https://github.com/JuanenRac/HYDRA-UMC-DOCS-QA)|0.2.4|RAG-basierter KI-Assistent, trainiert auf technischen Handbüchern und Quellcode.|
|<img src="icons/repos/HYDRA-UMC-LOCAL-TECHNICIAN.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑LOCAL‑TECHNICIAN](https://github.com/JuanenRac/HYDRA-UMC-LOCAL-TECHNICIAN)|0.2.7|Lokaler KI-Wartungstechniker mit Richtlinien: Risikostufen und Werkzeug-Allowlist; ein abgerufenes Dokument kann nie einen Werkzeugaufruf auslösen.|

### 🐝 Orchestrierung und Schwarm

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-ORCHESTRATOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑ORCHESTRATOR](https://github.com/JuanenRac/HYDRA-UMC-ORCHESTRATOR)|0.3.1|Flottenmanager für Multi-Roboter-Koordination und Kollisionsvermeidung.|
|<img src="icons/repos/HYDRA-UMC-SWARM-SYNC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SWARM‑SYNC](https://github.com/JuanenRac/HYDRA-UMC-SWARM-SYNC)|0.2.4|PTP-Synchronisation (Precision Time Protocol) für Roboter-Synchronisation im Nanosekundenbereich.|
|<img src="icons/repos/HYDRA-UMC-PATH-PLANNER-3D.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑PATH‑PLANNER‑3D](https://github.com/JuanenRac/HYDRA-UMC-PATH-PLANNER-3D)|0.1.8|Verteilter Pfadoptimierer für Roboter-Schwärme in gemeinsamen Arbeitsbereichen.|
|<img src="icons/repos/HYDRA-UMC-JOB-DISPATCHER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑JOB‑DISPATCHER](https://github.com/JuanenRac/HYDRA-UMC-JOB-DISPATCHER)|0.3.4|Prioritätsbasierter Task-Scheduler für heterogene Roboterflotten.|
|<img src="icons/repos/HYDRA-UMC-NODE-HEALING.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑NODE‑HEALING](https://github.com/JuanenRac/HYDRA-UMC-NODE-HEALING)|0.2.9|Hochverfügbarkeitsmonitor mit transparentem Missions-Failover.|

### 🎮 Digitaler Zwilling und Simulation

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-TWIN.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑TWIN](https://github.com/JuanenRac/HYDRA-UMC-TWIN)|0.2.3|High-Fidelity-Physiksimulations-Engine für risikofreie Robotertests.|
|<img src="icons/repos/HYDRA-UMC-PHYSICS-REPLICA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑PHYSICS‑REPLICA](https://github.com/JuanenRac/HYDRA-UMC-PHYSICS-REPLICA)|0.1.8|Echtwelt-Physiksimulation (MuJoCo/PhysX) von URDF-Ketten.|
|<img src="icons/repos/HYDRA-UMC-HIL-BRIDGE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑HIL‑BRIDGE](https://github.com/JuanenRac/HYDRA-UMC-HIL-BRIDGE)|0.2.1|Hardware-in-the-Loop-Schnittstelle für die Befehlssynchronisierung zwischen Real und Virtuell.|
|<img src="icons/repos/HYDRA-UMC-SYNTHETIC-DATA-GEN.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SYNTHETIC‑DATA‑GEN](https://github.com/JuanenRac/HYDRA-UMC-SYNTHETIC-DATA-GEN)|0.1.9|Prozeduraler Generator von Trainingsdatensätzen für Vision-Knoten.|

### 📊 Daten und Analytik

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-DATALAKE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DATALAKE](https://github.com/JuanenRac/HYDRA-UMC-DATALAKE)|0.3.0|Big-Data-Speicher für massive industrielle Robotikdaten.|
|<img src="icons/repos/HYDRA-UMC-TELEMETRY-COLLECTOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑TELEMETRY‑COLLECTOR](https://github.com/JuanenRac/HYDRA-UMC-TELEMETRY-COLLECTOR)|0.2.6|Hochdurchsatz-Ingester für CAN, WebSocket und Systemprotokolle.|
|<img src="icons/repos/HYDRA-UMC-ANOMALY-DETECTOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑ANOMALY‑DETECTOR](https://github.com/JuanenRac/HYDRA-UMC-ANOMALY-DETECTOR)|0.2.9|Predictive-Maintenance-Engine basierend auf Motorschwingungssignaturen.|
|<img src="icons/repos/HYDRA-UMC-PRODUCTION-REPORTS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑PRODUCTION‑REPORTS](https://github.com/JuanenRac/HYDRA-UMC-PRODUCTION-REPORTS)|0.2.6|Automatisierte OEE- und KPI-Generierung für die Industrieanlagenverwaltung.|

### 🏭 Industrie-Gateway

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-GATEWAY-INDUSTRIAL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑GATEWAY‑INDUSTRIAL](https://github.com/JuanenRac/HYDRA-UMC-GATEWAY-INDUSTRIAL)|0.2.5|Industrie 4.0-Interoperabilitätsbrücke für Fabrikstandards (OPC-UA/MQTT).|
|<img src="icons/repos/HYDRA-UMC-OPCUA-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OPCUA‑SERVER](https://github.com/JuanenRac/HYDRA-UMC-OPCUA-SERVER)|0.3.3|Zuordnung von HydraState-Roboterobjekten zu Standard-OPC-UA-Knoten.|
|<img src="icons/repos/HYDRA-UMC-MQTT-BROKER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑MQTT‑BROKER](https://github.com/JuanenRac/HYDRA-UMC-MQTT-BROKER)|0.2.6|Telemetriebrücke für IoT-Integrationen und externe Dashboards.|
|<img src="icons/repos/HYDRA-UMC-MTCONNECT-ADAPTER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑MTCONNECT‑ADAPTER](https://github.com/JuanenRac/HYDRA-UMC-MTCONNECT-ADAPTER)|0.2.8|Standardisierte Schnittstelle für die Maschinenwerkzeug- und Roboter-Gesundheitsüberwachung.|

### 🌉 Externe Automatisierungsbrücken

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-ROS2.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑ROS2](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-ROS2)|0.2.3|Bidirektionale ROS 2-Koordinationsgrenze: Topics für Beobachtung, Services für Inspektion und abbrechbare Aktionen für Zellenjobs.|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-OPENPNP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑OPENPNP](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-OPENPNP)|0.3.1|Nachverfolgbarer Leiterplatten-Übergabekoordinator für OpenPnP und robotergestütztes Be- oder Entladen.|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-PRINTER3D.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑PRINTER3D](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-PRINTER3D)|0.2.9|Sichere Brücke um native 3D-Druckersoftware; erster Adapter validiert die Moonraker-Bereitschaft, ohne die Firmware zu ersetzen.|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-CNC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑CNC](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-CNC)|0.3.3|Hilfskoordinator für CNC-Zellen; Reglerbahn und Maschinensicherheit bleiben nativ.|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-LASER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑LASER](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-LASER)|0.3.0|Hilfskoordinator für Laserzellen, der Lasersicherheitskreise weder scharfschalten, abfeuern noch übersteuern kann.|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-DROIDS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑DROIDS](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-DROIDS)|0.2.3|Koordinationsgrenze für Lauf- und Humanoid-Droiden: benannte Geh-, Greif- und Platzieraktionen, abgesichert durch den gemeinsamen Sicherheitsvertrag.|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-AMR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑AMR](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-AMR)|0.2.5|Koordinationsgrenze für AGV/AMR-Flotten: Koordinatentransformation und ein Auftragsvokabular; die Pfadplanung bleibt bei der eigenen Navigation des AMR.|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-UAV.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑UAV](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-UAV)|0.2.6|Koordinationsgrenze für kamerabewehrte UAVs: benanntes Fluganfragevokabular plus ein deterministischer Heartbeat-/Link-Loss-Fehlsicherungs-Watchdog.|

### 🛠️ Ergänzende Tools

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑WATCH](https://github.com/JuanenRac/HYDRA-UMC-WATCH)|0.3.9|Tragbares Notfalldashboard mit haptischen Sicherheitswarnungen.|
|<img src="icons/repos/HYDRA-UMC-TOOL-CLI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑TOOL‑CLI](https://github.com/JuanenRac/HYDRA-UMC-TOOL-CLI)|0.2.5|Befehlszeilenschnittstelle für Flottenautomatisierung, Flashen und DevOps.|
|<img src="icons/repos/HYDRA-UMC-DASHBOARD-AI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DASHBOARD‑AI](https://github.com/JuanenRac/HYDRA-UMC-DASHBOARD-AI)|0.2.9|KI-Erweiterung für Web-Dashboards, die Einblicke in natürlicher Sprache bietet.|
|<img src="icons/repos/HYDRA-UMC-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER)|0.6.3|Plattformübergreifendes GUI/CLI-Tool zum Erkennen, Installieren und manuellen Aktualisieren aller Ökosystemprojekte.|
|<img src="icons/repos/HYDRA-UMC-OS-REBUILDER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OS‑REBUILDER](https://github.com/JuanenRac/HYDRA-UMC-OS-REBUILDER)|0.4.2|Desktop-Werkzeug für Windows und Linux, das ein flashbereites CM5-Image mit den aktuellen Versionen des Ökosystems und Ersteinrichtung baut.|
|<img src="icons/repos/HYDRA-UMC-OPS-AGENT.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OPS‑AGENT](https://github.com/JuanenRac/HYDRA-UMC-OPS-AGENT)|0.2.8|Koordinator für Wartungsvorfälle: sammelt einen bereinigten Zustandsbericht und fragt einen KI-Anbieter nach einer Diagnose; wendet nie einen Patch an.|
|<img src="icons/repos/HYDRA-UMC-DEVELOPER-NODE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DEVELOPER‑NODE](https://github.com/JuanenRac/HYDRA-UMC-DEVELOPER-NODE)|0.0.9|Entwicklerknoten: prüft Störungsnachweise, führt freigegebene Reproduktionsfälle aus und hält einen Cache von Checkouts pro Revision.|
|<img src="icons/repos/HYDRA-UMC-DEV-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DEV‑SERVER](https://github.com/JuanenRac/HYDRA-UMC-DEV-SERVER)|0.3.1|Reproduzierbarer Entwicklungshost: richtliniengesteuerte Konfiguration und Manifest-Inventar, wachsend zu einem isolierten Task-Runner; standardmäßig ohne Deploy-Recht.|
|<img src="icons/repos/HYDRA-UMC-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DOCS](https://github.com/JuanenRac/HYDRA-UMC-DOCS)|0.2.0|Architektur, Schnittstellen, Sicherheitsbasis, Fähigkeitsmatrix und generierter Projektkatalog des Ökosystems sowie Vergleichswerkzeuge.|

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

**URTC (Universal Robot Tool Controller)** ist ein eigenständiges Produkt und kein HYDRA-UMC-Subsystemordner: Echtzeit-Firmware und eine Familie von Desktop-/Web-Tools für den Endeffektor eines Roboters, unabhängig entwickelt, versioniert und gewartet. Ein mit URTC ausgestatteter Werkzeugwechsler koordiniert sich über FDCAN mit dem Zellcontroller von HYDRA-UMC, aber das Echtzeitverhalten, der Watchdog und der sichere Zustand des Werkzeugs unterliegen der alleinigen Autorität von URTC – der Zellcontroller kann sie nicht umgehen, und URTC ist nicht von HYDRA-UMC abhängig, um entwickelt, geflasht oder diagnostiziert zu werden.

**Updater:** [URTC-UPDATER](https://github.com/JuanenRac/URTC-UPDATER) erkennt, installiert und aktualisiert die Repositories dieses Ökosystems; [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) tut das für alle sechs.

<!-- progress:urtc -->
`\[███████████▍░░░░░░░░] 57%` — Aus realen Daten berechnet: die Reife und der Nachweis, die jedes seiner 11 Repositories in seinem eigenen Manifest angibt, dazu seine veröffentlichten Versionen, seine Tests, sein grünes CI und seine Dokumentation in acht Sprachen. Der 100%-Meilenstein ist ein vollständig integriertes Ökosystem auf echter Hardware.
<!-- /progress:urtc -->

<!-- status:urtc -->
### 🚦 Status des Ökosystems

Für das gesamte Ökosystem aus realen Daten berechnet, nie von Hand; eine Ampel wird ab 90 % der Repositories grün, ab 60 % gelb und ab 30 % orange.

| Bereich | Status | Fortschritt | Hinweis |
| --- | :---: | --- | --- |
| Software | 🟡 | `████████▎░ 82%` | 9 von 11 Repositories sind mindestens funktionsfähig, nach der Reife, die jedes in seinem eigenen Manifest angibt. |
| Tests | 🟢 | `██████████ 100%` | 11 von 11 Repositories haben automatische Tests. |
| Kontinuierliche Integration | 🟢 | `██████████ 100%` | 11 von 11 Repositories haben den letzten CI-Lauf auf dem Hauptzweig grün. |
| Veröffentlichte Versionen | 🟢 | `██████████ 100%` | 11 von 11 Repositories haben mindestens eine Version veröffentlicht. |
| Dokumentation | 🟢 | `██████████ 100%` | 11 von 11 Repositories haben die README in den acht Sprachen. |
| Simulation | 🟢 | `██████████ 100%` | 11 von 11 Repositories wurden mindestens in einem Simulator geprüft. |
| Echte Hardware | 🔴 | `░░░░░░░░░░ 0%` | 0 der 9 Repositories, die von Hardware abhängen, wurden auf dem Prüfstand oder im Feld geprüft; der Rest lief nie mit der echten Ausrüstung. |
| Produktion | 🔴 | `▉░░░░░░░░░ 9%` | 1 von 11 Repositories sind etabliert oder im Produktivbetrieb. |
<!-- /status:urtc -->

## 🏗️ Funktionsweise von URTC

1. **Werkzeug-Firmware**: Die eigene STM32-Firmware von URTC führt über 25+ spezialisierte Werkzeugprofile aus (Greifer, Dosierer, Sonden, Spindeln und mehr), jedes mit eigenen Timings, Grenzwerten und Fehlerverhalten.
2. **Feld-Update**: CAN-OTA überträgt ein neues Firmware-Image über denselben CAN-Bus, den das Werkzeug bereits verwendet, mit einem vollständigen SWD/JTAG-Pfad (URTC-FLASHER) als Fallback, der niemals von der eigenen Firmware des Werkzeugs abhängig ist.
3. **Live-Diagnose**: URTC-TESTER validiert das Echtzeit-CAN-Verhalten eines Werkzeugs anhand seines deklarierten Profils ohne vollständigen Werkstattaufbau; URTC-WEB-STUDIO tut dasselbe über einen Browser-Tab über Web Serial, ohne dass etwas installiert werden muss.
4. **Lagerung und Lebenszyklus**: URTC-SMART-RACK hält Werkzeuge zwischen Aufträgen bereit, wärmt eines vor einer Übergabe vor und führt ein Lebenszyklus-Auditprotokoll (Zyklen, Fehler, letzte Kalibrierung) pro physischem Werkzeug und nicht pro Werkzeugtyp.
5. **Aktive QS**: URTC-VISION-TOOL ist selbst ein Werkzeug – ein Werkzeugkopf mit eigenen Thermal- und RGB-Kameras für die Qualitätsinspektion im Prozess, keine externe Kamera, die an ein anderes Werkzeug geschraubt ist.
6. **Gemeinsame Basis**: **URTC-COMMON** hält das CAN-Protokoll des Werkzeugkopfes als Daten, mit generiertem Code und Konformitätsvektoren; **URTC-DOCS** enthält die Architektur, Sicherheitsbasislinie und Fähigkeitsmatrix. **URTC-DEVTOOLS** hält die Repository-Werkzeuge, die die ganze Familie teilt, als einen versionierten Satz.

## 🛠️ Technologiestack

* **Firmware**: STM32, FDCAN (gemeinsamer Bus mit dem Zellcontroller), CAN-OTA, SWD/JTAG-Fallback.
* **Desktop-Tools**: Plattformübergreifende GUI-Clients für Flashen und Diagnose (URTC-FLASHER, URTC-TESTER).
* **Browser-Tools**: Die Web Serial API für null-installations-Hardware-Tests (URTC-WEB-STUDIO).
* **Lebenszyklusdaten**: Nichtflüchtiges, werkzeugbezogenes Audit-Protokoll, geteilt mit dem F-RAM-Integritätsansatz von HYDRA-UMC.

## 🔒 Sicherheit

Jedes Werkzeugprofil trägt seinen eigenen Watchdog und sein eigenes Fehlerverhalten, unabhängig von der E-STOP-Schicht des Zellcontrollers – ein Werkzeug, das sein eigenes Zeitbudget oder den CAN-Heartbeat verliert, wechselt eigenständig in seinen deklarierten sicheren Zustand, anstatt auf einen externen Befehl zu warten. Das Vorwärmen von URTC-SMART-RACK ist durch dieselben werkzeugspezifischen thermischen Grenzwerte begrenzt, die sein Profil deklariert, und wird im selben Lebenszyklusprotokoll überwacht, mit dem eine Werkstatt entscheidet, ob ein Werkzeug noch betriebsbereit ist.

## 📁 URTC Projektkatalog

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/URTC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC](https://github.com/JuanenRac/URTC)|0.5.7|Universal-Robot-Tool-Controller-Firmware für spezialisierte Werkzeugköpfe.|
|<img src="icons/repos/URTC-FLASHER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑FLASHER](https://github.com/JuanenRac/URTC-FLASHER)|0.6.8|GUI-Tool für CAN-OTA und Vollchip-SWD/JTAG-Firmware-Updates.|
|<img src="icons/repos/URTC-TESTER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑TESTER](https://github.com/JuanenRac/URTC-TESTER)|0.6.7|Diagnose-Tool zur Echtzeit-Validierung von URTC-Werkzeugprofilen über CAN.|
|<img src="icons/repos/URTC-WEB-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑WEB‑STUDIO](https://github.com/JuanenRac/URTC-WEB-STUDIO)|0.6.0|Browserbasiertes Web-Serial-Tool für sofortige Hardware-Tests und Analysen.|
|<img src="icons/repos/URTC-SMART-RACK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑SMART‑RACK](https://github.com/JuanenRac/URTC-SMART-RACK)|0.3.3|Intelligente Werkzeugaufbewahrung mit automatischer Vorwärmung und Lebenszyklus-Audit.|
|<img src="icons/repos/URTC-VISION-TOOL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑VISION‑TOOL](https://github.com/JuanenRac/URTC-VISION-TOOL)|0.2.7|Werkzeugkopf mit integrierten Thermal- und RGB-Kameras für aktive QS.|
|<img src="icons/repos/URTC-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑UPDATER](https://github.com/JuanenRac/URTC-UPDATER)|0.4.0|Erkennt, installiert und aktualisiert die URTC-Repositories auf einer Maschine aus deren eigenen Manifesten.|
|<img src="icons/repos/URTC-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑DOCS](https://github.com/JuanenRac/URTC-DOCS)|0.2.5|Architektur, Schnittstellen, Sicherheitsbasis, Fähigkeitsmatrix, Notizen zum CAN-Protokoll und generierter Projektkatalog von URTC.|
|<img src="icons/repos/URTC-COMMON.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑COMMON](https://github.com/JuanenRac/URTC-COMMON)|0.3.9|Das CAN-Protokoll des Werkzeugkopfs als Daten: Spezifikation, generierter C-, TypeScript- und Python-Code, Konformitätsvektoren und Transporte.|
|<img src="icons/repos/URTC-GATEWAY.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑GATEWAY](https://github.com/JuanenRac/URTC-GATEWAY)|0.1.6|Gateway vor dem CAN-Bus von URTC: Liste erlaubter Kennungen, Ratenbegrenzung und Sitzungsschlüssel.|
|<img src="icons/repos/URTC-DEVTOOLS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑DEVTOOLS](https://github.com/JuanenRac/URTC-DEVTOOLS)|0.1.2|Die gemeinsamen Repository-Werkzeuge der URTC-Familie als ein versionierter Satz, mit einer Lock-Datei in jedem Repository.|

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

**A.R.M.O.R. (Autonomous Radar \& Multimodal Observation Range)** ist ein separates, öffentliches Perimetersicherheits- und Heimautomatisierungs-Ökosystem – keine Verbindung zu HYDRA-UMC oder URTC außer demselben Autor und denselben Engineering-Konventionen (versionierte Manifeste, ein gemeinsam genutzter Nachrichtenvertrag, achtsprachige Schnittstellen). Seine Feldknoten überwachen den Perimeter eines Anwesens und dessen Solar-/Elektroinstallation; sein zentraler Server und seine Clients ermöglichen es einem Bediener, zu sehen und zu handeln, was diese melden. Die Versions- und Reifehinweise unten stammen direkt aus den eigenen Manifesten und der Fähigkeitsmatrix jedes Repositories, derselben Ehrlichkeitstronvention, die das Dashboard von HYDRA-UMC bereits verwendet.

**Updater:** [ARMOR-UPDATER](https://github.com/JuanenRac/ARMOR-UPDATER) erkennt, installiert und aktualisiert die Repositories dieses Ökosystems; [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) tut das für alle sechs.

<!-- progress:armor -->
`\[█████████████▊░░░░░░] 69%` — Aus realen Daten berechnet: die Reife und der Nachweis, die jedes seiner 21 Repositories in seinem eigenen Manifest angibt, dazu seine veröffentlichten Versionen, seine Tests, sein grünes CI und seine Dokumentation in acht Sprachen. Der 100%-Meilenstein ist ein vollständig integriertes Ökosystem auf echter Hardware.
<!-- /progress:armor -->

<!-- status:armor -->
### 🚦 Status des Ökosystems

Für das gesamte Ökosystem aus realen Daten berechnet, nie von Hand; eine Ampel wird ab 90 % der Repositories grün, ab 60 % gelb und ab 30 % orange.

| Bereich | Status | Fortschritt | Hinweis |
| --- | :---: | --- | --- |
| Software | 🟢 | `█████████░ 90%` | 19 von 21 Repositories sind mindestens funktionsfähig, nach der Reife, die jedes in seinem eigenen Manifest angibt. |
| Tests | 🟢 | `██████████ 100%` | 21 von 21 Repositories haben automatische Tests. |
| Kontinuierliche Integration | 🟢 | `██████████ 100%` | 21 von 21 Repositories haben den letzten CI-Lauf auf dem Hauptzweig grün. |
| Veröffentlichte Versionen | 🟢 | `██████████ 100%` | 21 von 21 Repositories haben mindestens eine Version veröffentlicht. |
| Dokumentation | 🟢 | `██████████ 100%` | 21 von 21 Repositories haben die README in den acht Sprachen. |
| Simulation | 🟢 | `██████████ 100%` | 21 von 21 Repositories wurden mindestens in einem Simulator geprüft. |
| Echte Hardware | 🟠 | `███▌░░░░░░ 35%` | 6 der 17 Repositories, die von Hardware abhängen, wurden auf dem Prüfstand oder im Feld geprüft; der Rest lief nie mit der echten Ausrüstung. |
| Produktion | 🟠 | `█████▊░░░░ 57%` | 12 von 21 Repositories sind etabliert oder im Produktivbetrieb. |
<!-- /status:armor -->

## 🏗️ Wie A.R.M.O.R. aufgebaut ist

1. **Gemeinsamer Vertrag**: **ARMOR-COMMON** besitzt die Nachrichtenbedeutung – JSON Schema, einen Python-Validator und generierte TypeScript-/Kotlin-Typen, die jedes andere Repository konsumiert und niemals neu definiert.
2. **Feldknoten**: ESP32-S3-Firmware für Radar-/Präsenzerfassung (**ARMOR-NODE-RADAR**), Solarwechselrichter- und Batterieüberwachung (**ARMOR-NODE-SOLAR**), elektrische Messung mit Schaltung (**ARMOR-NODE-ELECTRICAL**) und das Alarmanlagen-Bedienteil des Hauses (**ARMOR-NODE-ALARM**); ein Python-Agent (**ARMOR-NETWORK**) überwacht das lokale Netzwerk und die Internet-Erreichbarkeit des Hauses von einer bereits darin befindlichen Maschine aus.
3. **Zentraler Koordinator**: **ARMOR-SERVER** speichert Status, Benutzer, Alarme, Automatisierungen und Kamerabeweise; **ARMOR-SERVER-AI** und **ARMOR-VOICE-AI** fügen eine erklärbare visuelle Richtlinie und Offline-Sprachbefehle hinzu, die niemals eigenständig etwas steuern.
4. **Bediener-Clients**: **ARMOR-STUDIO** (Web), **ARMOR-ANDROID-CONTROL** (Mobil), **ARMOR-IOS-CONTROL** (iPhone) und die Minimal-Uhr **ARMOR-WATCH** sind Clients des zentralen Servers, niemals direkt des Feldnetzwerks. **ARMOR-NODE-HMI** ist ein Touch-Panel an der Wand (ein Guition JC1060P470C (ESP32-P4)), das den Status anzeigt, scharfschaltet und quittiert, und der Ort sein wird, an dem der Sprachassistent wohnt. **ARMOR-NODE-SOLAR-HMI** ist ein zweiter Wandbildschirm (eine 7-Zoll-Platine mit ESP32-P4) für Batterien und Wechselrichter, wie der Server sie kennt: Er läuft auf seiner echten Platine und liest sie vom Server.
5. **Bereitstellung und Tests**: **ARMOR-DEVOPS** stellt den gesamten Dienstegraphen bereit; **ARMOR-SIMULATOR** spielt Szenarien und wiederholbare Fehler ohne echte Hardware ab; **ARMOR-HARDWARE** trägt das Gehäusedesign und seine Bank-Abnahmematrix.
6. **Ökosystembetrieb**: **ARMOR-UPDATER** entdeckt, installiert und aktualisiert jedes A.R.M.O.R.-Repository auf einer Maschine, dasselbe atomare Verifizierungsdesign wie HYDRA-UMC-UPDATER; **ARMOR-DOCS** ist die kanonische Architekturdokumentation und Fähigkeitsmatrix. **ARMOR-STUDIO** kann auch die Dienste auf der Zentralmaschine von mit dem Freigabeschlüssel des Ökosystems signierten Paketen aktualisieren, wobei jede Signatur vor der Installation überprüft wird.

## 🔒 Ehrlichkeit und Sicherheit

A.R.M.O.R. folgt derselben Regel, die das eigene Dashboard von HYDRA-UMC bereits anwendet: Eine Behauptung ist nur dann real, wenn sie verifiziert wurde, und jedes Repository gibt offen an, was bereits auf echter Hardware ausgeführt wurde und was nicht. Nichts in diesem Ökosystem steuert derzeit Netzstrom oder physischen Zugang; Feldknoten beobachten und melden, und jede zukünftige Schaltfähigkeit wird entworfen und überprüft, bevor sie jemals aktiviert wird.

## 📁 A.R.M.O.R. Projektkatalog

### 🧱 Plattform-Grundlage und Verträge
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/ARMOR-COMMON.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑COMMON](https://github.com/JuanenRac/ARMOR-COMMON)|0.8.3.1|Nachrichtenverträge, Validatoren, Konformitätsvektoren, generierte Typen, OpenAPI, gemeinsamer Launcher.|
|<img src="icons/repos/ARMOR-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑DOCS](https://github.com/JuanenRac/ARMOR-DOCS)|0.8.3.3|Kanonische Dokumentation und die Fähigkeitsmatrix.|
|<img src="icons/repos/ARMOR-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑UPDATER](https://github.com/JuanenRac/ARMOR-UPDATER)|0.3.0|Erkennt, installiert und aktualisiert die eigenen Repositories des Ökosystems (atomar durch Verifizierung, kein GITHUB\_TOKEN erforderlich).|
|<img src="icons/repos/ARMOR-DEVOPS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑DEVOPS](https://github.com/JuanenRac/ARMOR-DEVOPS)|0.8.0.6|Compose-Topologie, Installer für den Prüfstand, Sicherung und Wiederherstellung, TLS-Profil, eigener MQTT-Broker, Beobachtungs- und Sprachdienste, Admin-Agent.|
|<img src="icons/repos/ARMOR-SIMULATOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑SIMULATOR](https://github.com/JuanenRac/ARMOR-SIMULATOR)|0.4.3|Szenarien und wiederholbare Fehler.|

### 📡 Feldknoten
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/ARMOR-NODE-RADAR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑RADAR](https://github.com/JuanenRac/ARMOR-NODE-RADAR)|0.8.2.3|ESP32-S3-Feldknoten-Firmware mit Dekodern für LD2450, LD2461 und Präsenzsensoren, Updates über GitHub und Live-Karte.|
|<img src="icons/repos/ARMOR-NODE-SOLAR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑SOLAR](https://github.com/JuanenRac/ARMOR-NODE-SOLAR)|0.8.1.7|Solar-Gateway-Knoten: ESP32-S3-Firmware, Panel und Protokolle für Voltronic-/MPP-Solar-Wechselrichter sowie Pylontech- und ANT-BMS-Batterien.|
|<img src="icons/repos/ARMOR-NODE-ELECTRICAL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑ELECTRICAL](https://github.com/JuanenRac/ARMOR-NODE-ELECTRICAL)|0.6.9|Elektro-Knoten: Firmware mit PZEM-Zählern an einer seriellen Leitung, Web-Panel und MQTT, die Zählerframes und die Schaltregeln.|
|<img src="icons/repos/ARMOR-NODE-ALARM.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑ALARM](https://github.com/JuanenRac/ARMOR-NODE-ALARM)|0.6.8|Alarmknoten und Panel: verdrahtete Zonen, Sirene, Zigbee-Geräte und die Regeln für Scharfschalten, Verzögerungen, Alarm und PIN; bewacht auch ohne Server.|
|<img src="icons/repos/ARMOR-NODE-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑HMI](https://github.com/JuanenRac/ARMOR-NODE-HMI)|0.6.3|Touch-Panel für das Guition JC1060P470C (ESP32-P4): Systemzustand auf einem Wandbildschirm, Scharf-/Unscharfschalten, Quittieren und Push-to-talk-Sprache.|
|<img src="icons/repos/ARMOR-NODE-SOLAR-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑SOLAR‑HMI](https://github.com/JuanenRac/ARMOR-NODE-SOLAR-HMI)|0.3.6|Solar-Touchscreen: Batterien und Wechselrichter auf einem 7-Zoll-Wandbildschirm mit ESP32-P4. Läuft auf seiner echten Platine, mit Netzwerk-Update und Sprache.|
|<img src="icons/repos/ARMOR-HARDWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑HARDWARE](https://github.com/JuanenRac/ARMOR-HARDWARE)|0.3.3|Gehäusedesigns (das Radareckgehäuse; eine geprüfte Box für Solar-, Elektro- und Alarmknoten) und die Bank-Abnahmematrix.|

### 🧠 Zentrale Dienste
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/ARMOR-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑SERVER](https://github.com/JuanenRac/ARMOR-SERVER)|0.8.4.7|Zentraler Server: persistenter Zustand, Benutzer, Ereignisse, Alarme, Geräte, Automatisierungen, Kameras, signierte Knoten-Updates, Benachrichtigungen und Fernzugriff.|
|<img src="icons/repos/ARMOR-SERVER-AI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑SERVER‑AI](https://github.com/JuanenRac/ARMOR-SERVER-AI)|0.3.9|Bewegungserfassungsdienst, Auswahl visueller Profile, erklärbare Fusionsrichtlinie, Engine-Register.|
|<img src="icons/repos/ARMOR-VISION.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑VISION](https://github.com/JuanenRac/ARMOR-VISION)|0.2.2|Kamerazonen, Masken und Erkennungsregeln (Herumlungern, ein Ereignis pro Besuch); noch kein Detektormodell.|
|<img src="icons/repos/ARMOR-VOICE-AI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑VOICE‑AI](https://github.com/JuanenRac/ARMOR-VOICE-AI)|0.4.3|Offline-Sprachdienst: Fünfzehn Befehle in acht Sprachen, gesprochene Runden des Wandpanels, Scharf- und Unscharfschaltung bestätigt mit einem signierten Token.|
|<img src="icons/repos/ARMOR-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NETWORK](https://github.com/JuanenRac/ARMOR-NETWORK)|0.2.2|Monitor für das lokale Netzwerk: Geräte im Netz, Zustand des Internets und was sich ändert; er beobachtet nur.|

### 💠 Bediener-Clients
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/ARMOR-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO)|0.8.4.8|Bedienkonsole: Alarme, Geräte, Automatisierungen, Verlauf, PTZ, Radarkarte, Solar- und Elektro-Menüs, Knoten-Updates und ein 2D/3D-Designer.|
|<img src="icons/repos/ARMOR-ANDROID-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑ANDROID‑CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL)|0.8.2.1|Android-Bedienclient: Scharf-/Unscharfschalten, Alarme, Geräte, Live-Radar, Solar, Verlauf, Benachrichtigungen, Sprachassistent und Knoten-Konfigurator.|
|<img src="icons/repos/ARMOR-IOS-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑IOS‑CONTROL](https://github.com/JuanenRac/ARMOR-IOS-CONTROL)|0.1.6|Bediener-Client für das iPhone: Status, Scharfschalten, Alarme, Alarmzentralen, Kameras und der Assistent, in acht Sprachen.|
|<img src="icons/repos/ARMOR-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑WATCH](https://github.com/JuanenRac/ARMOR-WATCH)|0.0.7|Minimaler Uhr-Client: zeigt die vom Handy gesendeten Alarmmeldungen und bestätigt einen Alarm mit einem Tipp; keine Sitzung und keine Schlüssel auf der Uhr.|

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

**EH3D Fabrication Suite** ist ein dediziertes, aus mehreren Repositories bestehendes Software-Ökosystem, das auf schnelles Leiterplatten-Prototyping (PCB), CAM-Werkzeugwegvorbereitung, Computer-Vision-Inspektion, Pick-\&-Place-Management (PnP) und CNC-/Laser-Steuerung über mehrere Maschinen hinweg zugeschnitten ist. Es bietet native Interoperabilität mit **HYDRA-UMC**-Hardwareknoten (STM32H7 + Jetson Orin NX + Hailo NPU) neben einem Werkstatt-Maschinenpark, der industrielle Frässysteme (Bungard CCD über ESP32-S3 RS-232-Gateways), CNC-Fräsen (JuanenCNC) und Diodenlaser-Engraver (JuanenLaser) umfasst.

**Updater:** [EH3D-UPDATER](https://github.com/JuanenRac/EH3D-UPDATER) erkennt, installiert und aktualisiert die Repositories dieses Ökosystems; [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) tut das für alle sechs.

<!-- progress:eh3d -->
`\[██████████░░░░░░░░░░] 50%` — Aus realen Daten berechnet: die Reife und der Nachweis, die jedes seiner 43 Repositories in seinem eigenen Manifest angibt, dazu seine veröffentlichten Versionen, seine Tests, sein grünes CI und seine Dokumentation in acht Sprachen. Der 100%-Meilenstein ist ein vollständig integriertes Ökosystem auf echter Hardware.
<!-- /progress:eh3d -->

<!-- status:eh3d -->
### 🚦 Status des Ökosystems

Für das gesamte Ökosystem aus realen Daten berechnet, nie von Hand; eine Ampel wird ab 90 % der Repositories grün, ab 60 % gelb und ab 30 % orange.

| Bereich | Status | Fortschritt | Hinweis |
| --- | :---: | --- | --- |
| Software | 🟠 | `█████▎░░░░ 53%` | 23 von 43 Repositories sind mindestens funktionsfähig, nach der Reife, die jedes in seinem eigenen Manifest angibt. |
| Tests | 🟢 | `█████████▏ 91%` | 39 von 43 Repositories haben automatische Tests. |
| Kontinuierliche Integration | 🟢 | `██████████ 100%` | 43 von 43 Repositories haben den letzten CI-Lauf auf dem Hauptzweig grün. |
| Veröffentlichte Versionen | 🟢 | `██████████ 100%` | 43 von 43 Repositories haben mindestens eine Version veröffentlicht. |
| Dokumentation | 🟢 | `██████████ 100%` | 43 von 43 Repositories haben die README in den acht Sprachen. |
| Simulation | 🟡 | `███████▉░░ 79%` | 34 von 43 Repositories wurden mindestens in einem Simulator geprüft. |
| Echte Hardware | 🔴 | `░░░░░░░░░░ 0%` | 0 der 17 Repositories, die von Hardware abhängen, wurden auf dem Prüfstand oder im Feld geprüft; der Rest lief nie mit der echten Ausrüstung. |
| Produktion | 🔴 | `░░░░░░░░░░ 0%` | 0 von 43 Repositories sind etabliert oder im Produktivbetrieb. |
<!-- /status:eh3d -->

## 🏗️ Funktionsweise der EH3D Fabrication Suite

1. **Zentrale Verwaltung**: **EH3D-SUITE-LAUNCHER** findet die Programme der Suite über ihre Manifeste, startet sie und verwaltet die einheitliche Projektdatei `.eh3dproj`; die Suche nach Maschinen im Netz (HYDRA-UMC und ESP32-Gateways) und die Steuerung der Updates sind geplant.
2. **CAM-Verarbeitungspipeline**: Spezielle CAD/CAM-Tools behandeln einzelne Fertigungsstufen:

   * **EH3D-ISOCAM**: Isolation des Kupfers von Gerber-Lagen mit exakten Offsets und mehreren Durchgängen; die Kupferabtragung und die Voronoi-Strategie sind geplant.
   * **EH3D-DRILLPRO**: Excellon-/NC-Bohrverarbeitung, Bohrer-Tabellen und Tiefbohrzyklen.
   * **EH3D-ROUTEPRO**: Platinenkantenfräsen, Laschenerstellung (Tabs) und Rampeneingangsstrategien.
   * **EH3D-BUNGARD-GUI**: Moderne Oberfläche für die Bungard-CCD-Maschinen: ein Starter und ein Viewer mit Draufsicht und isometrischer Ansicht des Auftrags.
   * **EH3D-PHOENIX-LASER**: Raster-Dithering-Algorithmen und Vektor-Leistungsmodulation für das Laserschneiden.
   * **EH3D-STENCILCAM**: Lötmaskenverarbeitung (Pastemask) zur Erstellung von SMD-Lötpastenschablonen.
3. **Ausführung und Echtzeitsteuerung**: **EH3D-PHOENIX-CNC** steuert eine Maschine aus einem Fenster (Jog, Nullsetzen, G-Code-Ausführung, Bahnansicht; heute an einer simulierten Maschine) und ist die Basis der Maschinensteuerprogramme, integriert mit **EH3D-SERVER**, der Bohr- und Fräsaufträge über den Knoten der Maschine plant und ausführt, mit **EH3D-AUTOLEVEL** für die topografische Z-Abtastung und **EH3D-NODE-HMI-GUI** für das manuelle Nullsetzen (G54/G55) und Verfahren.
4. **Edge KI \& Inspektion**: **EH3D-VISION-STUDIO** nutzt die Hailo-NPU von HYDRA-UMC, um Echtzeit-Kameraausrichtung, automatische Passmarkenerkennung (Fiducials) und Werkzeugverschleißinspektion durchzuführen.
5. **Bestückung und Hilfsdaten**: **EH3D-PHOENIX-PNP** verwaltet SMD-Bestückungskoordinaten nach Zentroide und Zubringer (Feeders), während **EH3D-TOOL-MANAGER** eine einheitliche Werkzeugkasten-Datenbank über alle CAM-Module hinweg pflegt. **EH3D-NODE-PNP-FEEDER** steuert die Gurtzuführer der Maschine und **EH3D-NODE-PNP-HEAD** die Düsen, das Vakuum und die Z-Achse ihres Kopfes (beide im Gerüststadium, nur mit Simulatoren erprobt).
6. **3D-Druck**: **EH3D-PHOENIX-3DP** bereitet 3D-Drucke vor: Es liest STL-, OBJ- und 3MF-Modelle, slict sie zu G-Code mit Grenzen, die eine unsichere Temperatur ablehnen, und sendet die Aufträge an Moonraker- und OctoPrint-Drucker oder über **EH3D-SERVER**; bisher nur mit Simulatoren getestet.

## 📁 EH3D Fabrication Suite Projektkatalog

### 💠 Zentrale Steuerung und Bedienerclients
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-SUITE-LAUNCHER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑SUITE‑LAUNCHER](https://github.com/JuanenRac/EH3D-SUITE-LAUNCHER)|0.1.6|Findet die Programme der Suite über ihre Manifeste, startet sie und führt die zuletzt verwendeten Projekte und die Projektdatei (.eh3dproj) mit dem SHA-256 ihrer Dateien; das Fenster und die Suche nach Maschinen im Netz sind geplant.|
|<img src="icons/repos/EH3D-COMMON.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑COMMON](https://github.com/JuanenRac/EH3D-COMMON)|0.5.4|Gemeinsames Datenmodell: der Projektcontainer .eh3dproj mit Integritätsprüfungen, die Typen der Maschinentelemetrie und die Firmware-Basis, die jeder ESP32-Knoten übernimmt.|
|<img src="icons/repos/EH3D-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DOCS](https://github.com/JuanenRac/EH3D-DOCS)|0.2.1|Ökosystemdokumentation, Montageanleitungen, Gateway-technische Spezifikationen und Integrationshandbücher.|
|<img src="icons/repos/EH3D-SPEC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑SPEC](https://github.com/JuanenRac/EH3D-SPEC)|1.1.0|Spezifikation 1.0 der Projektdatei `.eh3d`: eine Datei für ein ganzes Projekt mit einem Zweig je Programm, mit JSON Schemas, Konformitätsvektoren und einem Validator.|
|<img src="icons/repos/EH3D-CORE-LIBS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑CORE‑LIBS](https://github.com/JuanenRac/EH3D-CORE-LIBS)|0.2.3|Rust-Leser für Gerber RS-274X, Excellon-Bohrdateien und G-Code (Dialekte GRBL, Marlin und PlanetCNC), tolerant gegenüber beschädigten Dateien.|
|<img src="icons/repos/EH3D-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑UPDATER](https://github.com/JuanenRac/EH3D-UPDATER)|0.1.5|Erkennt, installiert und aktualisiert die eigenen Repositories des Ökosystems (atomar durch Verifizierung, kein GITHUB\_TOKEN erforderlich).|
|<img src="icons/repos/EH3D-HYDRA-BRIDGE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑HYDRA‑BRIDGE](https://github.com/JuanenRac/EH3D-HYDRA-BRIDGE)|0.0.6|Adapter zwischen den Ökosystemen EH3D und HYDRA-UMC (geplant; noch kein Code).|
|<img src="icons/repos/EH3D-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑SERVER](https://github.com/JuanenRac/EH3D-SERVER)|0.4.6|Rust-Server mit REST- und Websocket-Schnittstelle: Benutzer, Maschinen und Aufträge, Planung von Bohr- und Fräsaufträgen mit den Bibliotheken von DRILLPRO und ROUTEPRO, ein Auftrag gleichzeitig pro Maschine.|
|<img src="icons/repos/EH3D-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑STUDIO](https://github.com/JuanenRac/EH3D-STUDIO)|0.3.7|Rust-Webclient für EH3D-SERVER.|

### 💠 Bohr-, Fräs- und Konturprojekte:
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-DRILLPRO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DRILLPRO](https://github.com/JuanenRac/EH3D-DRILLPRO)|0.3.5|Rust-Neuimplementierung des Bohr-Ablaufs der klassischen DOS-Software für Bungard-CCD-Maschinen: Textmodus-Oberfläche in acht Sprachen, Simulator oder echte Maschine.|
|<img src="icons/repos/EH3D-ROUTEPRO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑ROUTEPRO](https://github.com/JuanenRac/EH3D-ROUTEPRO)|0.3.2|Rust-Neuimplementierung des Fräs-Ablaufs der klassischen DOS-Software für Bungard-CCD-Maschinen aus HP-GL-Plotdateien: Textmodus-Oberfläche in acht Sprachen, Simulator oder echte Maschine.|
|<img src="icons/repos/EH3D-BUNGARD-GUI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑BUNGARD‑GUI](https://github.com/JuanenRac/EH3D-BUNGARD-GUI)|0.4.8|Moderne Oberfläche für Bungard-CCD-Maschinen: ein Starter für die klassischen Bohr- und Fräsprogramme und ein Viewer des Auftrags auf dem Tisch.|
|<img src="icons/repos/EH3D-PHOENIX-CNC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑CNC](https://github.com/JuanenRac/EH3D-PHOENIX-CNC)|0.3.7|Gemeinsame Basis der EH3D-Maschinensteuerprogramme: ein Fenster, das eine simulierte Maschine mit Jog-Pad, Nullsetzen, G-Code-Ausführung und Bahnansicht steuert, in acht Sprachen.|
|<img src="icons/repos/EH3D-TOOL-MANAGER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑TOOL‑MANAGER](https://github.com/JuanenRac/EH3D-TOOL-MANAGER)|0.1.9|Geteilte Werkzeugkasten-Datenbank zur Nachverfolgung von Verschleißstunden, Schnittvoreinstellungen und Vorschüben über alle EH3D-CAM-Tools hinweg.|

### 💠 Laserprojekte:
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-PHOENIX-LASER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑LASER](https://github.com/JuanenRac/EH3D-PHOENIX-LASER)|0.2.8|Laser-CAM-App für Bild-Dithering, Raster-/Vektorkonvertierung und dynamische PWM-Leistungsregelung.|

### 💠 CAM-Projekte:
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-ISOCAM.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑ISOCAM](https://github.com/JuanenRac/EH3D-ISOCAM)|0.3.1|Isolationsfräsen des Kupfers einer Gerber-Lage: exakte Offsets des Kupfers, mehrere Durchgänge, Prüfung auf Lücken, die das Werkzeug nicht schneiden kann, und G-Code; das Fenster, die Kupferabtragung und die Voronoi-Strategie sind geplant.|
|<img src="icons/repos/EH3D-CAM-DEBUGGER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑CAM‑DEBUGGER](https://github.com/JuanenRac/EH3D-CAM-DEBUGGER)|0.1.9|Prüft ein G-Code-Programm, bevor es eine Maschine erreicht: seine Zeit mit der Beschleunigung der Maschine und Warnungen bei Eilgängen ins Material, Bewegungen außerhalb des Tisches, Schnitten bei stehender Spindel und Köpfen über Spannern; die 3D-Simulation ist geplant.|

### 💠 Gerber-Projekte:
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-GERBERVIEWER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑GERBERVIEWER](https://github.com/JuanenRac/EH3D-GERBERVIEWER)|0.2.0|Leichtgewichtige CAM-Inspektionstool für Gerber-Ebenenausrichtung und schnelle Visualisierung.|

### 💠 Pick&Place-Projekte:
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-STENCILCAM.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑STENCILCAM](https://github.com/JuanenRac/EH3D-STENCILCAM)|0.2.5|Pastemasken-Konvertierungsprogramm, das Schneidwerkzeugwege für die Laser- und Plotter-SMD-Schablonenfertigung generiert.|
|<img src="icons/repos/EH3D-PHOENIX-PNP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑PNP](https://github.com/JuanenRac/EH3D-PHOENIX-PNP)|0.2.8|Pick-and-Place-Bestückung: Positionsdateien von KiCad und CSV, Zuführer und die Bestückungsreihenfolge für einen Kopf mit ein bis sechs Düsen; die Kamera und die Maschinensteuerung sind geplant.|

### 💠 Knotenprojekte:
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-NODE-BUNGARD.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑BUNGARD](https://github.com/JuanenRac/EH3D-NODE-BUNGARD)|0.2.0|ESP32-S3-Knoten für das Gehäuse einer Bungard-CCD-Maschine: der RS-232-Anschluss ihrer Steuereinheit über Ethernet oder WLAN, mit den Lampen der Maschine und dem Spindelantrieb auf derselben Platine.|
|<img src="icons/repos/EH3D-NODE-BUNGARD-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑BUNGARD‑HMI](https://github.com/JuanenRac/EH3D-NODE-BUNGARD-HMI)|0.2.5|10,1-Zoll-Touchscreen mit ESP32-P4, der eine Bungard-CCD-Maschine steuert: die Bildschirme des Desktop-Programms, gesprochene Warnungen und Befehle in acht Sprachen und ein Hardware-Stopp, der nicht über den Bildschirm läuft.|
|<img src="icons/repos/EH3D-NODE-BUNGARD-AUX.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑BUNGARD‑AUX](https://github.com/JuanenRac/EH3D-NODE-BUNGARD-AUX)|0.1.8|ESP32-S3-Knoten für den Bohrkopf einer Bungard-CCD-Maschine: das Video seiner Kamera (OV2640 oder OV5640) als IP-Kamera (RTSP und ONVIF), die mit einem Laser gemessene Höhe des Tisches, Drehzahl und Temperatur der Spindel und ein Schutzausgang.|
|<img src="icons/repos/EH3D-NODE-HMI-GUI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑HMI‑GUI](https://github.com/JuanenRac/EH3D-NODE-HMI-GUI)|0.2.4|Universelle manuelle Touch-Steuerung (10 Zoll) / mobil mit ESP32-P4/ESP32-C6 für Jogging in Echtzeit, Nullpunktsetzung (G54/G55) und NOT-AUS.|
|<img src="icons/repos/EH3D-NODE-PNP-FEEDER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑PNP‑FEEDER](https://github.com/JuanenRac/EH3D-NODE-PNP-FEEDER)|0.0.8|ESP32-S3-Knoten für die Gurtzuführer einer Bestückungsmaschine: steuert eine Kette von bis zu 32 intelligenten Zuführern über einen gerahmten RS-485-Bus mit Erkennung von Tasche, Spannung und Stau und meldet an EH3D-SERVER (am Rechner getesteter Kern und Simulator; Firmware nicht geschrieben, nichts an Hardware angeschlossen).|
|<img src="icons/repos/EH3D-NODE-PNP-HEAD.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑PNP‑HEAD](https://github.com/JuanenRac/EH3D-NODE-PNP-HEAD)|0.0.8|ESP32-S3-Knoten für den Düsenkopf einer Bestückungsmaschine: Z- und Drehachsen, Vakuumpumpe und Ventile mit Druckmessung, Abblasen, Beleuchtung und Sicherheitsverriegelungen; meldet an EH3D-SERVER (am Rechner getesteter Kern und Simulator; Firmware nicht geschrieben, nichts an Hardware angeschlossen).|

### 💠 PHOENIX-Projekte:
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-PHOENIX-PCB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑PCB](https://github.com/JuanenRac/EH3D-PHOENIX-PCB)|0.3.5|EDA-Umgebung: Schaltplaneingabe, Platinenlayout, Verifikationswerkzeuge, Schaltungssimulation und Spezialmodule für Schaltnetzteile (SMPS) und HF.|
|<img src="icons/repos/EH3D-PHOENIX-CAD.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑CAD](https://github.com/JuanenRac/EH3D-PHOENIX-CAD)|0.2.6|Parametrisches mechanisches CAD für den Entwurf von Gehäusen, Chassis und Kühlkörpern.|
|<img src="icons/repos/EH3D-PHOENIX-3DP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑3DP](https://github.com/JuanenRac/EH3D-PHOENIX-3DP)|0.2.2|Bereitet 3D-Drucke vor: liest STL-, OBJ- und 3MF-Modelle, enthält 120 Druckerprofile, slict zu G-Code mit sicheren Temperaturgrenzen und spricht mit Moonraker, OctoPrint und EH3D-SERVER (nur mit Simulatoren getestet).|
|<img src="icons/repos/EH3D-DESIGN-VERIFIER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DESIGN‑VERIFIER](https://github.com/JuanenRac/EH3D-DESIGN-VERIFIER)|0.1.1|Umfassender Engineering-Verifizierer für Kreuzvalidierungen und die Qualitätskontrolle des Entwurfs.|
|<img src="icons/repos/EH3D-VALIDATION-LAB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑VALIDATION‑LAB](https://github.com/JuanenRac/EH3D-VALIDATION-LAB)|0.1.0|Testumgebung für die Verwaltung der Referenz-Anwendungsfälle und der Regressionstests des Systems.|
|<img src="icons/repos/EH3D-DESIGN-HISTORY.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DESIGN‑HISTORY](https://github.com/JuanenRac/EH3D-DESIGN-HISTORY)|0.1.0|Versionskontrollsystem, das den semantischen Verlauf und die logische Entwicklung des Entwurfs speichert.|
|<img src="icons/repos/EH3D-PROJECT-PASSPORT.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PROJECT‑PASSPORT](https://github.com/JuanenRac/EH3D-PROJECT-PASSPORT)|0.1.1|Generator des speicherbaren und reproduzierbaren technischen Passes für die vollständige Projektprüfung.|
|<img src="icons/repos/EH3D-COMPONENT-INTELLIGENCE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑COMPONENT‑INTELLIGENCE](https://github.com/JuanenRac/EH3D-COMPONENT-INTELLIGENCE)|0.0.9|Fortgeschrittene technische Datenbank, angereichert mit Metadaten zu elektronischen Bauteilen.|
|<img src="icons/repos/EH3D-MANUFACTURING-PROFILE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑MANUFACTURING‑PROFILE](https://github.com/JuanenRac/EH3D-MANUFACTURING-PROFILE)|0.1.0|Profilverwaltung für die Fähigkeiten der jeweiligen Fertigungsmaschinen und die technischen Einschränkungen der Lieferanten.|
|<img src="icons/repos/EH3D-THERMAL-LAB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑THERMAL‑LAB](https://github.com/JuanenRac/EH3D-THERMAL-LAB)|0.0.8|Labor für progressive thermische Simulation, direkt mit dem physischen Entwurf gekoppelt.|
|<img src="icons/repos/EH3D-LAB-BRIDGE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑LAB‑BRIDGE](https://github.com/JuanenRac/EH3D-LAB-BRIDGE)|0.1.0|Korrelationsmodul als direkte Brücke zwischen Simulationsdaten und realen Labormessungen.|
|<img src="icons/repos/EH3D-DESIGN-EXPLORER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DESIGN‑EXPLORER](https://github.com/JuanenRac/EH3D-DESIGN-EXPLORER)|0.1.1|Explorationsumgebung zum Vergleichen und Analysieren von Entwurfsalternativen oder -zweigen.|

### 💠 ANDROID/IOS-Projekte:
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-ANDROID-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑ANDROID‑CONTROL](https://github.com/JuanenRac/EH3D-ANDROID-CONTROL)|0.3.4|Android-App als Client von EH3D-SERVER.|
|<img src="icons/repos/EH3D-IOS-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑IOS‑CONTROL](https://github.com/JuanenRac/EH3D-IOS-CONTROL)|0.3.3|iOS-App als Client von EH3D-SERVER.|
|<img src="icons/repos/EH3D-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑WATCH](https://github.com/JuanenRac/EH3D-WATCH)|0.0.4|Uhren-Client: zeigt den Zustand der Maschinen und bittet nur um eine Pause ihrer Aufträge, nie um einen Not-Halt; nur gegen einen Simulator erprobt.|

### 🛠️ Ergänzende Werkzeuge
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Version&nbsp;&nbsp;|Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-VISION-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑VISION‑STUDIO](https://github.com/JuanenRac/EH3D-VISION-STUDIO)|0.2.4|Findet runde Passmarken in einem Bild, wandelt Pixel in Millimeter um, korrigiert die Verzeichnung des Objektivs und berechnet Drehung und Verschiebung einer Platine; die Live-Kamera, das neuronale Netz und das Fenster sind geplant.|
|<img src="icons/repos/EH3D-AUTOLEVEL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑AUTOLEVEL](https://github.com/JuanenRac/EH3D-AUTOLEVEL)|0.2.4|Topografischer Höhennetz-Prozessor (Z-Probing) und G-Code-Interpolation für den Oberflächenausgleich.|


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

**SYNWAVE** ist ein Projekt für einen digitalen FM- und DAB-Sender mit Exciter: Server, Web-Studio, lokales Bedienfeld, Mobil- und Uhren-Clients, die Signalkette, FPGA, HF und die Hardware darum herum. Frequenzen und Leistungen sind Entwicklungsziele, keine Messergebnisse.

**Updater:** [SYNWAVE-UPDATER](https://github.com/JuanenRac/SYNWAVE-UPDATER) (frühe Version) findet, installiert und aktualisiert die Repositorys dieses Ökosystems, und [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) übergibt an ihn. Noch hat nicht jedes Repository eine Release; für die ohne Release gibt es in seinem Standardkanal nichts zu installieren.

<!-- progress:synwave -->
`\[█████████░░░░░░░░░░░] 45%` — Aus realen Daten berechnet: die Reife und der Nachweis, die jedes seiner 27 Repositories in seinem eigenen Manifest angibt, dazu seine veröffentlichten Versionen, seine Tests, sein grünes CI und seine Dokumentation in acht Sprachen. Der 100%-Meilenstein ist ein vollständig integriertes Ökosystem auf echter Hardware.
<!-- /progress:synwave -->

<!-- status:synwave -->
### 🚦 Status des Ökosystems

Für das gesamte Ökosystem aus realen Daten berechnet, nie von Hand; eine Ampel wird ab 90 % der Repositories grün, ab 60 % gelb und ab 30 % orange.

| Bereich | Status | Fortschritt | Hinweis |
| --- | :---: | --- | --- |
| Software | 🟠 | `████▊░░░░░ 48%` | 13 von 27 Repositories sind mindestens funktionsfähig, nach der Reife, die jedes in seinem eigenen Manifest angibt. |
| Tests | 🟡 | `███████▊░░ 78%` | 21 von 27 Repositories haben automatische Tests. |
| Kontinuierliche Integration | 🟢 | `██████████ 100%` | 27 von 27 Repositories haben den letzten CI-Lauf auf dem Hauptzweig grün. |
| Veröffentlichte Versionen | 🟢 | `█████████▎ 93%` | 25 von 27 Repositories haben mindestens eine Version veröffentlicht. |
| Dokumentation | 🟢 | `██████████ 100%` | 27 von 27 Repositories haben die README in den acht Sprachen. |
| Simulation | 🟡 | `████████▏░ 81%` | 22 von 27 Repositories wurden mindestens in einem Simulator geprüft. |
| Echte Hardware | 🔴 | `█▍░░░░░░░░ 14%` | 1 der 7 Repositories, die von Hardware abhängen, wurden auf dem Prüfstand oder im Feld geprüft; der Rest lief nie mit der echten Ausrüstung. |
| Produktion | 🔴 | `░░░░░░░░░░ 0%` | 0 von 27 Repositories sind etabliert oder im Produktivbetrieb. |
<!-- /status:synwave -->

> [!IMPORTANT]
> **Frühe Entwicklung.** Die Software wird ohne Hardware entwickelt und getestet. Standardmäßig sendet nichts, und nichts lief auf echter Hardware.

## 🏗️ Wie SYNWAVE aufgebaut ist

- **Server und Clients**: SYNWAVE-SERVER (TypeScript) bietet dem Web-Studio, den Apps und dem SDK HTTP, WebSocket und MQTT.
- **Signalkette**: Medienaufnahme, Kodierung, Multiplexen und Planung, danach die FPGA-Stufe und die HF-Steuerung mit Sendefreigabe.
- **Hardware**: Trägerplatine, Verstärkerstufen, Netzteile und Controller-Firmware sind Entwicklungsarbeit, keine fertigen Entwürfe.
- **Ohne Hardware**: die Geräte werden simuliert.

## 📁 Projektkatalog SYNWAVE

### Plattform und Clients
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-CORE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑CORE](https://github.com/JuanenRac/SYNWAVE-CORE) | 0.0.8 | Das gemeinsame Modell von SYNWAVE: die Verträge und Definitionen, auf denen die anderen Repositorys aufbauen. |
| <img src="icons/repos/SYNWAVE-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑DOCS](https://github.com/JuanenRac/SYNWAVE-DOCS) | 0.0.9 | Die öffentliche Dokumentation von SYNWAVE und die Werkzeuge, die die Marke zeichnen und die README-Dateien aller Repositorys schreiben. |
| <img src="icons/repos/SYNWAVE-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑SERVER](https://github.com/JuanenRac/SYNWAVE-SERVER) | 0.1.7 | Der Server von SYNWAVE: der einzige Ansprechpunkt der Clients für API, Zustand und Orchestrierung. |
| <img src="icons/repos/SYNWAVE-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑STUDIO](https://github.com/JuanenRac/SYNWAVE-STUDIO) | 0.1.7 | Die Webanwendung, um SYNWAVE von einem Computer aus zu konfigurieren und zu bedienen. |
| <img src="icons/repos/SYNWAVE-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑HMI](https://github.com/JuanenRac/SYNWAVE-HMI) | 0.1.1 | Die lokale Bedienkonsole des Geräts auf einem ESP32-P4-Touchdisplay. |
| <img src="icons/repos/SYNWAVE-HMI-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑HMI‑NETWORK](https://github.com/JuanenRac/SYNWAVE-HMI-NETWORK) | 0.0.1* | Die Netzwerkversion des lokalen Bildschirms, auf einem ESP32-P4-Touchdisplay mit Ethernet. |
| <img src="icons/repos/SYNWAVE-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑ANDROID](https://github.com/JuanenRac/SYNWAVE-ANDROID) | 0.0.7 | Die Android-App, um SYNWAVE vom Telefon oder Tablet aus zu überwachen und zu steuern. |
| <img src="icons/repos/SYNWAVE-IOS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑IOS](https://github.com/JuanenRac/SYNWAVE-IOS) | 0.0.1* | Die iPhone-App zum Überwachen und Steuern von SYNWAVE; noch auf keinem Gerät erprobt. |
| <img src="icons/repos/SYNWAVE-WATCH-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑WATCH‑ANDROID](https://github.com/JuanenRac/SYNWAVE-WATCH-ANDROID) | 0.0.3 | Die Wear-OS-App für Warnungen und eine kurze Statusübersicht am Handgelenk. |

### Signal- und Steuerkette
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-MEDIA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑MEDIA](https://github.com/JuanenRac/SYNWAVE-MEDIA) | 0.0.5 | Medieneingang: Quellen, Puffer, Resampling und Metadaten vor der Codierung. |
| <img src="icons/repos/SYNWAVE-ENCODER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑ENCODER](https://github.com/JuanenRac/SYNWAVE-ENCODER) | 0.0.9 | Die projekteigenen Codierungs-Engines von SYNWAVE. |
| <img src="icons/repos/SYNWAVE-MUX.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑MUX](https://github.com/JuanenRac/SYNWAVE-MUX) | 0.1.2 | Multiplexing je nach Rundfunkstandard, für FM und DAB. |
| <img src="icons/repos/SYNWAVE-BROADCAST.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑BROADCAST](https://github.com/JuanenRac/SYNWAVE-BROADCAST) | 0.0.5 | Planung und Koordination der ausgestrahlten Dienste: Profile, Kontinuität und Ausfallumschaltung. |
| <img src="icons/repos/SYNWAVE-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑CONTROL](https://github.com/JuanenRac/SYNWAVE-CONTROL) | 0.0.7 | Die Grenze zwischen Diensten und Hardware: Abstraktion, Treiber und Überwachung. |
| <img src="icons/repos/SYNWAVE-FPGA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑FPGA](https://github.com/JuanenRac/SYNWAVE-FPGA) | 0.0.7 | Das FPGA-Design: der Echtzeitteil des Signalwegs und seine Schutzlogik. |
| <img src="icons/repos/SYNWAVE-RF.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑RF](https://github.com/JuanenRac/SYNWAVE-RF) | 0.0.3 | HF-Steuerung: Profile, Sendefreigabe, Kalibrierdaten und Telemetrie. |
| <img src="icons/repos/SYNWAVE-RF-ANALYZER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑RF‑ANALYZER](https://github.com/JuanenRac/SYNWAVE-RF-ANALYZER) | 0.0.7 | Erfassung und Messung an einer ausgekoppelten Probe des Ausgangssignals. |

### Hardware und Firmware
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-HARDWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑HARDWARE](https://github.com/JuanenRac/SYNWAVE-HARDWARE) | 0.0.1 | Die Entwurfsdateien der Trägerplatine: Wandler, Takte, HF-Kleinsignal und Verriegelung. |
| <img src="icons/repos/SYNWAVE-PA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑PA](https://github.com/JuanenRac/SYNWAVE-PA) | 0.0.2 | Der Entwurf getrennter FM- und DAB-Endstufen mit Filtern und Kühlung. |
| <img src="icons/repos/SYNWAVE-POWER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑POWER](https://github.com/JuanenRac/SYNWAVE-POWER) | 0.0.2 | Der Entwurf von Stromversorgung, Gleichstromverteilung, Schutz und Einschaltreihenfolge. |
| <img src="icons/repos/SYNWAVE-FIRMWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑FIRMWARE](https://github.com/JuanenRac/SYNWAVE-FIRMWARE) | 0.0.3 | Die Firmware der Controller in den Modulen: Endstufenpaletten, Netzteile und Hilfsüberwachung. |

### Unterstützung
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-OS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑OS](https://github.com/JuanenRac/SYNWAVE-OS) | 0.0.9 | Das Linux-Abbild des Rechenmoduls mit Diensten, Aktualisierung und Wiederherstellung. |
| <img src="icons/repos/SYNWAVE-INFRA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑INFRA](https://github.com/JuanenRac/SYNWAVE-INFRA) | 0.0.2 | Auslieferung: Paketierung, Signierung, Komponentenlisten, Bereitstellung und Rücknahme. |
| <img src="icons/repos/SYNWAVE-TOOLS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑TOOLS](https://github.com/JuanenRac/SYNWAVE-TOOLS) | 0.0.7 | Entwicklerwerkzeuge: Prüfer, Diagnose, Protokollanalyse und Laborhilfen. |
| <img src="icons/repos/SYNWAVE-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑UPDATER](https://github.com/JuanenRac/SYNWAVE-UPDATER) | 0.0.4 | Findet, installiert und aktualisiert die SYNWAVE-Repositorys; eine frühe Version. |
| <img src="icons/repos/SYNWAVE-TEST.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑TEST](https://github.com/JuanenRac/SYNWAVE-TEST) | 0.0.7 | Simulatoren, Konformitätsvektoren und Prüfstände für das gesamte Ökosystem. |
| <img src="icons/repos/SYNWAVE-SDK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑SDK](https://github.com/JuanenRac/SYNWAVE-SDK) | 0.0.7 | Client-Bibliotheken für Programme, die die öffentliche API von SYNWAVE nutzen. |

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

**NEXUSWAVE** ist ein Projekt für eine Plattform für analogen FM-Rundfunk: IP-Audio, Verarbeitung, Stereo-MPX und RDS auf dem MPX-Basisband, Überwachung und Aufsicht über Sender durch Feldknoten, einen Server und ein Web-Studio. Es erzeugt und verstärkt keine HF.

**Updater:** [NEXUSWAVE-UPDATER](https://github.com/JuanenRac/NEXUSWAVE-UPDATER) (frühe Version) findet, installiert und aktualisiert die Repositorys dieses Ökosystems, und [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) übergibt an ihn. Noch hat nicht jedes Repository eine Release; für die ohne Release gibt es in seinem Standardkanal nichts zu installieren.

<!-- progress:nexuswave -->
`\[██████████▎░░░░░░░░░] 51%` — Aus realen Daten berechnet: die Reife und der Nachweis, die jedes seiner 25 Repositories in seinem eigenen Manifest angibt, dazu seine veröffentlichten Versionen, seine Tests, sein grünes CI und seine Dokumentation in acht Sprachen. Der 100%-Meilenstein ist ein vollständig integriertes Ökosystem auf echter Hardware.
<!-- /progress:nexuswave -->

<!-- status:nexuswave -->
### 🚦 Status des Ökosystems

Für das gesamte Ökosystem aus realen Daten berechnet, nie von Hand; eine Ampel wird ab 90 % der Repositories grün, ab 60 % gelb und ab 30 % orange.

| Bereich | Status | Fortschritt | Hinweis |
| --- | :---: | --- | --- |
| Software | 🟡 | `███████▋░░ 76%` | 19 von 25 Repositories sind mindestens funktionsfähig, nach der Reife, die jedes in seinem eigenen Manifest angibt. |
| Tests | 🟢 | `█████████▎ 92%` | 23 von 25 Repositories haben automatische Tests. |
| Kontinuierliche Integration | 🟢 | `██████████ 100%` | 25 von 25 Repositories haben den letzten CI-Lauf auf dem Hauptzweig grün. |
| Veröffentlichte Versionen | 🟢 | `█████████▎ 92%` | 23 von 25 Repositories haben mindestens eine Version veröffentlicht. |
| Dokumentation | 🟢 | `██████████ 100%` | 25 von 25 Repositories haben die README in den acht Sprachen. |
| Simulation | 🟡 | `████████▊░ 88%` | 22 von 25 Repositories wurden mindestens in einem Simulator geprüft. |
| Echte Hardware | 🔴 | `█▏░░░░░░░░ 11%` | 1 der 9 Repositories, die von Hardware abhängen, wurden auf dem Prüfstand oder im Feld geprüft; der Rest lief nie mit der echten Ausrüstung. |
| Produktion | 🔴 | `░░░░░░░░░░ 0%` | 0 von 25 Repositories sind etabliert oder im Produktivbetrieb. |
<!-- /status:nexuswave -->

> [!IMPORTANT]
> **Frühe Entwicklung.** Die Software wird ohne Hardware entwickelt und getestet. Es wurde noch keine Platine entworfen, und nichts lief auf echter Hardware.

## 🏗️ Wie NEXUSWAVE aufgebaut ist

- **Knoten**: Feldknoten machen aus IP-Audio Stereo-MPX mit RDS, verarbeiten Audio, überwachen das Signal und beaufsichtigen kompatible Sender.
- **Server und Clients**: NEXUSWAVE-SERVER (TypeScript) spricht HTTP, WebSocket und MQTT mit den Knoten, dem Web-Studio, den Apps und dem SDK.
- **Autonomie**: der Server ist kein einzelner Ausfallpunkt; jeder Knoten soll ohne ihn weiterarbeiten.
- **Ohne Hardware**: ein Knotensimulator schreibt die Nachrichten des Vertrags.

## 📁 Projektkatalog NEXUSWAVE

### Plattformbasis und Verträge
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-CORE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑CORE](https://github.com/JuanenRac/NEXUSWAVE-CORE) | 0.0.6 | Gemeinsame Verträge, Modelle und Schemata von NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-API.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑API](https://github.com/JuanenRac/NEXUSWAVE-API) | 0.0.7 | Versionierter HTTP-, WebSocket- und MQTT-Vertrag von NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-SDK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑SDK](https://github.com/JuanenRac/NEXUSWAVE-SDK) | 0.0.7 | Client-Bibliotheken der NEXUSWAVE-API. |
| <img src="icons/repos/NEXUSWAVE-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑DOCS](https://github.com/JuanenRac/NEXUSWAVE-DOCS) | 0.0.6 | Dokumentation, Marke und README-Generator von NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-TEST.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑TEST](https://github.com/JuanenRac/NEXUSWAVE-TEST) | 0.0.4 | Simulatoren, Konformitätsvektoren und Prüfstände von NEXUSWAVE. |

### Audio, Knoten und Hardware
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-AUDIO-DSP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑AUDIO‑DSP](https://github.com/JuanenRac/NEXUSWAVE-AUDIO-DSP) | 0.0.6 | Wiederverwendbare DSP-Algorithmen sowie MPX- und RDS-Engine. |
| <img src="icons/repos/NEXUSWAVE-FIRMWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑FIRMWARE](https://github.com/JuanenRac/NEXUSWAVE-FIRMWARE) | 0.0.7 | Gemeinsame Embedded-Software der NEXUSWAVE-Knoten. |
| <img src="icons/repos/NEXUSWAVE-NODE-IP-MPX.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑IP‑MPX](https://github.com/JuanenRac/NEXUSWAVE-NODE-IP-MPX) | 0.0.8 | IP-Audio zu Stereo-MPX und RDS. |
| <img src="icons/repos/NEXUSWAVE-NODE-RDS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑RDS](https://github.com/JuanenRac/NEXUSWAVE-NODE-RDS) | 0.0.8 | Knoten für die RDS-Erzeugung. |
| <img src="icons/repos/NEXUSWAVE-NODE-AUDIO-PROCESSOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑AUDIO‑PROCESSOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-AUDIO-PROCESSOR) | 0.0.6 | Knoten für Audioverarbeitung und Quellenredundanz. |
| <img src="icons/repos/NEXUSWAVE-NODE-MONITOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑MONITOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-MONITOR) | 0.0.7 | Monitor und Analysator für Audio, MPX und RDS. |
| <img src="icons/repos/NEXUSWAVE-NODE-TRANSMITTER-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑TRANSMITTER‑CONTROL](https://github.com/JuanenRac/NEXUSWAVE-NODE-TRANSMITTER-CONTROL) | 0.0.6 | Telemetrie, Alarme und autorisierte Steuerung von Sendern. |
| <img src="icons/repos/NEXUSWAVE-HARDWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑HARDWARE](https://github.com/JuanenRac/NEXUSWAVE-HARDWARE) | 0.0.2 | Elektronik, Mechanik und analoge MPX-Kette. |
| <img src="icons/repos/NEXUSWAVE-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑HMI](https://github.com/JuanenRac/NEXUSWAVE-HMI) | 0.1.0 | Lokaler Touchscreen zur Bedienung. |
| <img src="icons/repos/NEXUSWAVE-HMI-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑HMI‑NETWORK](https://github.com/JuanenRac/NEXUSWAVE-HMI-NETWORK) | 0.0.1* | Die Netzwerkversion des lokalen Bildschirms, auf einem ESP32-P4-Touchdisplay mit Ethernet. |

### Server und Dienste
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑SERVER](https://github.com/JuanenRac/NEXUSWAVE-SERVER) | 0.1.0 | API-Server von NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NETWORK](https://github.com/JuanenRac/NEXUSWAVE-NETWORK) | 0.0.3 | Transport, Erkennung und sichere Kommunikation. |
| <img src="icons/repos/NEXUSWAVE-MONITORING.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑MONITORING](https://github.com/JuanenRac/NEXUSWAVE-MONITORING) | 0.0.7 | Telemetrie- und Alarmdienst des Servers. |

### Clients und Werkzeuge
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Beschreibung&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-UI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑UI](https://github.com/JuanenRac/NEXUSWAVE-UI) | 0.0.4 | Gemeinsame Web-Komponenten und Designregeln. |
| <img src="icons/repos/NEXUSWAVE-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑STUDIO](https://github.com/JuanenRac/NEXUSWAVE-STUDIO) | 0.1.2 | Webkonsole von NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑ANDROID](https://github.com/JuanenRac/NEXUSWAVE-ANDROID) | 0.0.6 | Fernbedienung und Überwachung auf Android. |
| <img src="icons/repos/NEXUSWAVE-IOS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑IOS](https://github.com/JuanenRac/NEXUSWAVE-IOS) | 0.0.1* | Fernbedienung und Überwachung auf dem iPhone; noch auf keinem Gerät erprobt. |
| <img src="icons/repos/NEXUSWAVE-WATCH-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑WATCH‑ANDROID](https://github.com/JuanenRac/NEXUSWAVE-WATCH-ANDROID) | 0.0.3 | Zustand und Alarme auf einer Wear-OS-Uhr. |
| <img src="icons/repos/NEXUSWAVE-TOOLS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑TOOLS](https://github.com/JuanenRac/NEXUSWAVE-TOOLS) | 0.0.5 | Werkzeuge für Test, Diagnose und Wartung. |
| <img src="icons/repos/NEXUSWAVE-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑UPDATER](https://github.com/JuanenRac/NEXUSWAVE-UPDATER) | 0.0.5 | Findet, installiert und aktualisiert die NEXUSWAVE-Repositorys; eine frühe Version. |

---

# 🧰 TOOLS

<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/TOOLS_BANNER.svg" alt="Banner des TOOLS-Ökosystems" width="100%">
</p>

Neben den sechs Ökosystemen gibt es eine siebte Gruppe: eigenständige Werkzeuge, die für sich stehen und mit der Zeit wachsen.

**Updater:** keinen eigenen; [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) ist eines seiner Werkzeuge und übergibt an den Updater jedes der sechs Ökosysteme, die einen haben.

<!-- progress:electro-hobby-3d -->
`\[██████████░░░░░░░░░░] 50%` — Aus realen Daten berechnet: die Reife und der Nachweis, die jedes seiner 4 Repositories in seinem eigenen Manifest angibt, dazu seine veröffentlichten Versionen, seine Tests, sein grünes CI und seine Dokumentation in acht Sprachen. Der 100%-Meilenstein ist ein vollständig integriertes Ökosystem auf echter Hardware.
<!-- /progress:electro-hobby-3d -->

<!-- status:electro-hobby-3d -->
### 🚦 Status des Ökosystems

Für das gesamte Ökosystem aus realen Daten berechnet, nie von Hand; eine Ampel wird ab 90 % der Repositories grün, ab 60 % gelb und ab 30 % orange.

| Bereich | Status | Fortschritt | Hinweis |
| --- | :---: | --- | --- |
| Software | 🟠 | `█████░░░░░ 50%` | 2 von 4 Repositories sind mindestens funktionsfähig, nach der Reife, die jedes in seinem eigenen Manifest angibt. |
| Tests | 🟡 | `███████▌░░ 75%` | 3 von 4 Repositories haben automatische Tests. |
| Kontinuierliche Integration | 🟢 | `██████████ 100%` | 4 von 4 Repositories haben den letzten CI-Lauf auf dem Hauptzweig grün. |
| Veröffentlichte Versionen | 🟢 | `██████████ 100%` | 4 von 4 Repositories haben mindestens eine Version veröffentlicht. |
| Dokumentation | 🟢 | `██████████ 100%` | 4 von 4 Repositories haben die README in den acht Sprachen. |
| Simulation | 🟠 | `█████░░░░░ 50%` | 2 von 4 Repositories wurden mindestens in einem Simulator geprüft. |
| Echte Hardware | 🟢 | `██████████ 100%` | 2 der 2 Repositories, die von Hardware abhängen, wurden auf dem Prüfstand oder im Feld geprüft; der Rest lief nie mit der echten Ausrüstung. |
| Produktion | 🔴 | `░░░░░░░░░░ 0%` | 0 von 4 Repositories sind etabliert oder im Produktivbetrieb. |
<!-- /status:electro-hobby-3d -->

## 🧭 Was die Gruppe Tools abdeckt

Die Gruppe enthält die Programme oberhalb der Ökosysteme, die keines davon benötigen. Der **Actions-Monitor** überwacht die Workflows aller Repositories auf einer lokalen Seite, in einer vollständigen Ausgabe (mit Wächter) und einer Lite-Ausgabe, und an beide lässt sich ein KI-Werkzeug anbinden; außerdem gibt es die Panels des Wächters als Daten, einen Modus mit wenig Kontingent, eine GitHub-App nur zum Lesen und das zentrale Panel dieses Profils als Basis. Der **Updater der Suite** übergibt an den Updater jedes Ökosystems. Das Dashboard gibt der Gruppe einen eigenen Tab mit Version, Release, CI und Tests jedes Werkzeugs; Fortschritt und Status werden wie die der anderen sechs berechnet.

## 📁 Projektkatalog TOOLS

| Werkzeug&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Version&nbsp;&nbsp; | Was es ist&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/TOOLS-GITHUB-ACTIONS-MONITOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[TOOLS‑GITHUB‑ACTIONS‑MONITOR](https://github.com/JuanenRac/TOOLS-GITHUB-ACTIONS-MONITOR) | 2.2.7 | Überwacht die GitHub-Actions-Workflows aller deiner Repositories und zeigt auf einer lokalen Seite in acht Sprachen, was rot ist, hängt oder wartet, mit Metriken für Grafana. |
| <img src="icons/repos/TOOLS-GITHUB-ACTIONS-MONITOR-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[TOOLS‑GITHUB‑ACTIONS‑MONITOR‑ANDROID](https://github.com/JuanenRac/TOOLS-GITHUB-ACTIONS-MONITOR-ANDROID) | 0.1.4 | Android-App des Monitors: Status und Alarme deines eigenen Monitors auf dem Handy lesen (vorläufig; noch auf keinem Handy erprobt). |
| <img src="icons/repos/TOOLS-GITHUB-ACTIONS-MONITOR-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[TOOLS‑GITHUB‑ACTIONS‑MONITOR‑WATCH](https://github.com/JuanenRac/TOOLS-GITHUB-ACTIONS-MONITOR-WATCH) | 0.0.2 | Smartwatch-Begleiter (Wear OS) der Android-App: ein Blick auf den CI-Status und die Alarme (nur Grundgerüst; noch nichts gebaut). |
| <img src="icons/repos/ELECTRO-HOBBY-3D-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ELECTRO‑HOBBY‑3D‑UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) | 0.2.3 | Das eine Fenster und die eine Kommandozeile, die an den Updater jedes Ökosystems übergeben. |

\---

## 🤝 Mitwirken

Jedes Ökosystem ist eine eigene Initiative mit eigenen Projekten. Jedes Projekt hat seine eigenen Mitrichtlinien. Bitte beachten Sie einzelne Repositories für technische Details.

Issue-Labels sind über jedes HYDRA-UMC-Repository hinweg von [`.github/labels.yml`](.github/labels.yml) in demselben Repository standardisiert und durch [`.github/workflows/sync-labels.yml`](.github/workflows/sync-labels.yml) synchronisiert – bearbeiten Sie diese eine Datei, um ein Label überall auf einmal zu ändern, anstatt manuell pro Repository. Im Gegensatz zum Dashboard unten ist diese Liste statisch (eine echte GitHub Actions-Matrix, keine dynamische Erkennung) – ein neu hinzugefügtes Repository benötigt dort ebenfalls einen Eintrag und nicht nur ein echtes `hydra-umc.project.json`.

Ein Live-Status-Dashboard, das jedes öffentliche Repository der sechs Ökosysteme abdeckt – jedes einzelne entdeckt durch sein eigenes Manifest (`hydra-umc.project.json`, `urtc.project.json`, `armor.project.json`, `eh3d.project.json`, `synwave.project.json`, `nexuswave.project.json` sowie `electro-hobby-3d.project.json` für die übergeordneten Ökosystem-Repositories), direkt aus dem Standard-Branch jedes Repositories ohne feste Liste gelesen –, wird von [`.github/workflows/build-dashboard.yml`](.github/workflows/build-dashboard.yml) unmittelbar bei einem Push eines Projekts (das repo-eigene `dashboard-dispatch.yml`) und als Sicherheitsnetz zweimal pro Stunde neu generiert und über GitHub Pages von `docs/` bereitgestellt: [**juanenrac.github.io/JuanenRac**](https://juanenrac.github.io/JuanenRac/). Es zeigt Stack, Bereitstellungsziel und aktuelle Version, eine echte Reifeklassifizierung pro Projekt (Scaffolding / Functional / Established / Production, jeweils bestimmt aus dem CHANGELOG des Projekts – siehe [`HYDRA-UMC-UPDATER/registry.py`](https://github.com/JuanenRac/HYDRA-UMC-UPDATER/blob/main/src/hydra_umc_updater/registry.py)), seine Rolle (API / UI / CLI / Firmware / Library / Service / Tool), einen Familie/Eltern-Kind-Baum und projektbezogene Hinweise dazu, was heute implementiert ist. [`ecosystem-catalog.json`](ecosystem-catalog.json) listet diese Ökosysteme und ihre Manifeste an einem Ort auf, und der Dashboard-Build verweigert die Ausführung, wenn jemals beide voneinander abweichen.

Der Tab **Code** des Dashboards zeigt die Zeilen an Code, Kommentaren, Tests und Dokumentation jedes Repositorys, mit gestapelten Balken für Code, Tests und Dokumentation, der Mischung der Programmiersprachen, einem täglichen Verlauf und einer Tabelle, die sich nach Repository, Ökosystem und Typ sortieren und filtern lässt. Die Ansicht **Änderungen** liest das CHANGELOG jedes Repositorys: Versionen, Einträge, die Art jedes Eintrags (Korrektur, neu, Sicherheit, Dokumentation...) anhand editierbarer Wörter, das Tempo der GitHub-Tags, eine Rangliste, die Einträge jeder Version und einen Export der Tabelle als CSV oder JSON. [`.github/workflows/code-stats.yml`](.github/workflows/code-stats.yml) zählt alles einmal täglich auf flachen Klonen mit [`scripts/code_stats.py`](scripts/code_stats.py) und den Regeln aus [`code-stats-config.json`](code-stats-config.json); siehe [`docs/CODE_STATS.md`](docs/CODE_STATS.md). Die Zeilen werden für sieben Gruppen gezählt: die sechs Ökosysteme und Tools (der Actions-Monitor und der Updater der Suite), das auch ein Filter und eine Reihe der Diagramme ist.

Das Dashboard sagt, was es abdeckt, und bleibt nicht stehen, wenn GitHub einen Lesezugriff verweigert. Neben den Ökosystem-Zählern nennt eine Karte die öffentlichen Repositories des Inhabers, wie viele die Seite listet und wie viele kein Manifest haben (die Karte **Nicht zugeordnet** nennt sie), und ein Hinweis führt die seit der letzten Seite neuen, archivierten oder verschwundenen Repositories auf. Seine Lesezugriffe auf die GitHub-API werden gespeichert: ein Repository ohne Änderung seit dem letzten Lesen wird nicht erneut gelesen, eine unveränderte Antwort (ETag) kostet kein Kontingent, und ist das Kontingent aufgebraucht oder antwortet GitHub nicht, behält die Seite die letzte gute Antwort, mit ihrem Alter gekennzeichnet, statt den Build scheitern zu lassen ([`docs/GITHUB_READS.md`](docs/GITHUB_READS.md)). Was ein roter Build ist, hat eine einzige Definition, [`scripts/ci_rules.py`](scripts/ci_rules.py), geprüft an denselben Fällen wie der lokale Actions-Monitor ([`docs/CI_RED_CONTRACT.md`](docs/CI_RED_CONTRACT.md)).

Der Tab **Builds** ergänzt die Geschwindigkeit der Workflows (p50 und p95 der erfolgreichen Läufe), die Wartezeit eines Laufs in der Warteschlange und die Workflows, die auf demselben Commit erst fehlschlagen und dann durchlaufen, mit denselben Definitionen wie der lokale Actions-Monitor. Der Tab **Skripte** ergänzt die Funde eines Workflow-Linters mit den drei Stufen des Monitors (Information, Warnung, Fehler), gezählt nach Ökosystem, Typ und Regel; seine fünf Regeln lassen sich in `code-stats-config.json` abschalten oder anders einstufen; die Übersicht zeigt die Gruppe **Tools** (der Actions-Monitor und der Updater der Suite) mit der Version jedes Werkzeugs, einem Fortschrittsbalken und einem Filter, und das Abzeichen des Profils zählt die sechs Ökosysteme plus Tools. Die Wartezeit in der Warteschlange ist die des gesamten Laufs (von der Erstellung bis zum Start), nicht die jedes Jobs wie im lokalen Monitor, damit keine zusätzlichen API-Lesevorgänge nötig sind.

## 🧭 GitHub-Zusammenarbeit

Das [GitHub-Kollaborationsmodell](docs/GITHUB_COLLABORATION.md) definiert ein zentrales Wiki, ein Ökosystem-Projekt, Diskussionsbereiche, Freigabekriterien und die gemeinsame Automatisierungsgrenze. Die zentral gepflegten [Issue-Formulare](.github/ISSUE_TEMPLATE/) und die [Pull-Request-Vorlage](.github/PULL_REQUEST_TEMPLATE.md) machen Software-, Hardware-Validierungs- und Dokumentationsarbeiten nachvollziehbar, ohne Projekthandbücher zu duplizieren.

Der Community-Health-Workflow ist standardmäßig manuell und erfolgt als Trockenlauf. Sobald `COMMUNITY\_HEALTH\_SYNC\_TOKEN` konfiguriert ist, kann er nur diese verwalteten Vorlagen in jedes Repository kopieren, das ein HYDRA-UMC-Manifest veröffentlicht; er löscht niemals eine projektspezifische Vorlage.

**Copyright (C) 2026 JuanenRac (Electro Hobby 3D)** – GPL-3.0-Lizenz.

