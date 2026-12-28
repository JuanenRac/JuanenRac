<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/ELECTRO_HOBBY_3D_BANNER.svg" alt="Electro Hobby 3D Banner" width="100%">
</p>

# Electro Hobby 3D 🤖🚀

<p align="center">
  🇺🇸 <a href="README.md">English</a> |
  <a href="README\_spa.md">🇪🇸 Español</a> |
  <a href="README\_fra.md">🇫🇷 Français</a> |
  <b>🇮🇹 Italiano</b> |
  <a href="README\_deu.md">🇩🇪 Deutsch</a> |
  <a href="README\_zho.md">🇨🇳 简体中文</a> |
  <a href="README\_jpn.md">🇯🇵 日本語</a> |
  <a href="README\_por.md">🇵🇹 Português</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0-blue.svg" alt="License GPL 3.0">
  <img src="https://img.shields.io/badge/Hardware-CERN%20OHL--S-orange.svg" alt="Hardware CERN OHL">
  <img src="https://img.shields.io/badge/Ecosystems-6%20%2B%20Tools-00E5FF.svg" alt="Sei ecosistemi e il gruppo Strumenti">
</p>

Sei ecosistemi ingegneristici indipendenti, un unico autore. **HYDRA-UMC** è una piattaforma di robotica industriale multistrato, che spazia dal firmware in tempo reale all'IA cognitiva. **URTC** è il suo sottosistema universale per gli strumenti robotici: firmware in tempo reale e strumenti desktop/web per l'effettore finale di un robot, sviluppato come prodotto autonomo con versionamento e strumenti di manutenzione indipendenti. **A.R.M.O.R.** è un ecosistema separato e pubblico di sicurezza perimetrale e domotica: rilevamento di presenza radar, monitoraggio solare ed elettrico, e un coordinatore centrale con client web e mobili. **EH3D Fabrication Suite** è un ecosistema software integrato per la prototipazione di PCB, la preparazione CAM, l'ispezione tramite visione artificiale, la gestione Pick \& Place e il controllo CNC/Laser interfacciato con l'hardware HYDRA-UMC e macchinari d'officina specializzati. **SYNWAVE** e **NEXUSWAVE** sono due ecosistemi di radiodiffusione nella loro prima fase: SYNWAVE per trasmettitori digitali FM e DAB, NEXUSWAVE per la FM analogica sulla banda base MPX. Entrambi sono in una fase iniziale e nulla è stato provato su hardware reale.


## 🚦 Stato del progetto

Ogni riga è una parte di questo repository e il semaforo dice a che punto è oggi. È scritta in base a ciò che il repository può mostrare (test, compilazioni, esecuzioni), non a ciò che è previsto.

🟢 Fatto e verificato · 🟡 Funziona, con limiti noti · 🟠 Fatto a metà o non ancora verificato · 🔴 Non fatto o non funzionante

| Area | Stato | Cosa significa qui |
|---|---|---|
| Dashboard e monitoraggio | 🟡 | GitHub Actions ricostruisce il dashboard di stato quando cambia il suo codice o quando qualcuno avvia la build. Nessun flusso parte a tempo: il controllo della CI, la matrice di salute, il controllo dei link e il riepilogo dei rilasci si eseguono solo a mano. |
| Test | 🟢 | 965 test passano (`python -m unittest discover -s tests`): il catalogo, il monitoraggio, i banner, la creazione della roadmap delle sette bacheche (HYDRA-UMC, URTC, A.R.M.O.R., EH3D, SYNWAVE, NEXUSWAVE e Tools), la parità dei README e il pannello (le sue schede, i grafici, la sentinella e i sette gruppi allo stesso livello). |
| Catalogo e versioni | 🟢 | La Versione (l'ultima release pubblicata; `*` indica la versione del manifesto di un repository ancora senza release) e la Descrizione di ogni tabella di progetti sono compilate da script, e la CI fallisce se una delle due si discosta. |
| Barre di avanzamento | 🟢 | La percentuale di ogni ecosistema è calcolata da `scripts/ecosystem_progress.py` con la maturità e la prova che ogni repository dichiara nel proprio manifesto, più le sue versioni pubblicate, i suoi test, la CI verde e la documentazione in otto lingue, e si rinnova con il dashboard; il traguardo del 100% resta un ecosistema completamente integrato che funziona su hardware reale. |
| Parità in otto lingue | 🟢 | Gli otto file README mantengono le stesse sezioni, gli stessi link GitHub e lo stesso numero di righe di tabella, e un test fallisce se uno di essi diverge. |
| Hardware reale | 🟢 | Non applicabile: questo repository contiene il profilo e la sua automazione, nulla qui gira su hardware. |
| Documentazione | 🟢 | README in otto lingue con i sei ecosistemi, la guida alla collaborazione su GitHub e i file della community. |

**Provato su hardware reale, oltre a ciò che contano le tabelle di stato:** HYDRA-UMC è stato provato al banco, non nell'uso quotidiano. Il firmware e gli strumenti di URTC sono stati provati su una scheda STM32F303. L'app Android del monitor è stata usata su un telefono reale. Non provato o non confermato: iOS e Hailo. Nessuna scheda elettronica di nostro progetto è stata montata e nulla è certificato.

## 🧭 Su Electro Hobby 3D e il suo aggiornatore

**Electro Hobby 3D** è il laboratorio di JuanenRac: elettronica, robotica e software progettati, costruiti, programmati e provati nello stesso posto. Ogni repository si descrive con un manifest, ha la propria documentazione e dice cosa è stato provato e cosa no su hardware reale.

[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) è **l'aggiornatore dei sei ecosistemi che ne hanno uno**: una finestra e una riga di comando che passano il lavoro all'aggiornatore di ciascun ecosistema, i quali scoprono, installano e aggiornano i suoi repository. Ogni ecosistema qui sotto nomina il proprio.

| Ecosistema | Cos'è | Aggiornatore |
|---|---|---|
| **HYDRA-UMC** | Robotica industriale e controllo di macchine, dal firmware in tempo reale all'IA cognitiva | [HYDRA-UMC-UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER) |
| **URTC** | Firmware e strumenti per gli organi terminali di un robot | [URTC-UPDATER](https://github.com/JuanenRac/URTC-UPDATER) |
| **A.R.M.O.R.** | Sicurezza perimetrale e domotica | [ARMOR-UPDATER](https://github.com/JuanenRac/ARMOR-UPDATER) |
| **EH3D Fabrication Suite** | Prototipazione di PCB, CAM, CNC e laser, pick and place | [EH3D-UPDATER](https://github.com/JuanenRac/EH3D-UPDATER) |
| **SYNWAVE** | Trasmettitore ed eccitatore digitale FM e DAB | [SYNWAVE-UPDATER](https://github.com/JuanenRac/SYNWAVE-UPDATER) |
| **NEXUSWAVE** | Piattaforma di radiodiffusione FM analogica sulla banda base MPX | [NEXUSWAVE-UPDATER](https://github.com/JuanenRac/NEXUSWAVE-UPDATER) |

Un settimo gruppo, **Strumenti (Tools)**, ha una sezione propria più sotto.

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

Benvenuti nell'**ecosistema HYDRA-UMC**, una piattaforma di robotica industriale multistrato che spazia dal firmware in tempo reale a basso livello all'IA cognitiva di alto livello. Questa organizzazione ospita molti progetti specializzati progettati per lavorare in perfetta sintonia per l'automazione di micro-fabbriche e la robotica a sciame.

**Aggiornatore:** [HYDRA-UMC-UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER) rileva, installa e aggiorna i repository di questo ecosistema; [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) lo fa per tutti e sei.

## 📈 Avanzamento dell'ecosistema

<!-- progress:hydra-umc -->
`\[████████████░░░░░░░░] 60%` — Calcolato da dati reali: la maturità e la prova che ciascuno dei suoi 59 repository dichiara nel proprio manifesto, più le sue versioni pubblicate, i suoi test, la CI verde e la documentazione in otto lingue. Il traguardo del 100% è un ecosistema completamente integrato che funziona su hardware reale.
<!-- /progress:hydra-umc -->

<!-- status:hydra-umc -->
### 🚦 Stato dell'ecosistema

Calcolato per l'intero ecosistema da dati reali, mai a mano; una spia diventa verde dal 90 % dei repository, gialla dal 60 % e arancione dal 30 %.

| Area | Stato | Avanzamento | Nota |
| --- | :---: | --- | --- |
| Software | 🟢 | `█████████▊ 97%` | 57 repository su 59 sono almeno funzionali, secondo la maturità che ciascuno dichiara nel proprio manifesto. |
| Test | 🟢 | `██████████ 100%` | 59 repository su 59 hanno test automatici. |
| Integrazione continua | 🟢 | `██████████ 100%` | 59 repository su 59 hanno l'ultima esecuzione della CI sul ramo principale verde. |
| Versioni pubblicate | 🟢 | `██████████ 100%` | 59 repository su 59 hanno pubblicato almeno una versione. |
| Documentazione | 🟢 | `██████████ 100%` | 59 repository su 59 hanno il README nelle otto lingue. |
| Simulazione | 🟢 | `██████████ 100%` | 59 repository su 59 sono stati verificati almeno in un simulatore. |
| Hardware reale | 🔴 | `█▎░░░░░░░░ 13%` | 5 dei 38 repository che dipendono dall'hardware sono stati verificati al banco o sul campo; gli altri non hanno mai funzionato con l'apparecchiatura reale. |
| Produzione | 🔴 | `▊░░░░░░░░░ 8%` | 5 repository su 59 sono consolidati o in produzione. |
<!-- /status:hydra-umc -->

> \[!IMPORTANT]
> 🛠️ \*\*Progetto in pausa — costruzione dell'hardware reale.\*\* Lo sviluppo attivo è temporaneamente sospeso mentre la cella robotica fisica (telai, cablaggi, le reali schede Jetson Orin NX e STM32H757) viene assemblata concretamente, in modo che la prossima fase di lavoro disponga di hardware reale su cui eseguirsi e validarsi, e non solo di una barra di avanzamento. Il lavoro riprenderà una volta completato tale assemblaggio.

\---

## 🚀 Caratteristiche principali e scalabilità

* **Scalabilità multi-robot**: Supporta fino a 8 unità robotiche distribuite (3, 4, 5 e 6 DOF attuali; scalabile fino a 7, 8, 9 DOF e architetture a doppio robot nelle future versioni).
* **Stadio locale espandibile**: La scheda principale HYDRA-UMC accetta schede asse a innesto (driver TMC5160 via SPI) nelle sue tre porte PCIe, ottenendo uno **stadio locale a 6 assi** per compiti ausiliari come robot secondari, revolver ATC (cambio utensile automatico), sincronizzazione di nastri trasportatori o portali di tavola XYZ.

\---

## 🏗️ Architettura dell'ecosistema

L'ecosistema v1.1 è una piattaforma di prodotti a livelli: si basa su tecnologie consolidate Linux e Raspberry Pi anziché creare un nuovo sistema operativo o sostituire le API dei produttori.

1. **Base della piattaforma**: Un host NVIDIA Jetson Orin NX 16 GB esegue Linux e i servizi standard; la Raspberry Pi CM5 con Raspberry Pi OS ARM64 è la piattaforma pilota da banco che HYDRA-UMC-OS impacchetta oggi.
2. **Piattaforma e contratti**: **HYDRA-UMC-OS** raggruppa profili riproducibili, servizi, diagnostica e aggiornamenti su Raspberry Pi OS; **HYDRA-UMC-SDK** pubblica contratti con versione, client leggeri e banchi di conformità.
3. **Esecuzione in tempo reale**: Il firmware **HYDRA-UMC** gestisce i limiti di movimento, i watchdog e l'arresto di sicurezza su STM32H757/MCU; lo strumento stesso, e la sua autorità in tempo reale sull'effettore finale, appartengono al separato ecosistema **URTC** sottostante.
4. **Coordinamento e operazioni**: I servizi server, l'assegnazione dei lavori, la telemetria e la configurazione coordinano i dispositivi senza aggirare il limite di sicurezza della MCU.
5. **Interfacce operatore**: Studio, Suite, DSI, web, desktop, mobile e client CLI utilizzano i contratti dell'SDK.
6. **Percezione e intelligenza**: Visione, Hailo e i servizi cognitivi propongono osservazioni o piani; non possiedono alcuna autorità di sicurezza fisica.
7. **Ingegneria, industria e dati**: Digital Twin, HIL/fisica, gateway OPC-UA/MQTT/MTConnect e servizi di dati validano e integrano il sistema.

Per indicazioni sull'implementazione, iniziare con la documentazione pubblica di architettura e servizi in **HYDRA-UMC-OS**, quindi utilizzare i contratti e le regole di conformità in **HYDRA-UMC-SDK**. L'autorità di sicurezza della MCU è preservata in ogni flusso.

\---

## 🛠️ Stack tecnologico e Strumenti

L'ecosistema sfrutta uno stack moderno e ad alte prestazioni per un'affidabilità critica:

### 💠 Embedded e Tempo Reale (Esecuzione)

* **Microcontrollori**: STM32H757 (Cortex-M7 480 MHz + Cortex-M4 240 MHz), STM32G474 (170MHz), STM32F303.
* **Framework**: FreeRTOS (modalità AMP), CMSIS-DSP, STM32 HAL/LL.
* **Protocolli**: FDCAN (1Mbps/5Mbps), CAN-OTA, SPI (H757 ↔ Jetson), I2C, UART.
* **Cinematica**: Generazione profili ad S, Cinematica Inversa in tempo reale (IK).

### 🧠 IA Edge e Percezione (Intelligenza)

* **Acceleratori**: NVIDIA Jetson Orin NX 16 GB (100 TOPS), Hailo-8 (26 TOPS) per 8 flussi di telecamere simultanei.
* **Modelli**: YOLOv10 (Rilevamento), OpenVLA (Azione), Whisper (Voce), Llama-3 (Ragionamento).
* **Inter-nodo**: gRPC su Protobuf e scambio di metadati SPI-DMA ad alta velocità.

### 🌐 Backend e Coordinamento (Coordinamento)

* **Runtime**: Node.js 20+ (API), Rust 1.80+ (Orchestratore), Go (CLI).
* **Infrastruttura**: Express, Fastify, Socket.io (WebSocket), gRPC.
* **Database**: InfluxDB/TimescaleDB (Telemetria), Redis (Stato), SQLite.

### 💻 Dashboard e Interfaccia Utente (Interfaccia)

* **Web**: React 19, Vite, Three.js (Viewport 3D), Tailwind CSS.
* **Nativo**: Python 3.12/PySide6 (Suite), Kotlin (Android Nativo), Flutter 3.x (iOS \& DSI).

\---

## 📋 Requisiti di sistema

* **Nodo di calcolo**: NVIDIA Jetson Orin NX 16 GB con memoria NVMe/eMMC.
* **Hardware IA**: Moduli M.2 Hailo-8 (Key M).
* **Bus di campo**: Ethernet Gigabit per LAN e FDCAN (ISO 11898-1:2015) per gli attuatori.
* **OS Client**: Android 10+, iOS 15+, Windows 10/11 (High-DPI), Ubuntu 22.04 LTS.

\---

## 🔒 Sicurezza Industriale

* **Livello E-STOP**: Linea di emergenza cablata + Frame di emergenza CAN ad alta priorità (<1ms).
* **Sicurezza IA**: Zone di sicurezza 3D con interruzione automatica della coppia motore in caso di intrusione umana.
* **Sicurezza informatica**: Autenticazione stateless basata su JWT + mTLS per traffico inter-nodo sicuro.
* **Integrità**: F-RAM non volatile per l'audit del ciclo di vita degli strumenti e il ripristino dello stato.

\---

## 🔧 Hardware Hacking: Costruire la propria scheda carrier

La scheda controller del robot ospita un modulo **NVIDIA Jetson Orin NX 16 GB** sul proprio connettore, collegato in SPI allo STM32H757, che è il master di quel collegamento; la **Raspberry Pi CM5**, il cui doppio connettore Hirose DF40 ha un pinout fisso, ufficiale e pubblico (tabella 5 del datasheet della CM5 di Raspberry Pi), resta il percorso pilota da banco. Una scheda portante di terze parti compatibile è un progetto reale e realizzabile, non un esercizio di reverse engineering:

* **Inizia da qui**: [`HYDRA-UMC/docs/PINOUT\_CM5\_CARRIER.TXT`](https://github.com/JuanenRac/HYDRA-UMC/blob/main/docs/PINOUT_CM5_CARRIER.TXT) - quali pin fissi del CM5 questa scheda utilizza effettivamente (Ethernet, i 2 PHY USB3 SuperSpeed nativi, l'intestazione della ventola di raffreddamento lato CM5) e perché, riorganizzati per funzione dalla tabella ufficiale dei pin.
* **Il punto di accesso facile**: l'intestazione **GPIO standard a 40 pin del Raspberry Pi** (la stessa disposizione "B+" invariata dal 2014) è disposta su questa scheda esattamente come su qualsiasi Raspberry Pi: gli HAT RPi esistenti e gli strumenti GPIO funzionano senza modifiche. Alcune posizioni già utilizzate dal collegamento STM32 di questa scheda sono serigrafate/annotate per sapere quali saltare.
* **Per andare oltre**: [`docs/architecture.md`](https://github.com/JuanenRac/HYDRA-UMC/blob/main/docs/architecture.md) descrive come comunicano il Jetson Orin NX, il "Cervello cinematico" STM32H757 e il "Controller del robot" STM32G474 (il collegamento SPI con la H757 come master, FDCAN1 e la mailbox IPC CM7↔CM4) - il livello che un ridisegno della scheda portante dovrebbe preservare per restare compatibile con il firmware di questo progetto.
* Ciascun documento di pinout indica chiaramente se è **CONFERMATO** (preso direttamente da una tabella di datasheet ufficiale) o **PROPOSTO** (scelta di routing di questo progetto, aperta a variazioni su una carrier derivata) - leggere questa riga di stato prima di considerare un'assegnazione di segnale come definitiva.

Non si tratta di un tutorial guidato (non esiste una carrier "giusta" in assoluto per ogni caso d'uso), bensì del materiale di riferimento reale di cui un progettista hardware esperto ha bisogno per partire da una mappa di pin nota e funzionante anziché da un semplice datasheet.

\---

## 📁 Catalogo dei Progetti HYDRA-UMC

Nuovo nell'ecosistema? `./starter-kit.sh` (o `starter-kit.bat` su Windows) clona 13 repository principali — un set iniziale selezionato con cura — come directory sorelle all'interno di un'unica cartella: il layout standard presupposto da ogni script multi-repository qui presente. Un secondo argomento clona invece un intero ecosistema, rilevato dinamicamente tramite il suo manifesto: `hydra-umc`, `urtc`, `armor`, `eh3d` o `all` (ad esempio `./starter-kit.sh \~/work armor`). Eseguire nuovamente il comando è sicuro: tutto ciò che è già clonato rimane inalterato. Da lì, il programma di aggiornamento di ciascun ecosistema — o [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) per tutti e quattro — può verificare le versioni e compilare/aggiornare qualsiasi altro progetto.

### 🧱 Fondamenta della Piattaforma e Contratti

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-OS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OS](https://github.com/JuanenRac/HYDRA-UMC-OS)|0.7.2|Livello di piattaforma su Raspberry Pi OS per la CM5: profili, configurazione, diagnostica, servizi e aggiornamenti; non è una nuova distribuzione.|
|<img src="icons/repos/HYDRA-UMC-SDK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SDK](https://github.com/JuanenRac/HYDRA-UMC-SDK)|0.8.0.2|Contratti condivisi con versione, client leggeri e banchi di conformità per servizi, UI e adattatori CM5; non sostituisce le API dei produttori.|
|<img src="icons/repos/HYDRA-UMC-CONNECTOR-HUB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑CONNECTOR‑HUB](https://github.com/JuanenRac/HYDRA-UMC-CONNECTOR-HUB)|0.2.4|Registro dichiarativo e validatore dei manifesti degli adattatori per i connettori di macchine esterne.|

### 💠 Controllo Principale e Client Operatore

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC](https://github.com/JuanenRac/HYDRA-UMC)|0.3.7|Firmware di controllo del movimento principale per STM32H757/G474 con cinematica ad S.|
|<img src="icons/repos/HYDRA-UMC-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SERVER](https://github.com/JuanenRac/HYDRA-UMC-SERVER)|0.8.4.0|API Node.js headless e backend WebSocket per l'orchestrazione robotica.|
|<img src="icons/repos/HYDRA-UMC-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑STUDIO](https://github.com/JuanenRac/HYDRA-UMC-STUDIO)|0.8.3.2|Dashboard web avanzata basata su React per il monitoraggio e il controllo 3D del robot.|
|<img src="icons/repos/HYDRA-UMC-STUDIO-KIT.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑STUDIO‑KIT](https://github.com/JuanenRac/HYDRA-UMC-STUDIO-KIT)|0.0.7|Kit TypeScript condiviso dei client web di HYDRA-UMC: sessione, client HTTP, cronologia delle connessioni, preferenze e percorsi guidati.|
|<img src="icons/repos/HYDRA-UMC-SUITE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SUITE](https://github.com/JuanenRac/HYDRA-UMC-SUITE)|0.8.1.5|Applicazione desktop Python/Qt ad alte prestazioni per l'automazione industriale.|
|<img src="icons/repos/HYDRA-UMC-DSI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DSI](https://github.com/JuanenRac/HYDRA-UMC-DSI)|0.4.4|Interfaccia tattile dedicata basata su Flutter per display industriali da 7" (CM5).|
|<img src="icons/repos/HYDRA-UMC-ANDROID-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑ANDROID‑CONTROL](https://github.com/JuanenRac/HYDRA-UMC-ANDROID-CONTROL)|0.8.1.5|App mobile nativa in Kotlin con accesso biometrico per la gestione remota del robot.|
|<img src="icons/repos/HYDRA-UMC-IOS-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑IOS‑CONTROL](https://github.com/JuanenRac/HYDRA-UMC-IOS-CONTROL)|0.4.2|App mobile Flutter per iOS/iPadOS con sincronizzazione WebSocket in tempo reale.|
|<img src="icons/repos/HYDRA-UMC-EDITOR-URDF.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑EDITOR‑URDF](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-URDF)|0.2.5|Editor URDF grafico per validare e inviare modelli di robot al catalogo.|
|<img src="icons/repos/HYDRA-UMC-EDITOR-STL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑EDITOR‑STL](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-STL)|0.2.5|Editor di modelli STL desktop — trasforma, sostituisce, rimuove e aggiunge parti reali nel catalogo di modelli condiviso.|
| <img src="icons/repos/HYDRA-UMC-MESHES.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑MESHES](https://github.com/JuanenRac/HYDRA-UMC-MESHES) | 0.1.4 | Mesh 3D condivise (STL e GLB) delle applicazioni desktop e web, pubblicate una sola volta come pacchetto di release con checksum. |

### 👁️ Nodo di Visione IA (Ottimizzato per Hailo-8)

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-VISION-NODE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VISION‑NODE](https://github.com/JuanenRac/HYDRA-UMC-VISION-NODE)|0.2.7|Nodo di percezione ad alta velocità per 8 flussi di telecamere USB 3.0 simultanei.|
|<img src="icons/repos/HYDRA-UMC-VISION-STREAMER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VISION‑STREAMER](https://github.com/JuanenRac/HYDRA-UMC-VISION-STREAMER)|0.2.9|Pipeline GStreamer/MediaMTX ottimizzata per il relay video industriale.|
|<img src="icons/repos/HYDRA-UMC-DETECTION-HEF.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DETECTION‑HEF](https://github.com/JuanenRac/HYDRA-UMC-DETECTION-HEF)|0.2.5|Libreria di modelli YOLO accelerati via hardware per il controllo qualità di componenti e SMD.|
|<img src="icons/repos/HYDRA-UMC-SAFETY-ZONES.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SAFETY‑ZONES](https://github.com/JuanenRac/HYDRA-UMC-SAFETY-ZONES)|0.3.0|Rilevamento di intrusioni IA in tempo reale per la protezione del volume di lavoro robotico.|
|<img src="icons/repos/HYDRA-UMC-VISUAL-SERVOING-API.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VISUAL‑SERVOING‑API](https://github.com/JuanenRac/HYDRA-UMC-VISUAL-SERVOING-API)|0.2.9|Feedback cinematico basato su immagini per la correzione della posa sub-millimetrica.|

### 🧠 Nodo di IA Cognitiva (Ottimizzato per Jetson Orin NX)

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-COGNITIVE-NODE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑COGNITIVE‑NODE](https://github.com/JuanenRac/HYDRA-UMC-COGNITIVE-NODE)|0.2.5|Nodo di ragionamento semantico per la pianificazione logica delle missioni e il controllo vocale.|
|<img src="icons/repos/HYDRA-UMC-VLA-ENGINE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VLA‑ENGINE](https://github.com/JuanenRac/HYDRA-UMC-VLA-ENGINE)|0.2.8|Implementazione del modello Vision-Language-Action per l'esecuzione di compiti complessi.|
|<img src="icons/repos/HYDRA-UMC-VOICE-UI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VOICE‑UI](https://github.com/JuanenRac/HYDRA-UMC-VOICE-UI)|0.2.9|Pipeline STT/TTS locale e privata per l'interazione in linguaggio naturale con l'operatore.|
|<img src="icons/repos/HYDRA-UMC-SEMANTIC-PLANNER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SEMANTIC‑PLANNER](https://github.com/JuanenRac/HYDRA-UMC-SEMANTIC-PLANNER)|0.2.4|Orchestratore di missioni basato su LLM con recupero degli errori contestuale.|
|<img src="icons/repos/HYDRA-UMC-DOCS-QA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DOCS‑QA](https://github.com/JuanenRac/HYDRA-UMC-DOCS-QA)|0.2.4|Assistente IA basato su RAG addestrato su manuali tecnici e codice sorgente.|
|<img src="icons/repos/HYDRA-UMC-LOCAL-TECHNICIAN.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑LOCAL‑TECHNICIAN](https://github.com/JuanenRac/HYDRA-UMC-LOCAL-TECHNICIAN)|0.2.7|Tecnico di manutenzione con IA locale governato da policy: livelli di rischio e lista di strumenti consentiti; un documento recuperato non può mai attivare uno strumento.|

### 🐝 Orchestrazione e Sciame

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-ORCHESTRATOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑ORCHESTRATOR](https://github.com/JuanenRac/HYDRA-UMC-ORCHESTRATOR)|0.3.1|Gestore di flotta per il coordinamento multi-robot e la prevenzione delle collisioni.|
|<img src="icons/repos/HYDRA-UMC-SWARM-SYNC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SWARM‑SYNC](https://github.com/JuanenRac/HYDRA-UMC-SWARM-SYNC)|0.2.4|Sincronizzazione PTP (Precision Time Protocol) per la sincronizzazione dei robot al nanosecondo.|
|<img src="icons/repos/HYDRA-UMC-PATH-PLANNER-3D.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑PATH‑PLANNER‑3D](https://github.com/JuanenRac/HYDRA-UMC-PATH-PLANNER-3D)|0.1.8|Ottimizzatore di percorsi distribuito per sciami di robot in spazi di lavoro condivisi.|
|<img src="icons/repos/HYDRA-UMC-JOB-DISPATCHER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑JOB‑DISPATCHER](https://github.com/JuanenRac/HYDRA-UMC-JOB-DISPATCHER)|0.3.4|Schedulatore di compiti basato su priorità per flotte di robot eterogenee.|
|<img src="icons/repos/HYDRA-UMC-NODE-HEALING.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑NODE‑HEALING](https://github.com/JuanenRac/HYDRA-UMC-NODE-HEALING)|0.2.9|Monitor ad alta disponibilità con failover trasparente delle missioni.|

### 🎮 Digital Twin e Simulazione

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-TWIN.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑TWIN](https://github.com/JuanenRac/HYDRA-UMC-TWIN)|0.2.3|Motore di simulazione fisica ad alta fedeltà per test dei robot senza rischi.|
|<img src="icons/repos/HYDRA-UMC-PHYSICS-REPLICA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑PHYSICS‑REPLICA](https://github.com/JuanenRac/HYDRA-UMC-PHYSICS-REPLICA)|0.1.8|Simulazione fisica del mondo reale (MuJoCo/PhysX) di catene URDF.|
|<img src="icons/repos/HYDRA-UMC-HIL-BRIDGE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑HIL‑BRIDGE](https://github.com/JuanenRac/HYDRA-UMC-HIL-BRIDGE)|0.2.1|Interfaccia Hardware-in-the-loop per la sincronizzazione dei comandi reali vs virtuali.|
|<img src="icons/repos/HYDRA-UMC-SYNTHETIC-DATA-GEN.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SYNTHETIC‑DATA‑GEN](https://github.com/JuanenRac/HYDRA-UMC-SYNTHETIC-DATA-GEN)|0.1.9|Generatore procedurale di dataset di addestramento per i nodi di visione.|

### 📊 Dati e Analitica

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-DATALAKE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DATALAKE](https://github.com/JuanenRac/HYDRA-UMC-DATALAKE)|0.3.0|Storage Big Data per enormi volumi di dati di robotica industriale.|
|<img src="icons/repos/HYDRA-UMC-TELEMETRY-COLLECTOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑TELEMETRY‑COLLECTOR](https://github.com/JuanenRac/HYDRA-UMC-TELEMETRY-COLLECTOR)|0.2.6|Ingestore ad alto throughput per CAN, WebSocket e log di sistema.|
|<img src="icons/repos/HYDRA-UMC-ANOMALY-DETECTOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑ANOMALY‑DETECTOR](https://github.com/JuanenRac/HYDRA-UMC-ANOMALY-DETECTOR)|0.2.9|Motore di manutenzione predittiva basato sulle firme di vibrazione dei motori.|
|<img src="icons/repos/HYDRA-UMC-PRODUCTION-REPORTS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑PRODUCTION‑REPORTS](https://github.com/JuanenRac/HYDRA-UMC-PRODUCTION-REPORTS)|0.2.6|Generazione automatizzata di OEE e KPI per la gestione di impianti industriali.|

### 🏭 Gateway Industriale

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-GATEWAY-INDUSTRIAL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑GATEWAY‑INDUSTRIAL](https://github.com/JuanenRac/HYDRA-UMC-GATEWAY-INDUSTRIAL)|0.2.5|Bridge di interoperabilità Industria 4.0 per gli standard di fabbrica (OPC-UA/MQTT).|
|<img src="icons/repos/HYDRA-UMC-OPCUA-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OPCUA‑SERVER](https://github.com/JuanenRac/HYDRA-UMC-OPCUA-SERVER)|0.3.3|Mappatura degli oggetti robotici HydraState su nodi OPC-UA standard.|
|<img src="icons/repos/HYDRA-UMC-MQTT-BROKER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑MQTT‑BROKER](https://github.com/JuanenRac/HYDRA-UMC-MQTT-BROKER)|0.2.6|Bridge di telemetria per integrazioni IoT e dashboard esterne.|
|<img src="icons/repos/HYDRA-UMC-MTCONNECT-ADAPTER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑MTCONNECT‑ADAPTER](https://github.com/JuanenRac/HYDRA-UMC-MTCONNECT-ADAPTER)|0.2.8|Interfaccia standardizzata per il monitoraggio dello stato di macchine utensili e robot.|

### 🌉 Bridge di Automazione Esterni

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-ROS2.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑ROS2](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-ROS2)|0.2.3|Confine di coordinamento bidirezionale ROS 2: topic per l'osservazione, servizi per l'ispezione e azioni annullabili per i lavori di cella.|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-OPENPNP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑OPENPNP](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-OPENPNP)|0.3.1|Coordinatore tracciabile di passaggio PCB per OpenPnP e caricamento/scaricamento assistito da robot.|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-PRINTER3D.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑PRINTER3D](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-PRINTER3D)|0.2.9|Bridge sicuro attorno al software nativo per stampanti 3D; il primo adattatore valida la prontezza di Moonraker senza sostituire il firmware.|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-CNC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑CNC](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-CNC)|0.3.3|Coordinatore ausiliario per cella CNC; la traiettoria del controller e la sicurezza della macchina rimangono native.|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-LASER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑LASER](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-LASER)|0.3.0|Coordinatore ausiliario per cella laser che non può armare, attivare o bypassare gli interblocchi laser.|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-DROIDS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑DROIDS](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-DROIDS)|0.2.3|Confine di coordinamento per droidi con zampe e umanoidi: azioni con nome di camminata, prelievo e posa soggette al contratto di sicurezza condiviso.|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-AMR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑AMR](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-AMR)|0.2.5|Confine di coordinamento per flotte AGV/AMR: trasformazione dei riferimenti e vocabolario di ordini; la pianificazione del percorso resta alla navigazione dell'AMR.|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-UAV.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑UAV](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-UAV)|0.2.6|Confine di coordinamento per UAV dotati di telecamera: vocabolario di richieste di volo denominate più un watchdog deterministico di rilevamento perdita di battito cardiaco/connessione.|

### 🛠️ Strumenti Complementari

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑WATCH](https://github.com/JuanenRac/HYDRA-UMC-WATCH)|0.3.9|Dashboard d'emergenza indossabile con avvisi di sicurezza aptici.|
|<img src="icons/repos/HYDRA-UMC-TOOL-CLI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑TOOL‑CLI](https://github.com/JuanenRac/HYDRA-UMC-TOOL-CLI)|0.2.5|Interfaccia a riga di comando per l'automazione della flotta, il flashing e il devops.|
|<img src="icons/repos/HYDRA-UMC-DASHBOARD-AI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DASHBOARD‑AI](https://github.com/JuanenRac/HYDRA-UMC-DASHBOARD-AI)|0.2.9|Estensione IA per dashboard web che fornisce approfondimenti in linguaggio naturale.|
|<img src="icons/repos/HYDRA-UMC-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER)|0.6.3|Strumento GUI/CLI multi-piattaforma per rilevare, installare e aggiornare manualmente ogni progetto dell'ecosistema.|
|<img src="icons/repos/HYDRA-UMC-OS-REBUILDER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OS‑REBUILDER](https://github.com/JuanenRac/HYDRA-UMC-OS-REBUILDER)|0.4.2|Strumento desktop per Windows e Linux che crea un'immagine CM5 pronta da scrivere, con le versioni attuali dell'ecosistema e la configurazione del primo avvio.|
|<img src="icons/repos/HYDRA-UMC-OPS-AGENT.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OPS‑AGENT](https://github.com/JuanenRac/HYDRA-UMC-OPS-AGENT)|0.2.8|Coordinatore degli incidenti di manutenzione: raccoglie un'istantanea di stato ripulita e chiede una diagnosi a un fornitore di IA; non applica mai una patch.|
|<img src="icons/repos/HYDRA-UMC-DEVELOPER-NODE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DEVELOPER‑NODE](https://github.com/JuanenRac/HYDRA-UMC-DEVELOPER-NODE)|0.0.9|Nodo di sviluppo: verifica le prove degli incidenti, esegue casi di riproduzione approvati e mantiene una cache di checkout per revisione.|
|<img src="icons/repos/HYDRA-UMC-DEV-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DEV‑SERVER](https://github.com/JuanenRac/HYDRA-UMC-DEV-SERVER)|0.3.1|Host di sviluppo riproducibile: configurazione governata da policy e inventario dei manifesti, in evoluzione verso un esecutore di attività isolato; nessun permesso di deploy per impostazione predefinita.|
|<img src="icons/repos/HYDRA-UMC-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DOCS](https://github.com/JuanenRac/HYDRA-UMC-DOCS)|0.2.0|Architettura, interfacce, base di sicurezza, matrice delle capacità e catalogo dei progetti generato dell'ecosistema, più gli strumenti di confronto.|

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

**URTC (Universal Robot Tool Controller)** è un prodotto a sé stante e non una cartella di sottosistema di HYDRA-UMC: firmware in tempo reale e una famiglia di strumenti desktop/web per l'effettore finale di un robot, sviluppati, versionati e mantenuti in modo indipendente. Un cambia-utensili dotato di URTC si coordina con il controller di cella di HYDRA-UMC tramite FDCAN, ma il comportamento in tempo reale dell'utensile, il watchdog e lo stato sicuro sono di esclusiva competenza di URTC — il controller di cella non può aggirarli, e URTC non dipende da HYDRA-UMC per essere sviluppato, flashato o diagnosticato.

**Aggiornatore:** [URTC-UPDATER](https://github.com/JuanenRac/URTC-UPDATER) rileva, installa e aggiorna i repository di questo ecosistema; [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) lo fa per tutti e sei.

<!-- progress:urtc -->
`\[███████████▍░░░░░░░░] 57%` — Calcolato da dati reali: la maturità e la prova che ciascuno dei suoi 11 repository dichiara nel proprio manifesto, più le sue versioni pubblicate, i suoi test, la CI verde e la documentazione in otto lingue. Il traguardo del 100% è un ecosistema completamente integrato che funziona su hardware reale.
<!-- /progress:urtc -->

<!-- status:urtc -->
### 🚦 Stato dell'ecosistema

Calcolato per l'intero ecosistema da dati reali, mai a mano; una spia diventa verde dal 90 % dei repository, gialla dal 60 % e arancione dal 30 %.

| Area | Stato | Avanzamento | Nota |
| --- | :---: | --- | --- |
| Software | 🟡 | `████████▎░ 82%` | 9 repository su 11 sono almeno funzionali, secondo la maturità che ciascuno dichiara nel proprio manifesto. |
| Test | 🟢 | `██████████ 100%` | 11 repository su 11 hanno test automatici. |
| Integrazione continua | 🟢 | `██████████ 100%` | 11 repository su 11 hanno l'ultima esecuzione della CI sul ramo principale verde. |
| Versioni pubblicate | 🟢 | `██████████ 100%` | 11 repository su 11 hanno pubblicato almeno una versione. |
| Documentazione | 🟢 | `██████████ 100%` | 11 repository su 11 hanno il README nelle otto lingue. |
| Simulazione | 🟢 | `██████████ 100%` | 11 repository su 11 sono stati verificati almeno in un simulatore. |
| Hardware reale | 🔴 | `░░░░░░░░░░ 0%` | 0 dei 9 repository che dipendono dall'hardware sono stati verificati al banco o sul campo; gli altri non hanno mai funzionato con l'apparecchiatura reale. |
| Produzione | 🔴 | `▉░░░░░░░░░ 9%` | 1 repository su 11 sono consolidati o in produzione. |
<!-- /status:urtc -->

## 🏗️ Come funziona URTC

1. **Firmware dell'utensile**: Il firmware STM32 proprietario di URTC esegue ciascuno dei 25+ profili di utensili specializzati (pinze, erogatori, sonde, mandrini e altro), ognuno con tempistiche, limiti e comportamenti in caso di guasto propri.
2. **Aggiornamento sul campo**: CAN-OTA invia una nuova immagine firmware sullo stesso bus CAN già utilizzato dall'utensile, con un percorso SWD/JTAG full-chip (URTC-FLASHER) come fallback che non dipende mai dal fatto che il firmware nativo dell'utensile sia operativo.
3. **Diagnostica in tempo reale**: URTC-TESTER valida il comportamento CAN in tempo reale di un utensile rispetto al suo profilo dichiarato senza richiedere un'officina completa; URTC-WEB-STUDIO fa lo stesso da una scheda del browser tramite Web Serial, senza alcuna installazione.
4. **Stoccaggio e ciclo di vita**: URTC-SMART-RACK custodisce gli utensili tra un lavoro e l'altro, ne pre-riscalda uno prima del passaggio e mantiene una traccia di audit del ciclo di vita (cicli, guasti, ultima calibrazione) per singolo utensile fisico, non per tipo di utensile.
5. **QA attiva**: URTC-VISION-TOOL è esso stesso uno strumento — una testa utensile con telecamere termiche e RGB integrate per l'ispezione della qualità in-process, non una telecamera esterna imbullonata su un altro utensile.
6. **Base condivisa**: **URTC-COMMON** contiene il protocollo CAN della testa utensile come dati, con codice generato e vettori di conformità; **URTC-DOCS** raccoglie l'architettura, la baseline di sicurezza e la matrice delle capacità. **URTC-DEVTOOLS** conserva come un unico insieme versionato gli strumenti di repository condivisi da tutta la famiglia.

## 🛠️ Stack tecnologico

* **Firmware**: STM32, FDCAN (bus condiviso con il controller di cella), CAN-OTA, fallback SWD/JTAG.
* **Strumenti desktop**: client GUI multi-piattaforma per flashing e diagnostica (URTC-FLASHER, URTC-TESTER).
* **Strumenti browser**: API Web Serial per test hardware senza installazione (URTC-WEB-STUDIO).
* **Dati del ciclo di vita**: traccia di audit non volatile per utensile, condivisa con l'approccio di integrità F-RAM di HYDRA-UMC.

## 🔒 Sicurezza

Ogni profilo di utensile gestisce il proprio watchdog e comportamento in caso di guasto, indipendentemente dal livello E-STOP del controller di cella — un utensile che perde il proprio budget temporale o l'heartbeat CAN passa autonomamente al proprio stato sicuro dichiarato, anziché attendere un comando esterno. Il preriscaldamento di URTC-SMART-RACK è limitato dagli stessi limiti termici per utensile dichiarati nel suo profilo, controllati nella stessa traccia del ciclo di vita utilizzata da un'officina per determinare se un utensile è ancora idoneo al servizio.

## 📁 Catalogo dei Progetti URTC

|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/URTC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC](https://github.com/JuanenRac/URTC)|0.5.7|Firmware dell'Universal Robot Tool Controller per teste utensile specializzate.|
|<img src="icons/repos/URTC-FLASHER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑FLASHER](https://github.com/JuanenRac/URTC-FLASHER)|0.6.8|Strumento GUI per aggiornamenti firmware CAN-OTA e SWD/JTAG full-chip.|
|<img src="icons/repos/URTC-TESTER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑TESTER](https://github.com/JuanenRac/URTC-TESTER)|0.6.7|Strumento diagnostico per la validazione in tempo reale dei profili utensile URTC su CAN.|
|<img src="icons/repos/URTC-WEB-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑WEB‑STUDIO](https://github.com/JuanenRac/URTC-WEB-STUDIO)|0.6.0|Strumento Web Serial basato su browser per test e analisi hardware istantanei.|
|<img src="icons/repos/URTC-SMART-RACK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑SMART‑RACK](https://github.com/JuanenRac/URTC-SMART-RACK)|0.3.3|Stoccaggio intelligente di utensili con preriscaldamento automatico e audit del ciclo di vita.|
|<img src="icons/repos/URTC-VISION-TOOL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑VISION‑TOOL](https://github.com/JuanenRac/URTC-VISION-TOOL)|0.2.7|Testa utensile con telecamere termiche e RGB integrate per QA attiva.|
|<img src="icons/repos/URTC-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑UPDATER](https://github.com/JuanenRac/URTC-UPDATER)|0.4.0|Rileva, installa e aggiorna le repository URTC su una macchina a partire dai relativi manifest.|
|<img src="icons/repos/URTC-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑DOCS](https://github.com/JuanenRac/URTC-DOCS)|0.2.5|Architettura, interfacce, base di sicurezza, matrice delle capacità, note sul protocollo CAN e catalogo dei progetti generato di URTC.|
|<img src="icons/repos/URTC-COMMON.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑COMMON](https://github.com/JuanenRac/URTC-COMMON)|0.3.9|Il protocollo CAN della testa utensile come dati: specifica, codice C, TypeScript e Python generato, vettori di conformità e trasporti.|
|<img src="icons/repos/URTC-GATEWAY.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑GATEWAY](https://github.com/JuanenRac/URTC-GATEWAY)|0.1.6|Gateway davanti al bus CAN di URTC: elenco di identificatori consentiti, limite di frequenza e chiave di sessione.|
|<img src="icons/repos/URTC-DEVTOOLS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑DEVTOOLS](https://github.com/JuanenRac/URTC-DEVTOOLS)|0.1.2|Gli strumenti di repository condivisi della famiglia URTC come un unico insieme versionato, con un file di lock in ogni repository.|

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

**A.R.M.O.R. (Autonomous Radar \& Multimodal Observation Range)** è un ecosistema pubblico separato di sicurezza perimetrale e domotica — nessuna parentela con HYDRA-UMC o URTC se non per lo stesso autore e le stesse convenzioni ingegneristiche (manifest con versione, contratto di messaggistica condiviso, interfacce in otto lingue). I suoi nodi di campo sorvegliano il perimetro di una proprietà e il suo impianto solare/elettrico; il server centrale e i client permettono a un operatore di visualizzare e agire su ciò che essi segnalano. Le note di versione e maturità sottostanti derivano direttamente dal manifest e dalla matrice delle capacità di ciascuna repository, adottando la stessa convenzione di trasparenza già impiegata dalla dashboard di HYDRA-UMC.

**Aggiornatore:** [ARMOR-UPDATER](https://github.com/JuanenRac/ARMOR-UPDATER) rileva, installa e aggiorna i repository di questo ecosistema; [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) lo fa per tutti e sei.

<!-- progress:armor -->
`\[█████████████▊░░░░░░] 69%` — Calcolato da dati reali: la maturità e la prova che ciascuno dei suoi 21 repository dichiara nel proprio manifesto, più le sue versioni pubblicate, i suoi test, la CI verde e la documentazione in otto lingue. Il traguardo del 100% è un ecosistema completamente integrato che funziona su hardware reale.
<!-- /progress:armor -->

<!-- status:armor -->
### 🚦 Stato dell'ecosistema

Calcolato per l'intero ecosistema da dati reali, mai a mano; una spia diventa verde dal 90 % dei repository, gialla dal 60 % e arancione dal 30 %.

| Area | Stato | Avanzamento | Nota |
| --- | :---: | --- | --- |
| Software | 🟢 | `█████████░ 90%` | 19 repository su 21 sono almeno funzionali, secondo la maturità che ciascuno dichiara nel proprio manifesto. |
| Test | 🟢 | `██████████ 100%` | 21 repository su 21 hanno test automatici. |
| Integrazione continua | 🟢 | `██████████ 100%` | 21 repository su 21 hanno l'ultima esecuzione della CI sul ramo principale verde. |
| Versioni pubblicate | 🟢 | `██████████ 100%` | 21 repository su 21 hanno pubblicato almeno una versione. |
| Documentazione | 🟢 | `██████████ 100%` | 21 repository su 21 hanno il README nelle otto lingue. |
| Simulazione | 🟢 | `██████████ 100%` | 21 repository su 21 sono stati verificati almeno in un simulatore. |
| Hardware reale | 🟠 | `███▌░░░░░░ 35%` | 6 dei 17 repository che dipendono dall'hardware sono stati verificati al banco o sul campo; gli altri non hanno mai funzionato con l'apparecchiatura reale. |
| Produzione | 🟠 | `█████▊░░░░ 57%` | 12 repository su 21 sono consolidati o in produzione. |
<!-- /status:armor -->

## 🏗️ Come è costruito A.R.M.O.R.

1. **Contratto condiviso**: **ARMOR-COMMON** definisce il significato dei messaggi — JSON Schema, un validatore Python e tipi TypeScript/Kotlin generati che qualsiasi altra repository consuma senza ridefinirli mai.
2. **Nodi di campo**: Firmware ESP32-S3 per il rilevamento radar/presenza (**ARMOR-NODE-RADAR**), monitoraggio di inverter solari e batterie (**ARMOR-NODE-SOLAR**), misurazione elettrica con capacità di commutazione (**ARMOR-NODE-ELECTRICAL**), e il pannello d'allarme dell'abitazione (**ARMOR-NODE-ALARM**); un agente Python (**ARMOR-NETWORK**) monitora la rete locale della casa e la connettività Internet da una macchina già collegata ad essa.
3. **Coordinatore centrale**: **ARMOR-SERVER** gestisce stato, utenti, allarmi, automazioni ed evidenze video delle telecamere; **ARMOR-SERVER-AI** e **ARMOR-VOICE-AI** aggiungono una politica visiva spiegabile e intenti vocali offline che non azionano mai alcun attuatore in autonomia.
4. **Client operatore**: **ARMOR-STUDIO** (web), **ARMOR-ANDROID-CONTROL** (mobile), **ARMOR-IOS-CONTROL** (iPhone) e l'orologio minimo **ARMOR-WATCH** sono client del server centrale e non dialogano mai direttamente con la rete di campo. **ARMOR-NODE-HMI** è un pannello touch a parete (uno Guition JC1060P470C (ESP32-P4)) che mostra lo stato, permette l'inserimento, il disinserimento e l'ack degli allarmi, e ospiterà l'assistente vocale. **ARMOR-NODE-SOLAR-HMI** è un secondo schermo a parete (una scheda ESP32-P4 da 7 pollici) per le batterie e gli inverter come li conosce il server: funziona sulla sua scheda reale e li legge dal server.
5. **Deployment e test**: **ARMOR-DEVOPS** distribuisce l'intero grafo dei servizi; **ARMOR-SIMULATOR** riproduce scenari e guasti ripetibili in assenza di hardware reale; **ARMOR-HARDWARE** raccoglie il design dei cabinet e la relativa matrice di accettazione al banco.
6. **Operazioni dell'ecosistema**: **ARMOR-UPDATER** individua, installa e aggiorna ogni repository A.R.M.O.R. su una macchina, seguendo lo stesso design atomico basato su verifica di HYDRA-UMC-UPDATER; **ARMOR-DOCS** costituisce la documentazione d'architettura canonica e la matrice delle capacità. **ARMOR-STUDIO** è inoltre in grado di aggiornare i servizi sulla macchina centrale a partire da pacchetti firmati con la chiave di rilascio dell'ecosistema, verificando ciascuna firma prima dell'installazione.

## 🔒 Trasparenza e Sicurezza

A.R.M.O.R. segue la stessa regola già applicata dalla dashboard di HYDRA-UMC: un’affermazione è reale solo quando è verificata, e ciascuna repository dichiara apertamente cosa è stato o non è stato eseguito su hardware reale. Nessun componente di questo ecosistema controlla attualmente la rete elettrica domestica o accessi fisici; i nodi di campo osservano e segnalano, e qualsiasi futura capacità di commutazione viene progettata e verificata prima di essere abilitata.

## 📁 Catalogo dei Progetti A.R.M.O.R.

### 🧱 Fondamenta della Piattaforma e Contratti
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/ARMOR-COMMON.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑COMMON](https://github.com/JuanenRac/ARMOR-COMMON)|0.8.3.1|Contratti di messaggio, validatori, vettori di conformità, tipi generati, OpenAPI, launcher condiviso.|
|<img src="icons/repos/ARMOR-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑DOCS](https://github.com/JuanenRac/ARMOR-DOCS)|0.8.3.3|Documentazione canonica e matrice delle capacità.|
|<img src="icons/repos/ARMOR-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑UPDATER](https://github.com/JuanenRac/ARMOR-UPDATER)|0.3.0|Rileva, installa e aggiorna le repository dell'ecosistema (atomico tramite verifica, nessun GITHUB\_TOKEN richiesto).|
|<img src="icons/repos/ARMOR-DEVOPS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑DEVOPS](https://github.com/JuanenRac/ARMOR-DEVOPS)|0.8.0.6|Topologia Compose, installatore del banco di prova, backup e ripristino, profilo TLS, broker MQTT proprio, servizi di osservazione e voce, agente di amministrazione.|
|<img src="icons/repos/ARMOR-SIMULATOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑SIMULATOR](https://github.com/JuanenRac/ARMOR-SIMULATOR)|0.4.3|Scenari e guasti ripetibili.|

### 📡 Nodi di Campo
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/ARMOR-NODE-RADAR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑RADAR](https://github.com/JuanenRac/ARMOR-NODE-RADAR)|0.8.2.3|Firmware del nodo di campo ESP32-S3 con decodificatori per i sensori LD2450, LD2461 e di presenza, aggiornamenti da GitHub e mappa in tempo reale.|
|<img src="icons/repos/ARMOR-NODE-SOLAR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑SOLAR](https://github.com/JuanenRac/ARMOR-NODE-SOLAR)|0.8.1.7|Nodo gateway solare: firmware ESP32-S3, pannello e protocolli degli inverter Voltronic / MPP Solar e delle batterie Pylontech e ANT-BMS.|
|<img src="icons/repos/ARMOR-NODE-ELECTRICAL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑ELECTRICAL](https://github.com/JuanenRac/ARMOR-NODE-ELECTRICAL)|0.6.9|Nodo elettrico: firmware con contatori PZEM su una linea seriale, pannello web e MQTT, i frame dei contatori e le regole di manovra.|
|<img src="icons/repos/ARMOR-NODE-ALARM.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑ALARM](https://github.com/JuanenRac/ARMOR-NODE-ALARM)|0.6.8|Nodo e pannello di allarme: zone cablate, sirena, dispositivi Zigbee e regole di inserimento, ritardi, allarme e PIN; continua a sorvegliare senza il server.|
|<img src="icons/repos/ARMOR-NODE-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑HMI](https://github.com/JuanenRac/ARMOR-NODE-HMI)|0.6.3|Pannello touch per la Guition JC1060P470C (ESP32-P4): stato del sistema su uno schermo a parete, inserire, disinserire, confermare e voce push-to-talk.|
|<img src="icons/repos/ARMOR-NODE-SOLAR-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑SOLAR‑HMI](https://github.com/JuanenRac/ARMOR-NODE-SOLAR-HMI)|0.3.6|Schermo touch solare: batterie e inverter su uno schermo a parete da 7 pollici con ESP32-P4. Funziona sulla sua scheda reale, con aggiornamento via rete e voce.|
|<img src="icons/repos/ARMOR-HARDWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑HARDWARE](https://github.com/JuanenRac/ARMOR-HARDWARE)|0.3.3|Design dei cabinet (custodia d'angolo per radar; checklist per i nodi solari, elettrici e d'allarme) e matrice di accettazione al banco.|

### 🧠 Servizi Centrali
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/ARMOR-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑SERVER](https://github.com/JuanenRac/ARMOR-SERVER)|0.8.4.7|Server centrale: stato persistente, utenti, eventi, allarmi, dispositivi, automazioni, telecamere, aggiornamenti dei nodi firmati, notifiche e accesso remoto.|
|<img src="icons/repos/ARMOR-SERVER-AI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑SERVER‑AI](https://github.com/JuanenRac/ARMOR-SERVER-AI)|0.3.9|Servizio di monitoraggio del movimento, selezione del profilo visivo, policy di fusione spiegabile, registro dei motori.|
|<img src="icons/repos/ARMOR-VISION.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑VISION](https://github.com/JuanenRac/ARMOR-VISION)|0.2.2|Zone di telecamere, maschere e regole di rilevamento (loitering, un evento per visita); nessun modello di rilevamento integrato al momento.|
|<img src="icons/repos/ARMOR-VOICE-AI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑VOICE‑AI](https://github.com/JuanenRac/ARMOR-VOICE-AI)|0.4.3|Servizio vocale offline: quindici comandi in otto lingue, interazioni vocali del pannello a muro, inserimento e disinserimento confermati tramite token firmato.|
|<img src="icons/repos/ARMOR-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NETWORK](https://github.com/JuanenRac/ARMOR-NETWORK)|0.2.2|Monitor della rete locale: dispositivi della rete, stato di internet e cosa cambia; si limita a osservare.|

### 💠 Client Operatore
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/ARMOR-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO)|0.8.4.8|Console operativa: allarmi, dispositivi, automazioni, cronologia, PTZ, mappa radar, menu solare ed elettrico, aggiornamenti dei nodi e progettista 2D/3D.|
|<img src="icons/repos/ARMOR-ANDROID-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑ANDROID‑CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL)|0.8.2.1|Client Android per l'operatore: inserire e disinserire, allarmi, dispositivi, radar in tempo reale, solare, cronologia, notifiche, assistente vocale e configuratore dei nodi.|
|<img src="icons/repos/ARMOR-IOS-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑IOS‑CONTROL](https://github.com/JuanenRac/ARMOR-IOS-CONTROL)|0.1.6|Client operatore per iPhone: stato, inserimento, allarmi, centrali di allarme, telecamere e l'assistente, in otto lingue.|
|<img src="icons/repos/ARMOR-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑WATCH](https://github.com/JuanenRac/ARMOR-WATCH)|0.0.7|Client per orologio minimo: mostra gli avvisi di allarme inviati dal telefono e conferma un allarme con un tocco; nessuna sessione né chiavi sull'orologio.|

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

**EH3D Fabrication Suite** è un ecosistema software multi-repository dedicato, progettato su misura per la prototipazione rapida di circuiti stampati (PCB), la preparazione di percorsi utensile CAM, l'ispezione tramite visione artificiale, la gestione Pick \& Place (PnP) e il controllo CNC/Laser multi-macchina. Offre interoperabilità nativa con i nodi hardware **HYDRA-UMC** (STM32H7 + Jetson Orin NX + Hailo NPU) insieme a un parco macchine d'officina che comprende sistemi di fresatura industriali (Bungard CCD tramite gateway RS-232 ESP32-S3), router CNC (JuanenCNC) e incisori laser a diodo (JuanenLaser).

**Aggiornatore:** [EH3D-UPDATER](https://github.com/JuanenRac/EH3D-UPDATER) rileva, installa e aggiorna i repository di questo ecosistema; [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) lo fa per tutti e sei.

<!-- progress:eh3d -->
`\[██████████░░░░░░░░░░] 50%` — Calcolato da dati reali: la maturità e la prova che ciascuno dei suoi 43 repository dichiara nel proprio manifesto, più le sue versioni pubblicate, i suoi test, la CI verde e la documentazione in otto lingue. Il traguardo del 100% è un ecosistema completamente integrato che funziona su hardware reale.
<!-- /progress:eh3d -->

<!-- status:eh3d -->
### 🚦 Stato dell'ecosistema

Calcolato per l'intero ecosistema da dati reali, mai a mano; una spia diventa verde dal 90 % dei repository, gialla dal 60 % e arancione dal 30 %.

| Area | Stato | Avanzamento | Nota |
| --- | :---: | --- | --- |
| Software | 🟠 | `█████▎░░░░ 53%` | 23 repository su 43 sono almeno funzionali, secondo la maturità che ciascuno dichiara nel proprio manifesto. |
| Test | 🟢 | `█████████▏ 91%` | 39 repository su 43 hanno test automatici. |
| Integrazione continua | 🟢 | `██████████ 100%` | 43 repository su 43 hanno l'ultima esecuzione della CI sul ramo principale verde. |
| Versioni pubblicate | 🟢 | `██████████ 100%` | 43 repository su 43 hanno pubblicato almeno una versione. |
| Documentazione | 🟢 | `██████████ 100%` | 43 repository su 43 hanno il README nelle otto lingue. |
| Simulazione | 🟡 | `███████▉░░ 79%` | 34 repository su 43 sono stati verificati almeno in un simulatore. |
| Hardware reale | 🔴 | `░░░░░░░░░░ 0%` | 0 dei 17 repository che dipendono dall'hardware sono stati verificati al banco o sul campo; gli altri non hanno mai funzionato con l'apparecchiatura reale. |
| Produzione | 🔴 | `░░░░░░░░░░ 0%` | 0 repository su 43 sono consolidati o in produzione. |
<!-- /status:eh3d -->

## 🏗️ Come funziona EH3D Fabrication Suite

1. **Gestione Centrale**: **EH3D-SUITE-LAUNCHER** trova i programmi della suite dai loro manifesti, li avvia e gestisce il file di progetto unificato `.eh3dproj`; la scoperta delle macchine in rete (HYDRA-UMC e gateway ESP32) e l'orchestrazione degli aggiornamenti sono previste.
2. **Pipeline di Elaborazione CAM**: Strumenti CAD/CAM specializzati gestiscono le singole fasi di fabbricazione:

   * **EH3D-ISOCAM**: Isolamento del rame dei livelli Gerber con offset esatti e più passate; l'asportazione del rame e la strategia Voronoi sono previste.
   * **EH3D-DRILLPRO**: Elaborazione foratura Excellon/NC Drill, tabelle punte e cicli di foratura profonda.
   * **EH3D-ROUTEPRO**: Fresatura contorno scheda, creazione linguette di supporto (tabs) e strategie di ingresso in rampa.
   * **EH3D-BUNGARD-GUI**: Interfaccia moderna per le macchine Bungard CCD: un launcher e un visualizzatore con le viste in pianta e isometrica del lavoro.
   * **EH3D-PHOENIX-LASER**: Algoritmi di dithering raster e modulazione di potenza vettoriale per il taglio laser.
   * **EH3D-STENCILCAM**: Elaborazione di maschere di pasta saldante (pastemask) per la generazione di stencil SMD.
3. **Esecuzione e Controllo in Tempo Reale**: **EH3D-PHOENIX-CNC** comanda una macchina da una sola finestra (jog, azzeramento, esecuzione di G-code, vista del percorso; oggi su una macchina simulata) ed è la base dei programmi di controllo macchina, integrato con **EH3D-SERVER**, che pianifica ed esegue i lavori di foratura e fresatura tramite il nodo della macchina, con **EH3D-AUTOLEVEL** per la mappatura topografica dell'asse Z e **EH3D-NODE-HMI-GUI** per lo zero manuale (G54/G55) e il jog portatile.
4. **IA Edge e Ispezione**: **EH3D-VISION-STUDIO** sfrutta la NPU Hailo di HYDRA-UMC per eseguire l'allineamento della telecamera in tempo reale, il rilevamento automatico di riferimenti (fiducial) e l'ispezione dell'usura degli utensili.
5. **Assemblaggio e Dati Ausiliari**: **EH3D-PHOENIX-PNP** gestisce le coordinate centroidi Pick \& Place e i feeder, mentre **EH3D-TOOL-MANAGER** mantiene un database di magazzino utensili unificato tra tutti i moduli CAM. **EH3D-NODE-PNP-FEEDER** comanda i feeder a nastro della macchina e **EH3D-NODE-PNP-HEAD** gestisce gli ugelli, il vuoto e l'asse Z della sua testa (entrambi allo stato di scheletro, provati solo con simulatori).
6. **Stampa 3D**: **EH3D-PHOENIX-3DP** prepara le stampe 3D: legge modelli STL, OBJ e 3MF, li converte in G-code con limiti che rifiutano una temperatura non sicura e invia i lavori a stampanti Moonraker e OctoPrint o tramite **EH3D-SERVER**; finora è stato provato solo con simulatori.

## 📁 Catalogo dei Progetti EH3D Fabrication Suite

### 💠 Controllo centrale e client operatore
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-SUITE-LAUNCHER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑SUITE‑LAUNCHER](https://github.com/JuanenRac/EH3D-SUITE-LAUNCHER)|0.1.6|Trova i programmi della suite dai loro manifesti, li avvia e conserva i progetti recenti e il file di progetto (.eh3dproj) con lo SHA-256 dei suoi file; la finestra e la scoperta delle macchine in rete sono previste.|
|<img src="icons/repos/EH3D-COMMON.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑COMMON](https://github.com/JuanenRac/EH3D-COMMON)|0.5.4|Modello dati condiviso: il contenitore di progetto .eh3dproj con controlli di integrità, i tipi di telemetria macchina e la base firmware copiata da ogni nodo ESP32.|
|<img src="icons/repos/EH3D-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DOCS](https://github.com/JuanenRac/EH3D-DOCS)|0.2.1|Documentazione dell'ecosistema, guide di assemblaggio, specifiche tecniche dei gateway e manuali di integrazione.|
|<img src="icons/repos/EH3D-SPEC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑SPEC](https://github.com/JuanenRac/EH3D-SPEC)|1.1.0|Specifica 1.0 del file di progetto `.eh3d`: un solo file per un intero progetto con un ramo per programma, con schemi JSON, vettori di conformità e un validatore.|
|<img src="icons/repos/EH3D-CORE-LIBS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑CORE‑LIBS](https://github.com/JuanenRac/EH3D-CORE-LIBS)|0.2.3|Lettori in Rust per Gerber RS-274X, file di foratura Excellon e G-code (dialetti GRBL, Marlin e PlanetCNC), tolleranti ai file danneggiati.|
|<img src="icons/repos/EH3D-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑UPDATER](https://github.com/JuanenRac/EH3D-UPDATER)|0.1.5|Rileva, installa e aggiorna le repository dell'ecosistema (atomico tramite verifica, nessun GITHUB\_TOKEN richiesto).|
|<img src="icons/repos/EH3D-HYDRA-BRIDGE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑HYDRA‑BRIDGE](https://github.com/JuanenRac/EH3D-HYDRA-BRIDGE)|0.0.6|Adattatore tra gli ecosistemi EH3D e HYDRA-UMC (previsto; ancora senza codice).|
|<img src="icons/repos/EH3D-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑SERVER](https://github.com/JuanenRac/EH3D-SERVER)|0.4.6|Server in Rust con interfaccia REST e websocket: utenti, macchine e lavori, pianificazione di lavori di foratura e fresatura con le librerie di DRILLPRO e ROUTEPRO, un lavoro alla volta per macchina.|
|<img src="icons/repos/EH3D-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑STUDIO](https://github.com/JuanenRac/EH3D-STUDIO)|0.3.7|Client web in Rust per EH3D-SERVER.|

### 💠 Progetti di foratura, contornatura e fresatura:
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-DRILLPRO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DRILLPRO](https://github.com/JuanenRac/EH3D-DRILLPRO)|0.3.5|Reimplementazione in Rust del flusso di foratura del software DOS classico per le macchine Bungard CCD: interfaccia in modalità testo in otto lingue, simulatore o macchina reale.|
|<img src="icons/repos/EH3D-ROUTEPRO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑ROUTEPRO](https://github.com/JuanenRac/EH3D-ROUTEPRO)|0.3.2|Reimplementazione in Rust del flusso di fresatura del software DOS classico per le macchine Bungard CCD, da file di tracciato HP-GL: interfaccia in modalità testo in otto lingue, simulatore o macchina reale.|
|<img src="icons/repos/EH3D-BUNGARD-GUI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑BUNGARD‑GUI](https://github.com/JuanenRac/EH3D-BUNGARD-GUI)|0.4.8|Interfaccia moderna per le macchine Bungard CCD: un launcher dei programmi classici di foratura e fresatura e un visualizzatore del lavoro sul tavolo.|
|<img src="icons/repos/EH3D-PHOENIX-CNC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑CNC](https://github.com/JuanenRac/EH3D-PHOENIX-CNC)|0.3.7|Base comune dei programmi di controllo macchina di EH3D: una finestra che comanda una macchina simulata con jog, azzeramento, esecuzione di G-code e vista del percorso, in otto lingue.|
|<img src="icons/repos/EH3D-TOOL-MANAGER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑TOOL‑MANAGER](https://github.com/JuanenRac/EH3D-TOOL-MANAGER)|0.1.9|Database di magazzino utensili condiviso per il monitoraggio delle ore d'usura, preset di taglio e avanzamenti su tutti i tool CAM EH3D.|

### 💠 Progetti laser:
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-PHOENIX-LASER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑LASER](https://github.com/JuanenRac/EH3D-PHOENIX-LASER)|0.2.8|App CAM laser per dithering d'immagine, conversione raster/vettore e controllo dinamico della potenza PWM.|

### 💠 Progetti CAM:
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-ISOCAM.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑ISOCAM](https://github.com/JuanenRac/EH3D-ISOCAM)|0.3.1|Fresatura di isolamento del rame di un livello Gerber: offset esatti del rame, più passate, controllo degli spazi che l'utensile non può tagliare e G-code; la finestra, l'asportazione del rame e la strategia Voronoi sono previste.|
|<img src="icons/repos/EH3D-CAM-DEBUGGER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑CAM‑DEBUGGER](https://github.com/JuanenRac/EH3D-CAM-DEBUGGER)|0.1.9|Controlla un programma G-code prima che arrivi a una macchina: il suo tempo con l'accelerazione della macchina e avvisi per movimenti rapidi nel materiale, movimenti fuori dal piano, tagli a mandrino fermo e teste sopra i morsetti; la simulazione 3D è prevista.|

### 💠 Progetti Gerber:
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-GERBERVIEWER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑GERBERVIEWER](https://github.com/JuanenRac/EH3D-GERBERVIEWER)|0.2.0|Strumento di ispezione CAM leggero per l'allineamento dei layer Gerber e la visualizzazione rapida.|

### 💠 Progetti Pick&Place:
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-STENCILCAM.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑STENCILCAM](https://github.com/JuanenRac/EH3D-STENCILCAM)|0.2.5|Utility di conversione pastemask per la generazione di percorsi di taglio per stencil SMD tramite laser e plotter.|
|<img src="icons/repos/EH3D-PHOENIX-PNP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑PNP](https://github.com/JuanenRac/EH3D-PHOENIX-PNP)|0.2.8|Assemblaggio pick and place: file di posizioni di KiCad e CSV, alimentatori e l'ordine di posizionamento per una testa da uno a sei ugelli; la telecamera e il controllo della macchina sono previsti.|

### 💠 Progetti di nodi:
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-NODE-BUNGARD.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑BUNGARD](https://github.com/JuanenRac/EH3D-NODE-BUNGARD)|0.2.0|Nodo ESP32-S3 per la scatola di una macchina Bungard CCD: l'RS-232 della sua unità di controllo via Ethernet o Wi-Fi, con le lampade della macchina e l'azionamento del mandrino sulla stessa scheda.|
|<img src="icons/repos/EH3D-NODE-BUNGARD-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑BUNGARD‑HMI](https://github.com/JuanenRac/EH3D-NODE-BUNGARD-HMI)|0.2.5|Touchscreen da 10,1 pollici con ESP32-P4 che controlla una macchina Bungard CCD: le schermate del programma desktop, avvisi e comandi vocali in otto lingue e un arresto hardware che non passa dallo schermo.|
|<img src="icons/repos/EH3D-NODE-BUNGARD-AUX.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑BUNGARD‑AUX](https://github.com/JuanenRac/EH3D-NODE-BUNGARD-AUX)|0.1.8|Nodo ESP32-S3 per la testa di foratura di una macchina Bungard CCD: il video della sua telecamera (OV2640 o OV5640) come telecamera IP (RTSP e ONVIF), l'altezza del tavolo misurata con un laser, la velocità e la temperatura del mandrino e un'uscita di protezione.|
|<img src="icons/repos/EH3D-NODE-HMI-GUI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑HMI‑GUI](https://github.com/JuanenRac/EH3D-NODE-HMI-GUI)|0.2.4|Controller manuale touch da 10 pollici / mobile di uso generale con ESP32-P4/ESP32-C6 per il jog in tempo reale, l'azzeramento (G54/G55) e l'arresto di emergenza.|
|<img src="icons/repos/EH3D-NODE-PNP-FEEDER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑PNP‑FEEDER](https://github.com/JuanenRac/EH3D-NODE-PNP-FEEDER)|0.0.8|Nodo ESP32-S3 dei feeder a nastro di una macchina pick and place: comanda una catena di fino a 32 feeder intelligenti su un bus RS-485 a trame, con rilevamento di alveolo, tensione e inceppamento, e riferisce a EH3D-SERVER (nucleo provato sul computer e simulatore; firmware non scritto, nulla collegato all'hardware).|
|<img src="icons/repos/EH3D-NODE-PNP-HEAD.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑PNP‑HEAD](https://github.com/JuanenRac/EH3D-NODE-PNP-HEAD)|0.0.8|Nodo ESP32-S3 della testa a ugelli di una macchina pick and place: assi Z e di rotazione, pompa del vuoto e valvole con misura della pressione, soffio, illuminazione e interblocchi di sicurezza, e riferisce a EH3D-SERVER (nucleo provato sul computer e simulatore; firmware non scritto, nulla collegato all'hardware).|

### 💠 Progetti PHOENIX:
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-PHOENIX-PCB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑PCB](https://github.com/JuanenRac/EH3D-PHOENIX-PCB)|0.3.5|Ambiente EDA: acquisizione di schemi, layout di PCB, strumenti di verifica, simulazione di circuiti e moduli specializzati per alimentatori switching (SMPS) e RF.|
|<img src="icons/repos/EH3D-PHOENIX-CAD.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑CAD](https://github.com/JuanenRac/EH3D-PHOENIX-CAD)|0.2.6|CAD meccanico parametrico dedicato alla progettazione di contenitori, telai e dissipatori termici.|
|<img src="icons/repos/EH3D-PHOENIX-3DP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑3DP](https://github.com/JuanenRac/EH3D-PHOENIX-3DP)|0.2.2|Prepara le stampe 3D: legge modelli STL, OBJ e 3MF, include 120 profili di stampante, esegue lo slicing in G-code con limiti di temperatura sicuri e dialoga con Moonraker, OctoPrint ed EH3D-SERVER (provato solo su simulatori).|
|<img src="icons/repos/EH3D-DESIGN-VERIFIER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DESIGN‑VERIFIER](https://github.com/JuanenRac/EH3D-DESIGN-VERIFIER)|0.1.1|Verificatore ingegneristico completo per le validazioni incrociate e il controllo di qualità del progetto.|
|<img src="icons/repos/EH3D-VALIDATION-LAB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑VALIDATION‑LAB](https://github.com/JuanenRac/EH3D-VALIDATION-LAB)|0.1.0|Ambiente di test incaricato di gestire i casi d'uso di riferimento e i test di regressione del sistema.|
|<img src="icons/repos/EH3D-DESIGN-HISTORY.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DESIGN‑HISTORY](https://github.com/JuanenRac/EH3D-DESIGN-HISTORY)|0.1.0|Sistema di controllo di versione che conserva la storia semantica e l'evoluzione logica del progetto.|
|<img src="icons/repos/EH3D-PROJECT-PASSPORT.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PROJECT‑PASSPORT](https://github.com/JuanenRac/EH3D-PROJECT-PASSPORT)|0.1.1|Generatore del passaporto tecnico archiviabile e riproducibile per la verifica completa di un progetto.|
|<img src="icons/repos/EH3D-COMPONENT-INTELLIGENCE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑COMPONENT‑INTELLIGENCE](https://github.com/JuanenRac/EH3D-COMPONENT-INTELLIGENCE)|0.0.9|Database tecnico avanzato arricchito con metadati sui componenti elettronici.|
|<img src="icons/repos/EH3D-MANUFACTURING-PROFILE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑MANUFACTURING‑PROFILE](https://github.com/JuanenRac/EH3D-MANUFACTURING-PROFILE)|0.1.0|Gestore di profili per le capacità dei macchinari di ciascuna fabbrica e i vincoli tecnici dei fornitori.|
|<img src="icons/repos/EH3D-THERMAL-LAB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑THERMAL‑LAB](https://github.com/JuanenRac/EH3D-THERMAL-LAB)|0.0.8|Laboratorio di simulazione termica progressiva accoppiato direttamente al progetto fisico.|
|<img src="icons/repos/EH3D-LAB-BRIDGE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑LAB‑BRIDGE](https://github.com/JuanenRac/EH3D-LAB-BRIDGE)|0.1.0|Modulo di correlazione che funge da ponte diretto tra i dati di simulazione e le misure reali di laboratorio.|
|<img src="icons/repos/EH3D-DESIGN-EXPLORER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DESIGN‑EXPLORER](https://github.com/JuanenRac/EH3D-DESIGN-EXPLORER)|0.1.1|Ambiente di esplorazione per confrontare e analizzare alternative o rami del progetto.|

### 💠 Progetti ANDROID/IOS:
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-ANDROID-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑ANDROID‑CONTROL](https://github.com/JuanenRac/EH3D-ANDROID-CONTROL)|0.3.4|App Android client di EH3D-SERVER.|
|<img src="icons/repos/EH3D-IOS-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑IOS‑CONTROL](https://github.com/JuanenRac/EH3D-IOS-CONTROL)|0.3.3|App iOS client di EH3D-SERVER.|
|<img src="icons/repos/EH3D-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑WATCH](https://github.com/JuanenRac/EH3D-WATCH)|0.0.4|Client per orologio: mostra lo stato delle macchine e chiede solo di mettere in pausa i loro lavori, mai un arresto di emergenza; provato solo con un simulatore.|

### 🛠️ Strumenti complementari
|Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|Versione&nbsp;|Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-VISION-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑VISION‑STUDIO](https://github.com/JuanenRac/EH3D-VISION-STUDIO)|0.2.4|Trova segni fiduciali rotondi in un'immagine, converte i pixel in millimetri, corregge la distorsione dell'obiettivo e calcola la rotazione e lo spostamento di una scheda; la telecamera dal vivo, la rete neurale e la finestra sono previste.|
|<img src="icons/repos/EH3D-AUTOLEVEL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑AUTOLEVEL](https://github.com/JuanenRac/EH3D-AUTOLEVEL)|0.2.4|Processore di mesh per altezze topografiche (Z-Probing) e interpolazione G-code per la compensazione superficiale.|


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

**SYNWAVE** è un progetto di trasmettitore ed eccitatore digitale FM e DAB: server, studio web, pannello locale, client mobili e per orologio, la catena del segnale, FPGA, RF e l'hardware intorno. Frequenze e potenze sono obiettivi di progetto, non risultati misurati.

**Aggiornatore:** [SYNWAVE-UPDATER](https://github.com/JuanenRac/SYNWAVE-UPDATER) (versione iniziale) rileva, installa e aggiorna i repository di questo ecosistema, e [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) gli passa il lavoro. Non tutti i repository hanno ancora una release; nel canale predefinito non c'è nulla da installare per quelli che non ne hanno.

<!-- progress:synwave -->
`\[█████████░░░░░░░░░░░] 45%` — Calcolato da dati reali: la maturità e la prova che ciascuno dei suoi 27 repository dichiara nel proprio manifesto, più le sue versioni pubblicate, i suoi test, la CI verde e la documentazione in otto lingue. Il traguardo del 100% è un ecosistema completamente integrato che funziona su hardware reale.
<!-- /progress:synwave -->

<!-- status:synwave -->
### 🚦 Stato dell'ecosistema

Calcolato per l'intero ecosistema da dati reali, mai a mano; una spia diventa verde dal 90 % dei repository, gialla dal 60 % e arancione dal 30 %.

| Area | Stato | Avanzamento | Nota |
| --- | :---: | --- | --- |
| Software | 🟠 | `████▊░░░░░ 48%` | 13 repository su 27 sono almeno funzionali, secondo la maturità che ciascuno dichiara nel proprio manifesto. |
| Test | 🟡 | `███████▊░░ 78%` | 21 repository su 27 hanno test automatici. |
| Integrazione continua | 🟢 | `██████████ 100%` | 27 repository su 27 hanno l'ultima esecuzione della CI sul ramo principale verde. |
| Versioni pubblicate | 🟢 | `█████████▎ 93%` | 25 repository su 27 hanno pubblicato almeno una versione. |
| Documentazione | 🟢 | `██████████ 100%` | 27 repository su 27 hanno il README nelle otto lingue. |
| Simulazione | 🟡 | `████████▏░ 81%` | 22 repository su 27 sono stati verificati almeno in un simulatore. |
| Hardware reale | 🔴 | `█▍░░░░░░░░ 14%` | 1 dei 7 repository che dipendono dall'hardware sono stati verificati al banco o sul campo; gli altri non hanno mai funzionato con l'apparecchiatura reale. |
| Produzione | 🔴 | `░░░░░░░░░░ 0%` | 0 repository su 27 sono consolidati o in produzione. |
<!-- /status:synwave -->

> [!IMPORTANT]
> **Prime fasi di sviluppo.** Il software viene realizzato e provato senza hardware. Nulla trasmette per impostazione predefinita e nulla ha girato su hardware reale.

## 🏗️ Come è costruito SYNWAVE

- **Server e client**: SYNWAVE-SERVER (TypeScript) offre HTTP, WebSocket e MQTT allo Studio web, alle app e all'SDK.
- **Catena del segnale**: acquisizione dei contenuti, codifica, multiplazione e programmazione, poi lo stadio FPGA e il controllo RF con permesso di trasmissione.
- **Hardware**: la scheda portante, gli stadi di amplificazione, gli alimentatori e il firmware dei controllori sono lavoro di progettazione, non progetti finiti.
- **Senza hardware**: i dispositivi sono simulati.

## 📁 Catalogo dei progetti SYNWAVE

### Piattaforma e client
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Versione&nbsp; | Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-CORE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑CORE](https://github.com/JuanenRac/SYNWAVE-CORE) | 0.0.8 | Il modello comune di SYNWAVE: i contratti e le definizioni su cui si basano gli altri repository. |
| <img src="icons/repos/SYNWAVE-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑DOCS](https://github.com/JuanenRac/SYNWAVE-DOCS) | 0.0.9 | La documentazione pubblica di SYNWAVE e gli strumenti che disegnano il marchio e scrivono i README di tutti i repository. |
| <img src="icons/repos/SYNWAVE-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑SERVER](https://github.com/JuanenRac/SYNWAVE-SERVER) | 0.1.7 | Il server di SYNWAVE: il punto unico con cui parlano i client per API, stato e orchestrazione. |
| <img src="icons/repos/SYNWAVE-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑STUDIO](https://github.com/JuanenRac/SYNWAVE-STUDIO) | 0.1.7 | L'applicazione web per configurare e usare SYNWAVE da un computer. |
| <img src="icons/repos/SYNWAVE-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑HMI](https://github.com/JuanenRac/SYNWAVE-HMI) | 0.1.1 | La console locale dell'apparato, su un display touch ESP32-P4. |
| <img src="icons/repos/SYNWAVE-HMI-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑HMI‑NETWORK](https://github.com/JuanenRac/SYNWAVE-HMI-NETWORK) | 0.0.1* | La versione di rete dello schermo locale, su un display touch ESP32-P4 con Ethernet. |
| <img src="icons/repos/SYNWAVE-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑ANDROID](https://github.com/JuanenRac/SYNWAVE-ANDROID) | 0.0.7 | L'app Android per supervisionare e controllare SYNWAVE da telefono o tablet. |
| <img src="icons/repos/SYNWAVE-IOS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑IOS](https://github.com/JuanenRac/SYNWAVE-IOS) | 0.0.1* | L'applicazione per iPhone per supervisionare e comandare SYNWAVE; non provata su un dispositivo. |
| <img src="icons/repos/SYNWAVE-WATCH-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑WATCH‑ANDROID](https://github.com/JuanenRac/SYNWAVE-WATCH-ANDROID) | 0.0.3 | L'app Wear OS per avvisi e un breve riepilogo dello stato al polso. |

### Catena del segnale e di controllo
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Versione&nbsp; | Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-MEDIA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑MEDIA](https://github.com/JuanenRac/SYNWAVE-MEDIA) | 0.0.5 | Acquisizione dei contenuti: sorgenti, buffer, ricampionamento e metadati prima della codifica. |
| <img src="icons/repos/SYNWAVE-ENCODER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑ENCODER](https://github.com/JuanenRac/SYNWAVE-ENCODER) | 0.0.9 | I motori di codifica di SYNWAVE, sviluppati dal progetto. |
| <img src="icons/repos/SYNWAVE-MUX.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑MUX](https://github.com/JuanenRac/SYNWAVE-MUX) | 0.1.2 | Multiplazione secondo lo standard di diffusione, per FM e DAB. |
| <img src="icons/repos/SYNWAVE-BROADCAST.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑BROADCAST](https://github.com/JuanenRac/SYNWAVE-BROADCAST) | 0.0.5 | Pianificazione e coordinamento dei servizi in onda: profili, continuità e failover. |
| <img src="icons/repos/SYNWAVE-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑CONTROL](https://github.com/JuanenRac/SYNWAVE-CONTROL) | 0.0.7 | Il confine tra i servizi e l'hardware: astrazione, driver e supervisione. |
| <img src="icons/repos/SYNWAVE-FPGA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑FPGA](https://github.com/JuanenRac/SYNWAVE-FPGA) | 0.0.7 | Il progetto FPGA: la parte in tempo reale del percorso del segnale e le sue protezioni hardware. |
| <img src="icons/repos/SYNWAVE-RF.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑RF](https://github.com/JuanenRac/SYNWAVE-RF) | 0.0.3 | Controllo RF: profili, permesso di trasmissione, dati di calibrazione e telemetria. |
| <img src="icons/repos/SYNWAVE-RF-ANALYZER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑RF‑ANALYZER](https://github.com/JuanenRac/SYNWAVE-RF-ANALYZER) | 0.0.7 | Acquisizione e misura su un campione accoppiato del segnale in uscita. |

### Hardware e firmware
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Versione&nbsp; | Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-HARDWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑HARDWARE](https://github.com/JuanenRac/SYNWAVE-HARDWARE) | 0.0.1 | I file di progetto della scheda carrier: convertitori, clock, RF a basso livello e interblocco. |
| <img src="icons/repos/SYNWAVE-PA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑PA](https://github.com/JuanenRac/SYNWAVE-PA) | 0.0.2 | Il progetto di stadi di potenza FM e DAB separati, con filtri e raffreddamento. |
| <img src="icons/repos/SYNWAVE-POWER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑POWER](https://github.com/JuanenRac/SYNWAVE-POWER) | 0.0.2 | Il progetto di alimentatori, distribuzione in continua, protezioni e sequenza di accensione. |
| <img src="icons/repos/SYNWAVE-FIRMWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑FIRMWARE](https://github.com/JuanenRac/SYNWAVE-FIRMWARE) | 0.0.3 | Il firmware dei controllori nei moduli: stadi di potenza, alimentatori e supervisore ausiliario. |

### Supporto
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Versione&nbsp; | Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-OS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑OS](https://github.com/JuanenRac/SYNWAVE-OS) | 0.0.9 | L'immagine Linux del modulo di calcolo, con servizi, aggiornamenti e ripristino. |
| <img src="icons/repos/SYNWAVE-INFRA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑INFRA](https://github.com/JuanenRac/SYNWAVE-INFRA) | 0.0.2 | Distribuzione: pacchetti, firma, elenchi dei componenti, installazione e ripristino. |
| <img src="icons/repos/SYNWAVE-TOOLS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑TOOLS](https://github.com/JuanenRac/SYNWAVE-TOOLS) | 0.0.7 | Strumenti di sviluppo: validatori, diagnostica, analisi dei log e ausili da laboratorio. |
| <img src="icons/repos/SYNWAVE-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑UPDATER](https://github.com/JuanenRac/SYNWAVE-UPDATER) | 0.0.4 | Rileva, installa e aggiorna i repository SYNWAVE; una versione iniziale. |
| <img src="icons/repos/SYNWAVE-TEST.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑TEST](https://github.com/JuanenRac/SYNWAVE-TEST) | 0.0.7 | Simulatori, vettori di conformità e banchi di prova per tutto l'ecosistema. |
| <img src="icons/repos/SYNWAVE-SDK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑SDK](https://github.com/JuanenRac/SYNWAVE-SDK) | 0.0.7 | Librerie client per i programmi che usano l'API pubblica di SYNWAVE. |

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

**NEXUSWAVE** è un progetto di piattaforma di radiodiffusione FM analogica: audio IP, elaborazione, MPX stereo e RDS sulla banda base MPX, monitoraggio e supervisione dei trasmettitori tramite nodi di campo, un server e uno studio web. Non genera né amplifica RF.

**Aggiornatore:** [NEXUSWAVE-UPDATER](https://github.com/JuanenRac/NEXUSWAVE-UPDATER) (versione iniziale) rileva, installa e aggiorna i repository di questo ecosistema, e [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) gli passa il lavoro. Non tutti i repository hanno ancora una release; nel canale predefinito non c'è nulla da installare per quelli che non ne hanno.

<!-- progress:nexuswave -->
`\[██████████▎░░░░░░░░░] 51%` — Calcolato da dati reali: la maturità e la prova che ciascuno dei suoi 25 repository dichiara nel proprio manifesto, più le sue versioni pubblicate, i suoi test, la CI verde e la documentazione in otto lingue. Il traguardo del 100% è un ecosistema completamente integrato che funziona su hardware reale.
<!-- /progress:nexuswave -->

<!-- status:nexuswave -->
### 🚦 Stato dell'ecosistema

Calcolato per l'intero ecosistema da dati reali, mai a mano; una spia diventa verde dal 90 % dei repository, gialla dal 60 % e arancione dal 30 %.

| Area | Stato | Avanzamento | Nota |
| --- | :---: | --- | --- |
| Software | 🟡 | `███████▋░░ 76%` | 19 repository su 25 sono almeno funzionali, secondo la maturità che ciascuno dichiara nel proprio manifesto. |
| Test | 🟢 | `█████████▎ 92%` | 23 repository su 25 hanno test automatici. |
| Integrazione continua | 🟢 | `██████████ 100%` | 25 repository su 25 hanno l'ultima esecuzione della CI sul ramo principale verde. |
| Versioni pubblicate | 🟢 | `█████████▎ 92%` | 23 repository su 25 hanno pubblicato almeno una versione. |
| Documentazione | 🟢 | `██████████ 100%` | 25 repository su 25 hanno il README nelle otto lingue. |
| Simulazione | 🟡 | `████████▊░ 88%` | 22 repository su 25 sono stati verificati almeno in un simulatore. |
| Hardware reale | 🔴 | `█▏░░░░░░░░ 11%` | 1 dei 9 repository che dipendono dall'hardware sono stati verificati al banco o sul campo; gli altri non hanno mai funzionato con l'apparecchiatura reale. |
| Produzione | 🔴 | `░░░░░░░░░░ 0%` | 0 repository su 25 sono consolidati o in produzione. |
<!-- /status:nexuswave -->

> [!IMPORTANT]
> **Prime fasi di sviluppo.** Il software viene realizzato e provato senza hardware. Nessuna scheda è stata progettata e nulla ha girato su hardware reale.

## 🏗️ Come è costruito NEXUSWAVE

- **Nodi**: i nodi di campo trasformano l'audio IP in MPX stereo con RDS, elaborano l'audio, monitorano il segnale e supervisionano trasmettitori compatibili.
- **Server e client**: NEXUSWAVE-SERVER (TypeScript) parla HTTP, WebSocket e MQTT con i nodi, lo Studio web, le app e l'SDK.
- **Autonomia**: il server non è un singolo punto di guasto; ogni nodo è pensato per continuare senza di esso.
- **Senza hardware**: un simulatore di nodo scrive i messaggi del contratto.

## 📁 Catalogo dei progetti NEXUSWAVE

### Base della piattaforma e contratti
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Versione&nbsp; | Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-CORE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑CORE](https://github.com/JuanenRac/NEXUSWAVE-CORE) | 0.0.6 | Contratti, modelli e schemi condivisi di NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-API.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑API](https://github.com/JuanenRac/NEXUSWAVE-API) | 0.0.7 | Contratto HTTP, WebSocket e MQTT versionato di NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-SDK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑SDK](https://github.com/JuanenRac/NEXUSWAVE-SDK) | 0.0.7 | Librerie client dell'API di NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑DOCS](https://github.com/JuanenRac/NEXUSWAVE-DOCS) | 0.0.6 | Documentazione, marchio e generatore di README di NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-TEST.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑TEST](https://github.com/JuanenRac/NEXUSWAVE-TEST) | 0.0.4 | Simulatori, vettori di conformità e banchi di NEXUSWAVE. |

### Audio, nodi e hardware
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Versione&nbsp; | Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-AUDIO-DSP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑AUDIO‑DSP](https://github.com/JuanenRac/NEXUSWAVE-AUDIO-DSP) | 0.0.6 | Algoritmi DSP riutilizzabili e motori MPX e RDS. |
| <img src="icons/repos/NEXUSWAVE-FIRMWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑FIRMWARE](https://github.com/JuanenRac/NEXUSWAVE-FIRMWARE) | 0.0.7 | Software embedded comune dei nodi NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-NODE-IP-MPX.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑IP‑MPX](https://github.com/JuanenRac/NEXUSWAVE-NODE-IP-MPX) | 0.0.8 | Audio IP in MPX stereo e RDS. |
| <img src="icons/repos/NEXUSWAVE-NODE-RDS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑RDS](https://github.com/JuanenRac/NEXUSWAVE-NODE-RDS) | 0.0.8 | Nodo di generazione RDS. |
| <img src="icons/repos/NEXUSWAVE-NODE-AUDIO-PROCESSOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑AUDIO‑PROCESSOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-AUDIO-PROCESSOR) | 0.0.6 | Nodo di elaborazione audio e ridondanza delle sorgenti. |
| <img src="icons/repos/NEXUSWAVE-NODE-MONITOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑MONITOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-MONITOR) | 0.0.7 | Monitor e analizzatore di audio, MPX e RDS. |
| <img src="icons/repos/NEXUSWAVE-NODE-TRANSMITTER-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑TRANSMITTER‑CONTROL](https://github.com/JuanenRac/NEXUSWAVE-NODE-TRANSMITTER-CONTROL) | 0.0.6 | Telemetria, allarmi e controllo autorizzato dei trasmettitori. |
| <img src="icons/repos/NEXUSWAVE-HARDWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑HARDWARE](https://github.com/JuanenRac/NEXUSWAVE-HARDWARE) | 0.0.2 | Elettronica, meccanica e catena MPX analogica. |
| <img src="icons/repos/NEXUSWAVE-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑HMI](https://github.com/JuanenRac/NEXUSWAVE-HMI) | 0.1.0 | Schermo tattile locale di esercizio. |
| <img src="icons/repos/NEXUSWAVE-HMI-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑HMI‑NETWORK](https://github.com/JuanenRac/NEXUSWAVE-HMI-NETWORK) | 0.0.1* | La versione di rete dello schermo locale, su un display touch ESP32-P4 con Ethernet. |

### Server e servizi
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Versione&nbsp; | Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑SERVER](https://github.com/JuanenRac/NEXUSWAVE-SERVER) | 0.1.0 | Server API di NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NETWORK](https://github.com/JuanenRac/NEXUSWAVE-NETWORK) | 0.0.3 | Trasporto, rilevamento e comunicazione sicura. |
| <img src="icons/repos/NEXUSWAVE-MONITORING.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑MONITORING](https://github.com/JuanenRac/NEXUSWAVE-MONITORING) | 0.0.7 | Servizio di telemetria e allarmi del server. |

### Client e strumenti
| Repository&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Versione&nbsp; | Descrizione&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-UI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑UI](https://github.com/JuanenRac/NEXUSWAVE-UI) | 0.0.4 | Componenti web condivisi e regole di design. |
| <img src="icons/repos/NEXUSWAVE-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑STUDIO](https://github.com/JuanenRac/NEXUSWAVE-STUDIO) | 0.1.2 | Console web di NEXUSWAVE. |
| <img src="icons/repos/NEXUSWAVE-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑ANDROID](https://github.com/JuanenRac/NEXUSWAVE-ANDROID) | 0.0.6 | Controllo remoto e supervisione su Android. |
| <img src="icons/repos/NEXUSWAVE-IOS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑IOS](https://github.com/JuanenRac/NEXUSWAVE-IOS) | 0.0.1* | Gestione e monitoraggio da remoto su iPhone; non provata su un dispositivo. |
| <img src="icons/repos/NEXUSWAVE-WATCH-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑WATCH‑ANDROID](https://github.com/JuanenRac/NEXUSWAVE-WATCH-ANDROID) | 0.0.3 | Stato e allarmi su un orologio Wear OS. |
| <img src="icons/repos/NEXUSWAVE-TOOLS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑TOOLS](https://github.com/JuanenRac/NEXUSWAVE-TOOLS) | 0.0.5 | Utilità di prova, diagnostica e manutenzione. |
| <img src="icons/repos/NEXUSWAVE-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑UPDATER](https://github.com/JuanenRac/NEXUSWAVE-UPDATER) | 0.0.5 | Rileva, installa e aggiorna i repository NEXUSWAVE; una versione iniziale. |

---

# 🧰 TOOLS

<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/TOOLS_BANNER.svg" alt="Banner dell'ecosistema TOOLS" width="100%">
</p>

Oltre ai sei ecosistemi c'è un settimo gruppo: strumenti indipendenti che stanno in piedi da soli e crescono nel tempo.

**Aggiornatore:** nessuno proprio; [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) è uno dei suoi strumenti e passa il lavoro all'aggiornatore di ciascuno dei sei ecosistemi che ne hanno uno.

<!-- progress:electro-hobby-3d -->
`\[██████████░░░░░░░░░░] 50%` — Calcolato da dati reali: la maturità e la prova che ciascuno dei suoi 4 repository dichiara nel proprio manifesto, più le sue versioni pubblicate, i suoi test, la CI verde e la documentazione in otto lingue. Il traguardo del 100% è un ecosistema completamente integrato che funziona su hardware reale.
<!-- /progress:electro-hobby-3d -->

<!-- status:electro-hobby-3d -->
### 🚦 Stato dell'ecosistema

Calcolato per l'intero ecosistema da dati reali, mai a mano; una spia diventa verde dal 90 % dei repository, gialla dal 60 % e arancione dal 30 %.

| Area | Stato | Avanzamento | Nota |
| --- | :---: | --- | --- |
| Software | 🟠 | `█████░░░░░ 50%` | 2 repository su 4 sono almeno funzionali, secondo la maturità che ciascuno dichiara nel proprio manifesto. |
| Test | 🟡 | `███████▌░░ 75%` | 3 repository su 4 hanno test automatici. |
| Integrazione continua | 🟢 | `██████████ 100%` | 4 repository su 4 hanno l'ultima esecuzione della CI sul ramo principale verde. |
| Versioni pubblicate | 🟢 | `██████████ 100%` | 4 repository su 4 hanno pubblicato almeno una versione. |
| Documentazione | 🟢 | `██████████ 100%` | 4 repository su 4 hanno il README nelle otto lingue. |
| Simulazione | 🟠 | `█████░░░░░ 50%` | 2 repository su 4 sono stati verificati almeno in un simulatore. |
| Hardware reale | 🟢 | `██████████ 100%` | 2 dei 2 repository che dipendono dall'hardware sono stati verificati al banco o sul campo; gli altri non hanno mai funzionato con l'apparecchiatura reale. |
| Produzione | 🔴 | `░░░░░░░░░░ 0%` | 0 repository su 4 sono consolidati o in produzione. |
<!-- /status:electro-hobby-3d -->

## 🧭 Cosa copre il gruppo Tools

Il gruppo raccoglie i programmi che stanno sopra gli ecosistemi e non ne richiedono nessuno. Il **monitor di Actions** controlla i workflow di tutti i repository su una pagina locale, in un'edizione completa (con sentinella) e in una lite, e a entrambe si può collegare uno strumento di IA; offre inoltre i pannelli della sentinella come dati, una modalità a bassa quota, una GitHub App di sola lettura e il pannello centrale di questo profilo come base. L'**aggiornatore della suite** passa il lavoro all'aggiornatore di ogni ecosistema. Il pannello dà al gruppo una scheda propria con versione, pubblicazione, CI e test di ogni strumento, e il suo avanzamento e il suo stato sono calcolati come quelli degli altri sei.

## 📁 Catalogo dei progetti TOOLS

| Strumento&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Versione&nbsp; | Cos'è&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/TOOLS-GITHUB-ACTIONS-MONITOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[TOOLS‑GITHUB‑ACTIONS‑MONITOR](https://github.com/JuanenRac/TOOLS-GITHUB-ACTIONS-MONITOR) | 2.2.7 | Controlla i workflow GitHub Actions di tutti i tuoi repository e mostra su una pagina locale, in otto lingue, cosa è rosso, bloccato o in attesa, con metriche per Grafana. |
| <img src="icons/repos/TOOLS-GITHUB-ACTIONS-MONITOR-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[TOOLS‑GITHUB‑ACTIONS‑MONITOR‑ANDROID](https://github.com/JuanenRac/TOOLS-GITHUB-ACTIONS-MONITOR-ANDROID) | 0.1.4 | App Android del monitor: leggi sul telefono lo stato e gli avvisi del tuo monitor (preliminare; non ancora provata su un telefono). |
| <img src="icons/repos/TOOLS-GITHUB-ACTIONS-MONITOR-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[TOOLS‑GITHUB‑ACTIONS‑MONITOR‑WATCH](https://github.com/JuanenRac/TOOLS-GITHUB-ACTIONS-MONITOR-WATCH) | 0.0.2 | Compagno per smartwatch (Wear OS) dell'app Android: uno sguardo allo stato della CI e agli avvisi (solo struttura di base; non è ancora stato costruito nulla). |
| <img src="icons/repos/ELECTRO-HOBBY-3D-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ELECTRO‑HOBBY‑3D‑UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) | 0.2.3 | L'unica finestra e riga di comando che passano il lavoro all'aggiornatore di ogni ecosistema. |

\---

## 🤝 Contribuire

Ogni ecosistema rappresenta un'iniziativa autonoma con i propri progetti. Ciascun progetto adotta linee guida di contribuzione specifiche. Si prega di fare riferimento alle singole repository per i dettagli tecnici.

Le etichette delle issue sono standardizzate in ogni repository HYDRA-UMC tramite il file [`.github/labels.yml`](.github/labels.yml) presente in questa stessa repository e sincronizzato da [`.github/workflows/sync-labels.yml`](.github/workflows/sync-labels.yml) — è sufficiente modificare quel singolo file per aggiornare un'etichetta ovunque contemporaneamente, anziché agire manualmente per ogni repository. A differenza della dashboard sottostante, questo elenco è statico (una vera e propria matrice di GitHub Actions, non una scoperta dinamica): una repository appena aggiunta necessita anch'essa di una voce dedicata, e non solo di un file `hydra-umc.project.json`.

Una dashboard di stato in tempo reale che copre ogni repository pubblica dei sei ecosistemi — ciascuna scoperta autonomamente tramite il proprio manifest (`hydra-umc.project.json`, `urtc.project.json`, `armor.project.json`, `eh3d.project.json`, `synwave.project.json`, `nexuswave.project.json`, più `electro-hobby-3d.project.json` per le repository cross-ecosistema), letta direttamente dal branch di default di ciascuna repository senza elenchi fissi — viene rigenerata da [`.github/workflows/build-dashboard.yml`](.github/workflows/build-dashboard.yml) immediatamente al push su un progetto (tramite il `dashboard-dispatch.yml` di ciascuna repository) e, come rete di sicurezza, due volte all'ora, venendo pubblicata da `docs/` tramite GitHub Pages: [**juanenrac.github.io/JuanenRac**](https://juanenrac.github.io/JuanenRac/). Mostra stack, target di deploy e versione corrente, una classificazione reale della maturità per progetto (scaffolding / functional / established / production, determinata dal CHANGELOG di ogni progetto — vedi [`HYDRA-UMC-UPDATER/registry.py`](https://github.com/JuanenRac/HYDRA-UMC-UPDATER/blob/main/src/hydra_umc_updater/registry.py)), il relativo ruolo (API / UI / CLI / firmware / libreria / servizio / strumento), un albero genealogico genitore-figlio e note puntuali su ciò che risulta implementato alla data odierna. Il file [`ecosystem-catalog.json`](ecosystem-catalog.json) elenca tali ecosistemi e i relativi manifest in un unico posto, e la compilazione della dashboard si interrompe in caso di discrepanza.

La scheda **Codice** della dashboard mostra le righe di codice, commenti, test e documentazione di ogni repository, con barre impilate di codice, test e documentazione, la distribuzione dei linguaggi di programmazione, una cronologia giornaliera e una tabella ordinabile e filtrabile per repository, ecosistema e tipo. La sua vista **Modifiche** legge il CHANGELOG di ogni repository: versioni, voci, il tipo di ogni voce (correzione, aggiunta, sicurezza, documentazione...) deciso da parole modificabili, il ritmo dei tag di GitHub, una classifica, le voci di ogni versione e l'esportazione della tabella in CSV o JSON. [`.github/workflows/code-stats.yml`](.github/workflows/code-stats.yml) conta tutto una volta al giorno su cloni superficiali con [`scripts/code_stats.py`](scripts/code_stats.py) e le regole di [`code-stats-config.json`](code-stats-config.json); vedi [`docs/CODE_STATS.md`](docs/CODE_STATS.md). Le righe sono contate per sette gruppi: i sei ecosistemi e Tools (il monitor di Actions e l'aggiornatore della suite), che è anche un filtro e una serie dei grafici.

La dashboard dice cosa copre e non si ferma quando GitHub rifiuta una lettura. Accanto ai contatori degli ecosistemi una scheda indica i repository pubblici del proprietario, quanti ne elenca la pagina e quanti non hanno un manifesto (la scheda **Non classificati** li nomina), e un avviso elenca i repository nuovi, archiviati o scomparsi dall'ultima pagina. Le sue letture dell'API di GitHub vengono salvate: un repository non modificato dall'ultima lettura non viene riletto, una risposta invariata (ETag) non consuma quota e, se la quota è esaurita o GitHub non risponde, la pagina conserva l'ultima risposta buona, contrassegnata con la sua età, invece di far fallire la compilazione ([`docs/GITHUB_READS.md`](docs/GITHUB_READS.md)). Cosa sia una compilazione in rosso ha una sola definizione, [`scripts/ci_rules.py`](scripts/ci_rules.py), verificata sugli stessi casi del monitor locale di Actions ([`docs/CI_RED_CONTRACT.md`](docs/CI_RED_CONTRACT.md)).

La scheda **Build** aggiunge la velocità dei workflow (p50 e p95 delle esecuzioni riuscite), il tempo che un'esecuzione attende in coda e i workflow che falliscono e poi passano sullo stesso commit, con le stesse definizioni del monitor locale di Actions. La scheda **Script** aggiunge i rilievi di un linter di workflow con i tre livelli del monitor (informazione, avviso, errore), contati per ecosistema, tipo e regola; le sue cinque regole si possono disattivare o cambiare di livello in `code-stats-config.json`; il riepilogo mostra il gruppo **Tools** (il monitor di Actions e l'aggiornatore della suite) con la versione di ogni strumento, una barra di avanzamento e un filtro, e il badge del profilo conta i sei ecosistemi più Tools. Il tempo in coda è quello dell'intera esecuzione (dalla creazione all'avvio), non quello di ogni job come nel monitor locale, per evitare letture aggiuntive dell'API.

## 🧭 Collaborazione su GitHub

Il [modello di collaborazione GitHub](docs/GITHUB_COLLABORATION.md) definisce una Wiki centrale, un Progetto di ecosistema, l'ambito delle Discussioni, i criteri di rilascio e il confine di automazione condiviso. I moduli per le issue gestiti centralmente ([`ISSUE\_TEMPLATE`](.github/ISSUE_TEMPLATE/)) e il template di pull-request ([`PULL\_REQUEST\_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md)) rendono tracciabili il software, la validazione hardware e il lavoro di documentazione senza duplicare i manuali di progetto.

Il workflow di salute della community è intenzionalmente manuale e impostato in modalità dry-run per default. Una volta configurato il token `COMMUNITY\_HEALTH\_SYNC\_TOKEN`, è possibile copiare esclusivamente questi template gestiti in ogni repository che pubblica un manifest HYDRA-UMC; il sistema non cancella mai un template specifico di un progetto.

**Copyright (C) 2026 JuanenRac (Electro Hobby 3D)** - Licenza GPL-3.0.

