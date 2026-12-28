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
  <a href="README\_zho.md">🇨🇳 简体中文</a> |
  <b>🇯🇵 日本語</b> |
  <a href="README\_por.md">🇵🇹 Português</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0-blue.svg" alt="License GPL 3.0">
  <img src="https://img.shields.io/badge/Hardware-CERN%20OHL--S-orange.svg" alt="Hardware CERN OHL">
  <img src="https://img.shields.io/badge/Ecosystems-6%20%2B%20Tools-00E5FF.svg" alt="6 つのエコシステムとツールのグループ">
</p>

6つの独立したエンジニアリングエコシステム、1人の作者。**HYDRA-UMC**は、リアルタイムファームウェアから認知AIまで網羅する多層構造の産業用ロボティクスプラットフォームです。**URTC**は、ロボットののエンドエフェクター専用のユニバーサル・ロボットツール・サブシステムであり、リアルタイムファームウェアとデスクトップ/Webツールを提供し、独立したバージョン管理と保守ツールを持つ独自製品として開発されています。\*\*A.R.M.O.R.\*\*は、レーダーによるプレゼンス検知、ソーラーおよび電気モニタリング、Web/モバイルクライアントを備えた中央コーディネーターを含む、独立した公開型の境界セキュリティおよびホームオートメーションエコシステムです。**EH3D Fabrication Suite**は、基板（PCB）試作、CAM処理、コンピュータビジョン検査、ピック＆プレース管理、およびHYDRA-UMCハードウェアや専門の工房機械と連携するCNC/レーザー制御のための統合ソフトウェアエコシステムです。 **SYNWAVE** と **NEXUSWAVE** は、立ち上げ段階にある 2 つの放送エコシステムです。SYNWAVE はデジタル FM・DAB 送信機、NEXUSWAVE は MPX ベースバンド上のアナログ FM を対象とします。どちらもまだ初期段階で、実機では何も試していません。


## 🚦 プロジェクトの状況

各行はこのリポジトリの一部分で、信号は今日どこまで進んでいるかを示します。計画ではなく、リポジトリが示せるもの（テスト、ビルド、実行）に基づいて書かれています。

🟢 完了・検証済み · 🟡 動作する（既知の制限あり） · 🟠 一部のみ、または未検証 · 🔴 未実装または動作しない

| 領域 | 状態 | ここでの意味 |
|---|---|---|
| ダッシュボードと監視 | 🟡 | 状態ダッシュボードは、自身のコードが変わったときか、誰かがビルドを開始したときに GitHub Actions が再生成します。定期実行するワークフローはありません。CI 監視、ヘルスマトリクス、リンク検査、リリース要約は手動でのみ実行します。 |
| テスト | 🟢 | 965 件のテストが通ります（`python -m unittest discover -s tests`）：カタログ、監視、バナー、7 つのボード（HYDRA-UMC、URTC、A.R.M.O.R.、EH3D、SYNWAVE、NEXUSWAVE、Tools）のロードマップの初期投入、README の整合、ダッシュボード（各タブ、グラフ、センチネル、同じ水準の 7 つのグループ）。 |
| カタログとバージョン | 🟢 | 各プロジェクト表のバージョン（最後に公開されたリリース。`*` はまだリリースのないリポジトリのマニフェストのバージョン）と説明はスクリプトが埋めます。どちらかがずれると CI が失敗します。 |
| 進捗バー | 🟢 | 各エコシステムのパーセンテージは、各リポジトリが自分のマニフェストで宣言している成熟度と検証の根拠、公開済みのリリース、テスト、成功しているCI、8 言語のドキュメントから `scripts/ecosystem_progress.py` が算出し、ダッシュボードとともに更新されます。100% の基準は、完全に統合され実機で動作するエコシステムのままです。 |
| 8 言語の整合 | 🟢 | 8 つの README は同じ節、同じ GitHub リンク、同じ表の行数を保ち、どれかがずれるとテストが失敗します。 |
| 実機 | 🟢 | 該当なし：このリポジトリにはプロフィールとその自動化が入っており、ハードウェア上で動くものはありません。 |
| ドキュメント | 🟢 | 6 つのエコシステムを紹介する 8 言語の README、GitHub での協力ガイド、コミュニティ向けファイル。 |

**状態表の集計に含まれない実機での確認:** HYDRA-UMC はテストベンチで試しましたが、日常では使っていません。URTC のファームウェアとツールは STM32F303 基板で試しました。モニターの Android アプリは実機の電話で使いました。未試験または未確認: iOS と Hailo。自社設計の基板はまだ一枚も組み立てておらず、認証もありません。

## 🧭 Electro Hobby 3D とそのアップデーターについて

**Electro Hobby 3D** は JuanenRac の工房です。電子工作、ロボティクス、ソフトウェアを同じ場所で設計し、作り、プログラムし、テストします。各リポジトリはマニフェストで自身を記述し、独自のドキュメントを持ち、実機で試したものと試していないものを明記しています。

[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) は**アップデーターを持つ 6 つのエコシステムのアップデーター**です。1つのウィンドウと1つのコマンドラインから、各エコシステム専用のアップデーターに処理を引き渡し、リポジトリの検出・インストール・更新は各アップデーターが行います。以下の各エコシステムは、それぞれのアップデーターを示しています。

| エコシステム | 概要 | アップデーター |
|---|---|---|
| **HYDRA-UMC** | 産業用ロボティクスと機械制御。リアルタイムファームウェアから認知 AI まで | [HYDRA-UMC-UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER) |
| **URTC** | ロボットのエンドエフェクター向けファームウェアとツール | [URTC-UPDATER](https://github.com/JuanenRac/URTC-UPDATER) |
| **A.R.M.O.R.** | 境界防犯とホームオートメーション | [ARMOR-UPDATER](https://github.com/JuanenRac/ARMOR-UPDATER) |
| **EH3D Fabrication Suite** | 基板プロトタイピング、CAM、CNC とレーザー、ピックアンドプレース | [EH3D-UPDATER](https://github.com/JuanenRac/EH3D-UPDATER) |
| **SYNWAVE** | デジタル FM・DAB の送信機とエキサイター | [SYNWAVE-UPDATER](https://github.com/JuanenRac/SYNWAVE-UPDATER) |
| **NEXUSWAVE** | MPX ベースバンド上のアナログ FM 放送プラットフォーム | [NEXUSWAVE-UPDATER](https://github.com/JuanenRac/NEXUSWAVE-UPDATER) |

第7のグループ **ツール(Tools)** には、下に専用のセクションがあります。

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

**HYDRA-UMCエコシステム**へようこそ。これは、低レベルのリアルタイムファームウェアから高レベルの認知AIに及ぶ、多層構造の産業用ロボティクスプラットフォームです。この組織には、マイクロファクトリーの自動化や群ロボット工学において完璧に連携して動作するように設計された、多くの専門プロジェクトが集まっています。

**アップデーター：** [HYDRA-UMC-UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER) がこのエコシステムのリポジトリを検出・インストール・更新します。[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) は6つすべてに対して同じことを行います。

## 📈 エコシステムの進捗状況

<!-- progress:hydra-umc -->
`\[████████████░░░░░░░░] 60%` — 実際のデータから算出しています。59 件のリポジトリがそれぞれ自分のマニフェストで宣言している成熟度と検証の根拠に加えて、公開済みのリリース、テスト、成功しているCI、8 言語のドキュメントが元です。100% は、完全に統合され実機で動作するエコシステムを指します。
<!-- /progress:hydra-umc -->

<!-- status:hydra-umc -->
### 🚦 エコシステムの状態

エコシステム全体について実際のデータから算出しており、手作業では書いていません。リポジトリの 90 % 以上で緑、60 % 以上で黄、30 % 以上でオレンジになります。

| 分野 | 状態 | 進捗 | 備考 |
| --- | :---: | --- | --- |
| ソフトウェア | 🟢 | `█████████▊ 97%` | 59 件中 57 件のリポジトリが、各自のマニフェストで宣言した成熟度で少なくとも「機能する」段階です。 |
| テスト | 🟢 | `██████████ 100%` | 59 件中 59 件のリポジトリに自動テストがあります。 |
| 継続的インテグレーション | 🟢 | `██████████ 100%` | 59 件中 59 件のリポジトリで、メインブランチの直近の CI 実行が成功しています。 |
| 公開リリース | 🟢 | `██████████ 100%` | 59 件中 59 件のリポジトリが、少なくとも 1 つのリリースを公開しています。 |
| ドキュメント | 🟢 | `██████████ 100%` | 59 件中 59 件のリポジトリに、8 言語すべての README があります。 |
| シミュレーション | 🟢 | `██████████ 100%` | 59 件中 59 件のリポジトリが、少なくともシミュレーターで検証されています。 |
| 実機 | 🔴 | `█▎░░░░░░░░ 13%` | ハードウェアに依存する 38 件のうち 5 件が、ベンチまたは現場で検証されています。残りは実機で動かしたことがありません。 |
| 本番運用 | 🔴 | `▊░░░░░░░░░ 8%` | 59 件中 5 件のリポジトリが、確立済みまたは本番運用の段階です。 |
<!-- /status:hydra-umc -->

> \[!IMPORTANT]
> 🛠️ \*\*プロジェクト一時停止中 — 実機ハードウェアの構築中。\*\* バーの進行だけでなく、次の作業フェーズで実際に実行・検証できる実機（フレーム、配線、実際のCM5およびSTM32ボード）を物理的に組み立てるため、現在アクティブな開発は一時中断しています。組み立てが完了し次第、作業が再開されます。

\---

## 🚀 主な機能とスケーラビリティ

* **マルチロボットのスケーラビリティ**: 最大8台の分散型ロボットユニットをサポート（現在は3、4、5、6自由度; 将来のリリースでは7、8、9自由度およびデュアルロボットアーキテクチャに拡張予定）。
* **拡張可能なローカルステージ**: HYDRA-UMC メインボードは、3 つの PCIe ポートに差し込み式の軸カード（SPI 経由の TMC5160 ドライバー）を受け入れ、補助タスク（サブロボット、ATC（自動工具交換）リボルバー、コンベアの同期、XYZ テーブルガントリー）向けの **6 軸ローカルステージ** を構成します。

\---

## 🏗️ エコシステムのアーキテクチャ

v1.1エコシステムは、新しいオペレーティングシステムの作成やベンダーAPIの置き換えではなく、確立されたLinuxおよびRaspberry Piテクノロジーを基盤とした階層型製品プラットフォームです。

1. **プラットフォームベース**: NVIDIA Jetson Orin NX 16 GB ホストが Linux と標準サービスを実行します。Raspberry Pi OS ARM64 を搭載した Raspberry Pi CM5 は、現在 HYDRA-UMC-OS がパッケージ化しているベンチ用パイロットプラットフォームです。
2. **プラットフォームと契約**: **HYDRA-UMC-OS**は、Raspberry Pi OS上の再現可能なプロファイル、サービス、診断、アップデートをパッケージ化します。**HYDRA-UMC-SDK**は、バージョン管理された契約、シンクライアント、および適合性フィクスチャを公開します。
3. **リアルタイム実行**: **HYDRA-UMC**ファームウェアは、STM32H757/MCU上の動作制限、ウォッチドッグ、安全停止を管理します。ツール自体およびエンドエフェクターに対する独自のリアルタイム権限は、下位の独立した**URTC**エコシステムに属します。
4. **調整と運用**: サーバーサービス、ジョブディスパッチ、テレメトリ、および構成は、MCUの安全境界をバイパスせずにデバイスを調整します。
5. **オペレーターインターフェース**: Studio、Suite、DSI、Web、デスクトップ、モバイル、およびCLIクライアントは、SDK契約を使用します。
6. **知覚と知能**: ビジョン、Hailo、および認知サービスは、観測やプランを提案しますが、物理的な安全権限は持ちません。
7. **エンジニアリング、産業、データ**: デジタルツイン、HIL/物理演算、OPC-UA/MQTT/MTConnectゲートウェイ、およびデータサービスがシステムを検証・統合します。

実装に関するガイダンスについては、まず**HYDRA-UMC-OS**の公開アーキテクチャおよびサービスドキュメントを参照し、次に**HYDRA-UMC-SDK**の契約と適合性ルールを使用してください。MCUの安全権限は、すべてのフローを通じて保持されます。

\---

## 🛠️ 技術スタックとツール

本エコシステムは、ミッションクリティカルな信頼性のために、最新かつ高性能なスタックを活用しています。

### 💠 組み込みとリアルタイム（実行）

* **マイクロコントローラ**: STM32H757（Cortex-M7 480 MHz + Cortex-M4 240 MHz）、STM32G474（170MHz）、STM32F303。
* **フレームワーク**: FreeRTOS（AMPモード）、CMSIS-DSP、STM32 HAL/LL。
* **プロトコル**: FDCAN（1Mbps/5Mbps）、CAN-OTA、SPI（H757 ↔ Jetson）、I2C、UART。
* **運動学**: S字プロファイル生成、リアルタイム逆運動学（IK）。

### 🧠 エッジAIと知覚（知能）

* **アクセラレータ**: NVIDIA Jetson Orin NX 16 GB（100 TOPS）、Hailo-8（26 TOPS、8カメラビジョン用）。
* **モデル**: YOLOv10（検出）、OpenVLA（アクション）、Whisper（音声）、Llama-3（推論）。
* **ノード間**: Protobuf上のgRPCおよび高速SPI-DMAメタデータ交換。

### 🌐 バックエンドと調整（調整）

* **ランタイム**: Node.js 20+（API）、Rust 1.80+（オーケストレーター）、Go（CLI）。
* **インフラストラクチャ**: Express、Fastify、Socket.io（WebSocket）、gRPC。
* **データベース**: InfluxDB/TimescaleDB（テレメトリ）、Redis（状態）、SQLite。

### 💻 ダッシュボードとユーザーインターフェース（インターフェース）

* **Web**: React 19、Vite、Three.js（3Dビューポート）、Tailwind CSS。
* **ネイティブ**: Python 3.12/PySide6（Suite）、Kotlin（Androidネイティブ）、Flutter 3.x（iOS \& DSI）。

\---

## 📋 システム要件

* **計算ノード**: NVIDIA Jetson Orin NX 16 GB、NVMe/eMMCストレージ。
* **AIハードウェア**: Hailo-8 M.2モジュール（Key M）。
* **フィールドバス**: LAN用ギガビットイーサネット、アクチュエータ用FDCAN（ISO 11898-1:2015）。
* **クライアントOS**: Android 10+、iOS 15+、Windows 10/11（高DPI）、Ubuntu 22.04 LTS。

\---

## 🔒 産業安全とセキュリティ

* **E-STOP層**: ハードワイヤード緊急停止ライン ＋ 優先度の高いCAN緊急フレーム（<1ms）。
* **AIセーフティ**: 人体侵入時にモーターのトルクを自動切断する3Dセーフティゾーン。
* **サイバーセキュリティ**: 安全なノード間トラフィックのためのJWTベースのステートレス認証 ＋ mTLS。
* **整合性**: ツールライフサイクルの監査と状態復元のための不揮発性F-RAM。

\---

## 🔧 ハードウェアハッキング：独自のキャリアボードの構築

ロボットコントローラーボードは、専用コネクターに **NVIDIA Jetson Orin NX 16 GB** モジュールを搭載し、そのリンクのマスターである STM32H757 と SPI で接続します。**Raspberry Pi CM5** のデュアル Hirose DF40 コネクターは固定の公式公開ピン配置（Raspberry Pi の CM5 データシート表 5）であり、ベンチ用パイロットの経路として残ります。互換性のあるサードパーティ製キャリアボードは、リバースエンジニアリングではなく、現実的に実現可能なプロジェクトです。

* **ここから始める**: [`HYDRA-UMC/docs/PINOUT\_CM5\_CARRIER.TXT`](https://github.com/JuanenRac/HYDRA-UMC/blob/main/docs/PINOUT_CM5_CARRIER.TXT) - このボードが実際に使用しているCM5の固定ピン（イーサネット、2つのネイティブUSB3 SuperSpeed PHY、CM5側の冷却ファンヘッダー）とその理由が、公式ピン配置テーブルから機能別に再編成されています。
* **簡単な導入経路**: 標準の**Raspberry Pi 40ピンGPIOヘッダー**（2014年以降変更のない「B+」レイアウトと同じ）が、他のRaspberry Piと同様にこのボードに引き出されているため、既存のRPi HATやGPIOツールを変更なしで使用できます。このボード自体のSTM32リンクですでに使用されている少数の位置については、スキップすべき場所がわかるようにシルク印刷/注記されています。
* **さらに進める**: [`docs/architecture.md`](https://github.com/JuanenRac/HYDRA-UMC/blob/main/docs/architecture.md) は、Jetson Orin NX、STM32H757「キネマティックブレイン」、STM32G474「ロボットコントローラー」がどのように通信するか（H757 をマスターとする SPI リンク、FDCAN1、CM7↔CM4 IPC メールボックス）を説明します。キャリアボードを再設計する際、このプロジェクトのファームウェアとの互換性を保つために維持すべき層です。
* 各ピン配置ドキュメントには、それが**CONFIRMED（確認済み）**（公式データシートの表から直接取得）であるか、**PROPOSED（提案）**（派生キャリアで別の選択肢が可能な、本プロジェクト独自のルーティング選択）であるかが明記されています。信号割り当てを固定として扱う前に、そのステータス行を確認してください。

これはガイド付きチュートリアルではありません（すべてのユースケースに適した唯一の「正しい」キャリアというものはありません）。データシート単体ではなく、既知の正常なピンマップから作業を開始するために経験豊富なハードウェア設計者が必要とする実際の参考資料です。

\---

## 📁 HYDRA-UMC プロジェクトカタログ

エコシステムが初めてですか？ `./starter-kit.sh`（Windowsの場合は `starter-kit.bat`）を実行すると、厳選された13個のコアリポジトリが1つのディレクトリ内にシリーブディレクトリとしてクローンされます。これは、ここにあるすべてのクロスリポジトリスクリプトが前提とする標準レイアウトです。第2引数にマニフェストによって動的に検出されるエコシステムを指定すると、そのエコシステム全体をクローンできます（`hydra-umc`、`urtc`、`armor`、`eh3d`、または `all`。例: `./starter-kit.sh \~/work armor`）。再実行しても安全です。すでにクローンされているものは変更されません。そこから、各エコシステムのアップグレーダー（または6つすべてを対象とする [ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER)）を使用して、バージョンを確認し、他のプロジェクトをビルド/更新できます。

### 🧱 プラットフォーム基盤と契約

|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-OS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OS](https://github.com/JuanenRac/HYDRA-UMC-OS)|0.7.2|CM5 向けの Raspberry Pi OS 上のプラットフォーム層。プロファイル、設定、診断、サービス、アップデートを提供します。新しいディストリビューションではありません。|
|<img src="icons/repos/HYDRA-UMC-SDK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SDK](https://github.com/JuanenRac/HYDRA-UMC-SDK)|0.8.0.2|サービス、UI、CM5アダプター用の共有バージョン付き契約、シンクライアント、適合性フィクスチャ。ベンダーAPIを置き換えるものではありません。|
|<img src="icons/repos/HYDRA-UMC-CONNECTOR-HUB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑CONNECTOR‑HUB](https://github.com/JuanenRac/HYDRA-UMC-CONNECTOR-HUB)|0.2.4|外部マシン向けコネクタのアダプターマニフェストを管理する、宣言型のレジストリと検証ツール。|

### 💠 コア制御とオペレータークライアント

|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC](https://github.com/JuanenRac/HYDRA-UMC)|0.3.7|S字運動学を備えたSTM32H757/G474用コアモーション制御ファームウェア。|
|<img src="icons/repos/HYDRA-UMC-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SERVER](https://github.com/JuanenRac/HYDRA-UMC-SERVER)|0.8.4.0|ロボットオーケストレーション用のヘッドレスNode.js APIおよびWebSocketバックエンド。|
|<img src="icons/repos/HYDRA-UMC-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑STUDIO](https://github.com/JuanenRac/HYDRA-UMC-STUDIO)|0.8.3.2|3Dロボット監視および制御用の高度なReactベースのWebダッシュボード。|
|<img src="icons/repos/HYDRA-UMC-STUDIO-KIT.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑STUDIO‑KIT](https://github.com/JuanenRac/HYDRA-UMC-STUDIO-KIT)|0.0.7|HYDRA-UMC の Web クライアント共通の TypeScript キット：セッション、HTTP クライアント、接続履歴、設定、ツアー。|
|<img src="icons/repos/HYDRA-UMC-SUITE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SUITE](https://github.com/JuanenRac/HYDRA-UMC-SUITE)|0.8.1.5|産業オートメーション向けの高パフォーマンスPython/Qtデスクトップアプリケーション。|
|<img src="icons/repos/HYDRA-UMC-DSI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DSI](https://github.com/JuanenRac/HYDRA-UMC-DSI)|0.4.4|7インチ産業用ディスプレイ（CM5）向けの専用Flutterベースのタッチインターフェース。|
|<img src="icons/repos/HYDRA-UMC-ANDROID-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑ANDROID‑CONTROL](https://github.com/JuanenRac/HYDRA-UMC-ANDROID-CONTROL)|0.8.1.5|リモートロボット管理用の生体認証を備えたネイティブKotlinモバイルアプリ。|
|<img src="icons/repos/HYDRA-UMC-IOS-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑IOS‑CONTROL](https://github.com/JuanenRac/HYDRA-UMC-IOS-CONTROL)|0.4.2|リアルタイムWebSocket同期を備えたiOS/iPadOS用Flutterモバイルアプリ。|
|<img src="icons/repos/HYDRA-UMC-EDITOR-URDF.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑EDITOR‑URDF](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-URDF)|0.2.5|ロボットモデルを検証してカタログにプッシュするためのグラフィカルURDFエディター。|
|<img src="icons/repos/HYDRA-UMC-EDITOR-STL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑EDITOR‑STL](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-STL)|0.2.5|デスクトップSTLモデルエディター - 共有モデルカタログ内の実際のパーツの変換、置換、削除、追加を行います。|
| <img src="icons/repos/HYDRA-UMC-MESHES.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑MESHES](https://github.com/JuanenRac/HYDRA-UMC-MESHES) | 0.1.4 | デスクトップアプリとウェブアプリで共有する 3D メッシュ（STL と GLB）。チェックサム付きのリリースパッケージとして一度だけ公開します。 |

### 👁️ ビジョンAIノード（Hailo-8最適化）

|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-VISION-NODE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VISION‑NODE](https://github.com/JuanenRac/HYDRA-UMC-VISION-NODE)|0.2.7|8つの同時USB 3.0カメラストリーム用高速知覚ノード。|
|<img src="icons/repos/HYDRA-UMC-VISION-STREAMER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VISION‑STREAMER](https://github.com/JuanenRac/HYDRA-UMC-VISION-STREAMER)|0.2.9|産業用ビデオ中継用に最適化されたGStreamer/MediaMTXパイプライン。|
|<img src="icons/repos/HYDRA-UMC-DETECTION-HEF.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DETECTION‑HEF](https://github.com/JuanenRac/HYDRA-UMC-DETECTION-HEF)|0.2.5|SMDおよび部品QA用のハードウェアアクセラレーションYOLOモデルライブラリ。|
|<img src="icons/repos/HYDRA-UMC-SAFETY-ZONES.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SAFETY‑ZONES](https://github.com/JuanenRac/HYDRA-UMC-SAFETY-ZONES)|0.3.0|ロボット作業領域保護のためのリアルタイムAI侵入検知。|
|<img src="icons/repos/HYDRA-UMC-VISUAL-SERVOING-API.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VISUAL‑SERVOING‑API](https://github.com/JuanenRac/HYDRA-UMC-VISUAL-SERVOING-API)|0.2.9|サブミリ精度のポーズ補正のための画像ベースの運動学フィードバック。|

### 🧠 認知AIノード（Jetson Orin NX最適化）

|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-COGNITIVE-NODE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑COGNITIVE‑NODE](https://github.com/JuanenRac/HYDRA-UMC-COGNITIVE-NODE)|0.2.5|論理的ミッションプランニングおよび音声制御用の意味的推論ノード。|
|<img src="icons/repos/HYDRA-UMC-VLA-ENGINE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VLA‑ENGINE](https://github.com/JuanenRac/HYDRA-UMC-VLA-ENGINE)|0.2.8|複雑なタスク実行のためのVision-Language-Actionモデルの実装。|
|<img src="icons/repos/HYDRA-UMC-VOICE-UI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑VOICE‑UI](https://github.com/JuanenRac/HYDRA-UMC-VOICE-UI)|0.2.9|オペレーターの自然言語インタラクションのためのローカルかつプライベートなSTT/TTSパイプライン。|
|<img src="icons/repos/HYDRA-UMC-SEMANTIC-PLANNER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SEMANTIC‑PLANNER](https://github.com/JuanenRac/HYDRA-UMC-SEMANTIC-PLANNER)|0.2.4|コンテキスト認識エラー回復機能を備えたLLMベースのミッションオーケストレーター。|
|<img src="icons/repos/HYDRA-UMC-DOCS-QA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DOCS‑QA](https://github.com/JuanenRac/HYDRA-UMC-DOCS-QA)|0.2.4|技術マニュアルとソースコードでトレーニングされたRAGベースのAIアシスタント。|
|<img src="icons/repos/HYDRA-UMC-LOCAL-TECHNICIAN.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑LOCAL‑TECHNICIAN](https://github.com/JuanenRac/HYDRA-UMC-LOCAL-TECHNICIAN)|0.2.7|ローカルで動作しポリシーで制御される AI 保守技術者。リスクレベルとツールの許可リストを備え、取得した文書がツール呼び出しを起動することはありません。|

### 🐝 オーケストレーションと群制御

|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-ORCHESTRATOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑ORCHESTRATOR](https://github.com/JuanenRac/HYDRA-UMC-ORCHESTRATOR)|0.3.1|マルチロボットの協調と衝突回避のためのフリートマネージャー。|
|<img src="icons/repos/HYDRA-UMC-SWARM-SYNC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SWARM‑SYNC](https://github.com/JuanenRac/HYDRA-UMC-SWARM-SYNC)|0.2.4|ナノ秒単位のロボット同期のためのPTP（Precision Time Protocol）同期。|
|<img src="icons/repos/HYDRA-UMC-PATH-PLANNER-3D.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑PATH‑PLANNER‑3D](https://github.com/JuanenRac/HYDRA-UMC-PATH-PLANNER-3D)|0.1.8|共有ワークスペース内のロボット群のための分散型パスオプティマイザー。|
|<img src="icons/repos/HYDRA-UMC-JOB-DISPATCHER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑JOB‑DISPATCHER](https://github.com/JuanenRac/HYDRA-UMC-JOB-DISPATCHER)|0.3.4|異種ロボットフリート向けの優先度ベースのタスクスケジューラー。|
|<img src="icons/repos/HYDRA-UMC-NODE-HEALING.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑NODE‑HEALING](https://github.com/JuanenRac/HYDRA-UMC-NODE-HEALING)|0.2.9|透明性の高いミッションフェイルオーバーを備えた高可用性モニター。|

### 🎮 デジタルツインとシミュレーション

|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-TWIN.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑TWIN](https://github.com/JuanenRac/HYDRA-UMC-TWIN)|0.2.3|リスクのないロボットテストのための高忠実度物理シミュレーションエンジン。|
|<img src="icons/repos/HYDRA-UMC-PHYSICS-REPLICA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑PHYSICS‑REPLICA](https://github.com/JuanenRac/HYDRA-UMC-PHYSICS-REPLICA)|0.1.8|URDFチェーンの実世界物理シミュレーション（MuJoCo/PhysX）。|
|<img src="icons/repos/HYDRA-UMC-HIL-BRIDGE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑HIL‑BRIDGE](https://github.com/JuanenRac/HYDRA-UMC-HIL-BRIDGE)|0.2.1|実コマンドと仮想コマンドの同期のためのHardware-in-the-Loopインターフェース。|
|<img src="icons/repos/HYDRA-UMC-SYNTHETIC-DATA-GEN.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑SYNTHETIC‑DATA‑GEN](https://github.com/JuanenRac/HYDRA-UMC-SYNTHETIC-DATA-GEN)|0.1.9|ビジョンノード向けトレーニングデータセットの手続き型ジェネレーター。|

### 📊 データとアナリティクス

|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-DATALAKE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DATALAKE](https://github.com/JuanenRac/HYDRA-UMC-DATALAKE)|0.3.0|大規模な産業用ロボットデータのためのビッグデータストレージ。|
|<img src="icons/repos/HYDRA-UMC-TELEMETRY-COLLECTOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑TELEMETRY‑COLLECTOR](https://github.com/JuanenRac/HYDRA-UMC-TELEMETRY-COLLECTOR)|0.2.6|CAN、WebSocket、システムログ用の高スループットインジェスター。|
|<img src="icons/repos/HYDRA-UMC-ANOMALY-DETECTOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑ANOMALY‑DETECTOR](https://github.com/JuanenRac/HYDRA-UMC-ANOMALY-DETECTOR)|0.2.9|モーター振動シグネチャに基づく予知保全エンジン。|
|<img src="icons/repos/HYDRA-UMC-PRODUCTION-REPORTS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑PRODUCTION‑REPORTS](https://github.com/JuanenRac/HYDRA-UMC-PRODUCTION-REPORTS)|0.2.6|産業プラント管理向けの自動OEEおよびKPI生成。|

### 🏭 産業用ゲートウェイ

|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-GATEWAY-INDUSTRIAL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑GATEWAY‑INDUSTRIAL](https://github.com/JuanenRac/HYDRA-UMC-GATEWAY-INDUSTRIAL)|0.2.5|ファクトリー標準（OPC-UA/MQTT）のためのインダストリー4.0相互運用性ブリッジ。|
|<img src="icons/repos/HYDRA-UMC-OPCUA-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OPCUA‑SERVER](https://github.com/JuanenRac/HYDRA-UMC-OPCUA-SERVER)|0.3.3|HydraStateロボットオブジェクトの標準OPC-UAノードへのマッピング。|
|<img src="icons/repos/HYDRA-UMC-MQTT-BROKER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑MQTT‑BROKER](https://github.com/JuanenRac/HYDRA-UMC-MQTT-BROKER)|0.2.6|IoT統合および外部ダッシュボード向けのテレメトリブリッジ。|
|<img src="icons/repos/HYDRA-UMC-MTCONNECT-ADAPTER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑MTCONNECT‑ADAPTER](https://github.com/JuanenRac/HYDRA-UMC-MTCONNECT-ADAPTER)|0.2.8|工作機械およびロボットの健康状態監視用の標準化されたインターフェース。|

### 🌉 外部自動化ブリッジ

|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-ROS2.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑ROS2](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-ROS2)|0.2.3|双方向ROS 2協調境界：監視用トピック、検査用サービス、セルジョブ用のキャンセル可能なアクション。|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-OPENPNP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑OPENPNP](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-OPENPNP)|0.3.1|OpenPnPおよびロボット支援によるローディング/アンローディングのための追跡可能なPCBハンドオフコーディネーター。|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-PRINTER3D.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑PRINTER3D](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-PRINTER3D)|0.2.9|ネイティブ3Dプリンターソフトウェア周辺の安全なブリッジ。最初のアダプターはファームウェアを置き換えることなくMoonrakerの準備状態を検証します。|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-CNC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑CNC](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-CNC)|0.3.3|CNCセル補助コーディネーター。コントローラーの軌道とマシンの安全性はネイティブのまま維持されます。|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-LASER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑LASER](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-LASER)|0.3.0|レーザーインターロックのアーム、発火、バイパスができないレーザーセル補助コーディネーター。|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-DROIDS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑DROIDS](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-DROIDS)|0.2.3|脚式ロボットやヒューマノイド向けの連携境界。歩行・ピック・プレースの名前付きアクションを、共通の安全契約で制御します。|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-AMR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑AMR](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-AMR)|0.2.5|AGV/AMR 群向けの連携境界。座標系の変換と指示用語を提供し、経路計画は AMR 自身のナビゲーションに任せます。|
|<img src="icons/repos/HYDRA-UMC-BRIDGE-UAV.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑BRIDGE‑UAV](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-UAV)|0.2.6|カメラ搭載UAV用の協調境界：飛行リクエスト語彙と決定論的ハートビート/リンク喪失フェイルセーフウォッチドッグ。|

### 🛠️ 補完ツール

|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/HYDRA-UMC-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑WATCH](https://github.com/JuanenRac/HYDRA-UMC-WATCH)|0.3.9|触覚による安全性アラートを備えたウェアラブル緊急ダッシュボード。|
|<img src="icons/repos/HYDRA-UMC-TOOL-CLI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑TOOL‑CLI](https://github.com/JuanenRac/HYDRA-UMC-TOOL-CLI)|0.2.5|フリートの自動化、フラッシング、DevOpsのためのコマンドラインインターフェース。|
|<img src="icons/repos/HYDRA-UMC-DASHBOARD-AI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DASHBOARD‑AI](https://github.com/JuanenRac/HYDRA-UMC-DASHBOARD-AI)|0.2.9|自然言語による洞察を提供するWebダッシュボード用AI拡張。|
|<img src="icons/repos/HYDRA-UMC-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER)|0.6.3|すべてのエコシステムプロジェクトを検出し、インストールし、手動で更新するためのクロスプラットフォームGUI/CLIツール。|
|<img src="icons/repos/HYDRA-UMC-OS-REBUILDER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OS‑REBUILDER](https://github.com/JuanenRac/HYDRA-UMC-OS-REBUILDER)|0.4.2|Windows と Linux 用のデスクトップツール。エコシステムの最新バージョンと初回起動の設定を含む、書き込み可能な CM5 イメージを作成します。|
|<img src="icons/repos/HYDRA-UMC-OPS-AGENT.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑OPS‑AGENT](https://github.com/JuanenRac/HYDRA-UMC-OPS-AGENT)|0.2.8|保守インシデントのコーディネーター。無害化した状態スナップショットを収集して AI プロバイダーに診断を依頼し、パッチは決して適用しません。|
|<img src="icons/repos/HYDRA-UMC-DEVELOPER-NODE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DEVELOPER‑NODE](https://github.com/JuanenRac/HYDRA-UMC-DEVELOPER-NODE)|0.0.9|開発ノード：インシデントの証拠を検証し、承認された再現ケースを実行し、リビジョンごとのチェックアウトをキャッシュします。|
|<img src="icons/repos/HYDRA-UMC-DEV-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DEV‑SERVER](https://github.com/JuanenRac/HYDRA-UMC-DEV-SERVER)|0.3.1|再現可能な開発ホスト。ポリシーで制御される設定とマニフェストの目録を備え、隔離されたタスク実行環境へ発展します。既定ではデプロイ権限はありません。|
|<img src="icons/repos/HYDRA-UMC-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[HYDRA‑UMC‑DOCS](https://github.com/JuanenRac/HYDRA-UMC-DOCS)|0.2.0|エコシステムのアーキテクチャ、インターフェース、セキュリティ基準、機能マトリクス、自動生成されるプロジェクトカタログと、比較ツール。|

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

\*\*URTC（Universal Robot Tool Controller）\*\*は、HYDRA-UMCのサブシステムフォルダではなく、独自の製品です。ロボットのエンドエフェクター用のリアルタイムファームウェアおよびデスクトップ/Webツールのファミリーであり、独自に開発、バージョン管理、保守が行われます。URTCを搭載したツールチェンジャーはFDCANを介してHYDRA-UMCのセルコントローラーと協調しますが、ツールのリアルタイム動作、ウォッチドッグ、安全状態はURTC独自の権限です。セルコントローラーがこれらをバイパスすることはできず、URTCは開発、フラッシュ、診断のためにHYDRA-UMCに依存しません。

**アップデーター：** [URTC-UPDATER](https://github.com/JuanenRac/URTC-UPDATER) がこのエコシステムのリポジトリを検出・インストール・更新します。[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) は6つすべてに対して同じことを行います。

<!-- progress:urtc -->
`\[███████████▍░░░░░░░░] 57%` — 実際のデータから算出しています。11 件のリポジトリがそれぞれ自分のマニフェストで宣言している成熟度と検証の根拠に加えて、公開済みのリリース、テスト、成功しているCI、8 言語のドキュメントが元です。100% は、完全に統合され実機で動作するエコシステムを指します。
<!-- /progress:urtc -->

<!-- status:urtc -->
### 🚦 エコシステムの状態

エコシステム全体について実際のデータから算出しており、手作業では書いていません。リポジトリの 90 % 以上で緑、60 % 以上で黄、30 % 以上でオレンジになります。

| 分野 | 状態 | 進捗 | 備考 |
| --- | :---: | --- | --- |
| ソフトウェア | 🟡 | `████████▎░ 82%` | 11 件中 9 件のリポジトリが、各自のマニフェストで宣言した成熟度で少なくとも「機能する」段階です。 |
| テスト | 🟢 | `██████████ 100%` | 11 件中 11 件のリポジトリに自動テストがあります。 |
| 継続的インテグレーション | 🟢 | `██████████ 100%` | 11 件中 11 件のリポジトリで、メインブランチの直近の CI 実行が成功しています。 |
| 公開リリース | 🟢 | `██████████ 100%` | 11 件中 11 件のリポジトリが、少なくとも 1 つのリリースを公開しています。 |
| ドキュメント | 🟢 | `██████████ 100%` | 11 件中 11 件のリポジトリに、8 言語すべての README があります。 |
| シミュレーション | 🟢 | `██████████ 100%` | 11 件中 11 件のリポジトリが、少なくともシミュレーターで検証されています。 |
| 実機 | 🔴 | `░░░░░░░░░░ 0%` | ハードウェアに依存する 9 件のうち 0 件が、ベンチまたは現場で検証されています。残りは実機で動かしたことがありません。 |
| 本番運用 | 🔴 | `▉░░░░░░░░░ 9%` | 11 件中 1 件のリポジトリが、確立済みまたは本番運用の段階です。 |
<!-- /status:urtc -->

## 🏗️ URTCの仕組み

1. **ツールファームウェア**: URTC独自のSTM32ファームウェアは、25種類以上の特殊ツールプロファイル（グリッパー、ディスペンサー、プローブ、スピンドルなど）のそれぞれを、独自のタイミング、制限、障害動作で実行します。
2. **フィールドアップデート**: CAN-OTAは、ツールが既に使用しているのと同じCANバス経由で新しいファームウェアイメージをプッシュします。ツールのファームウェア自体が機能していなくても依存しないフォールバックとして、フルチップSWD/JTAGパス（URTC-FLASHER）を備えています。
3. **ライブ診断**: URTC-TESTERは、完全な工房のセットアップを必要とせず、宣言されたプロファイルに対してツールのリアルタイムCAN動作を検証します。URTC-WEB-STUDIOは、インストール不要で、Web Serialを介したブラウザタブから同様の処理を行います。
4. **ストレージとライフサイクル**: URTC-SMART-RACKはジョブ間にツールを保持し、ハンドオフ前に1つを予熱し、ツールタイプごとではなく物理ツールごとにライフサイクル監査証跡（サイクル、障害、最後の校正）を維持します。
5. **アクティブQA**: URTC-VISION-TOOL自体がツールです。外部カメラを他のツールにボルト留めしたものではなく、プロセス内品質検査用の独自サーマルカメラおよびRGBカメラを備えたツールヘッドです。
6. **共有ベース**: **URTC-COMMON**は、生成されたコードと適合性ベクトルを持つデータとしてのツールヘッドのCANプロトコルを保持します。**URTC-DOCS**は、アーキテクチャ、セキュリティベースライン、能力マトリックスを保持します。 **URTC-DEVTOOLS**は、ファミリー全体が共有するリポジトリツールを 1 つのバージョン管理されたセットとして保持します。

## 🛠️ 技術スタック

* **ファームウェア**: STM32、FDCAN（セルコントローラーと共有バス）、CAN-OTA、SWD/JTAGフォールバック。
* **デスクトップツール**: フラッシングおよび診断用のクロスプラットフォームGUIクライアント（URTC-FLASHER、URTC-TESTER）。
* **ブラウザツール**: インストール不要のハードウェアテスト用Web Serial API（URTC-WEB-STUDIO）。
* **ライフサイクルデータ**: HYDRA-UMC独自のFRAM整合性アプローチと共有される、ツールごとの不揮発性監査証跡。

## 🔒 安全性

各ツールプロファイルには、セルコントローラー自身のE-STOP層とは独立して、独自のウォッチドッグと障害動作が備わっています。タイミング予算やCANハートビートを失ったツールは、外部コマンドを待つのではなく、自律的に宣言された安全状態に移行します。URTC-SMART-RACKの予熱は、そのプロファイルが宣言するツールごとの熱的制限によって制限され、ツールがサービスにまだ適しているかどうかを工房が決定するために使用するのと同じライフサイクル証跡で監査されます。

## 📁 URTC プロジェクトカタログ

|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/URTC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC](https://github.com/JuanenRac/URTC)|0.5.7|専用ツールヘッド向けの Universal Robot Tool Controller ファームウェア。|
|<img src="icons/repos/URTC-FLASHER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑FLASHER](https://github.com/JuanenRac/URTC-FLASHER)|0.6.8|CAN-OTAおよびフルチップSWD/JTAGファームウェアアップデート用GUIツール。|
|<img src="icons/repos/URTC-TESTER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑TESTER](https://github.com/JuanenRac/URTC-TESTER)|0.6.7|CAN経由でのURTCツールプロファイルのリアルタイム検証用診断ツール。|
|<img src="icons/repos/URTC-WEB-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑WEB‑STUDIO](https://github.com/JuanenRac/URTC-WEB-STUDIO)|0.6.0|即時のハードウェアテストと分析のためのブラウザベースのWeb Serialツール。|
|<img src="icons/repos/URTC-SMART-RACK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑SMART‑RACK](https://github.com/JuanenRac/URTC-SMART-RACK)|0.3.3|自動予熱とライフサイクル監査を備えたインテリジェントなツールストレージ。|
|<img src="icons/repos/URTC-VISION-TOOL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑VISION‑TOOL](https://github.com/JuanenRac/URTC-VISION-TOOL)|0.2.7|アクティブQA用にサーマルカメラとRGBカメラが統合されたツールヘッド。|
|<img src="icons/repos/URTC-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑UPDATER](https://github.com/JuanenRac/URTC-UPDATER)|0.4.0|マニフェストからマシン上のURTCリポジトリを検出し、インストールし、更新します。|
|<img src="icons/repos/URTC-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑DOCS](https://github.com/JuanenRac/URTC-DOCS)|0.2.5|URTC のアーキテクチャ、インターフェース、セキュリティ基準、機能マトリクス、CAN プロトコルのメモ、自動生成されるプロジェクトカタログ。|
|<img src="icons/repos/URTC-COMMON.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑COMMON](https://github.com/JuanenRac/URTC-COMMON)|0.3.9|ツールヘッドの CAN プロトコルをデータとして提供。仕様、生成された C・TypeScript・Python コード、適合ベクター、トランスポートを含みます。|
|<img src="icons/repos/URTC-GATEWAY.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑GATEWAY](https://github.com/JuanenRac/URTC-GATEWAY)|0.1.6|URTC の CAN バスの前に置くゲートウェイ：許可する識別子のリスト、レート制限、セッション鍵。|
|<img src="icons/repos/URTC-DEVTOOLS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[URTC‑DEVTOOLS](https://github.com/JuanenRac/URTC-DEVTOOLS)|0.1.2|URTC ファミリーが共有するリポジトリツールを 1 つのバージョン管理されたセットにまとめたもの。各リポジトリにロックファイルを置きます。|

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

**A.R.M.O.R. (Autonomous Radar \& Multimodal Observation Range)** は、HYDRA-UMCやURTCとは、作者が同じであることとエンジニアリングの規約（バージョン管理されたマニフェスト、共有メッセージ契約、8言語対応インターフェース）が共通している点を除き、関係のない独立した公開型の境界セキュリティおよびホームオートメーションエコシステムです。そのフィールドノードは敷地の境界とソーラー/電気設備を監視し、中央サーバーとクライアントにより、オペレーターはそれらの報告を確認して対応することができます。以下のバージョンおよび成熟度の注記は、HYDRA-UMCのダッシュボードですでに使用されているのと同じ誠実さの規約に従い、各リポジトリ独自のマニフェストと能力マトリックスから直接取得されています。

**アップデーター：** [ARMOR-UPDATER](https://github.com/JuanenRac/ARMOR-UPDATER) がこのエコシステムのリポジトリを検出・インストール・更新します。[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) は6つすべてに対して同じことを行います。

<!-- progress:armor -->
`\[█████████████▊░░░░░░] 69%` — 実際のデータから算出しています。21 件のリポジトリがそれぞれ自分のマニフェストで宣言している成熟度と検証の根拠に加えて、公開済みのリリース、テスト、成功しているCI、8 言語のドキュメントが元です。100% は、完全に統合され実機で動作するエコシステムを指します。
<!-- /progress:armor -->

<!-- status:armor -->
### 🚦 エコシステムの状態

エコシステム全体について実際のデータから算出しており、手作業では書いていません。リポジトリの 90 % 以上で緑、60 % 以上で黄、30 % 以上でオレンジになります。

| 分野 | 状態 | 進捗 | 備考 |
| --- | :---: | --- | --- |
| ソフトウェア | 🟢 | `█████████░ 90%` | 21 件中 19 件のリポジトリが、各自のマニフェストで宣言した成熟度で少なくとも「機能する」段階です。 |
| テスト | 🟢 | `██████████ 100%` | 21 件中 21 件のリポジトリに自動テストがあります。 |
| 継続的インテグレーション | 🟢 | `██████████ 100%` | 21 件中 21 件のリポジトリで、メインブランチの直近の CI 実行が成功しています。 |
| 公開リリース | 🟢 | `██████████ 100%` | 21 件中 21 件のリポジトリが、少なくとも 1 つのリリースを公開しています。 |
| ドキュメント | 🟢 | `██████████ 100%` | 21 件中 21 件のリポジトリに、8 言語すべての README があります。 |
| シミュレーション | 🟢 | `██████████ 100%` | 21 件中 21 件のリポジトリが、少なくともシミュレーターで検証されています。 |
| 実機 | 🟠 | `███▌░░░░░░ 35%` | ハードウェアに依存する 17 件のうち 6 件が、ベンチまたは現場で検証されています。残りは実機で動かしたことがありません。 |
| 本番運用 | 🟠 | `█████▊░░░░ 57%` | 21 件中 12 件のリポジトリが、確立済みまたは本番運用の段階です。 |
<!-- /status:armor -->

## 🏗️ A.R.M.O.R. の構築方法

1. **共有契約**: **ARMOR-COMMON**は、JSON Schema、Pythonバリデーター、および他のすべてのリポジトリが再定義することなく消費する生成済みのTypeScript/Kotlin型など、メッセージの意味を所有します。
2. **フィールドノード**: レーダー/プレゼンス検知用ESP32-S3ファームウェア（**ARMOR-NODE-RADAR**）、ソーラーインバーターおよびバッテリー監視（**ARMOR-NODE-SOLAR**）、スイッチング付き電力計測（**ARMOR-NODE-ELECTRICAL**）、および家の警報パネル（**ARMOR-NODE-ALARM**）。Pythonエージェント（**ARMOR-NETWORK**）は、すでに接続されているマシンから家のローカルネットワークとインターネットの到達性を監視します。
3. **中央コーディネーター**: **ARMOR-SERVER**は、状態、ユーザー、アラーム、自動化、カメラのエビデンスを保持します。**ARMOR-SERVER-AI**および**ARMOR-VOICE-AI**は、説明可能な視覚ポリシーと、自律的に動作を行わないオフラインの音声インテントを追加します。
4. **オペレータークライアント**: **ARMOR-STUDIO**（Web）および **ARMOR-ANDROID-CONTROL**（モバイル）、**ARMOR-IOS-CONTROL**（iPhone）、最小構成のウォッチ **ARMOR-WATCH** は中央サーバーのクライアントであり、フィールドネットワークと直接通信することはありません。**ARMOR-NODE-HMI**は壁面のタッチパネル（Guition JC1060P470C (ESP32-P4)）であり、状態の表示、武装、武装解除、確認を行い、音声アシスタントが常駐する場所となります。**ARMOR-NODE-SOLAR-HMI** は、サーバーが把握しているバッテリーとインバーターを表示するための 2 台目の壁面画面（7 インチの ESP32-P4 ボード）です。実機の基板で動作し、サーバーから読み取ります。
5. **デプロイとテスト**: **ARMOR-DEVOPS**はサービスグラフ全体をデプロイします。**ARMOR-SIMULATOR**は実際のハードウェアなしでシナリオや再現可能な障害をリプレイします。**ARMOR-HARDWARE**は筐体設計とベンチ受け入れマトリックスを担います。
6. **エコシステム運用**: **ARMOR-UPDATER**は、HYDRA-UMC-UPDATERと同じ検証によるアトミック設計により、マシン上のすべてのA.R.M.O.R.リポジトリを検出し、インストールし、更新します。**ARMOR-DOCS**は正規のアーキテクチャドキュメントおよび能力マトリックスです。**ARMOR-STUDIO**は、エコシステムのリリースキーで署名されたパッケージから中央マシンのサービスを更新することもでき、インストール前に各署名を検証します。

## 🔒 誠実さと安全性

A.R.M.O.R.は、HYDRA-UMCのダッシュボードですでに適用されているのと同じルールに従っています。主張は検証された場合にのみ現実となり、各リポジトリは、実機ハードウェア上で何が実行され、何がまだ実行されていないかを率直に示しています。現在、このエコシステムのどのコンポーネントも主電源や物理的アクセスを制御していません。フィールドノードは観察して報告を行い、将来のスイッチング機能は、有効化される前に設計およびレビューされます。

## 📁 A.R.M.O.R. プロジェクトカタログ

### 🧱 プラットフォーム基盤と契約
|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/ARMOR-COMMON.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑COMMON](https://github.com/JuanenRac/ARMOR-COMMON)|0.8.3.1|メッセージ契約、バリデーター、適合性ベクトル、生成済み型、OpenAPI、共有ランチャー。|
|<img src="icons/repos/ARMOR-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑DOCS](https://github.com/JuanenRac/ARMOR-DOCS)|0.8.3.3|正規のドキュメントおよび能力マトリックス。|
|<img src="icons/repos/ARMOR-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑UPDATER](https://github.com/JuanenRac/ARMOR-UPDATER)|0.3.0|エコシステム自身のリポジトリを検出、インストール、更新します（検証によるアトミック、GITHUB\_TOKEN不要）。|
|<img src="icons/repos/ARMOR-DEVOPS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑DEVOPS](https://github.com/JuanenRac/ARMOR-DEVOPS)|0.8.0.6|Compose 構成、テストベンチ用インストーラー、バックアップと復元、TLS プロファイル、専用 MQTT ブローカー、監視・音声サービス、管理エージェント。|
|<img src="icons/repos/ARMOR-SIMULATOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑SIMULATOR](https://github.com/JuanenRac/ARMOR-SIMULATOR)|0.4.3|シナリオと再現可能な障害。|

### 📡 フィールドノード
|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/ARMOR-NODE-RADAR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑RADAR](https://github.com/JuanenRac/ARMOR-NODE-RADAR)|0.8.2.3|ESP32-S3 フィールドノードのファームウェア。LD2450、LD2461 および人感センサーのデコーダー、GitHub からの更新、ライブマップを備えます。|
|<img src="icons/repos/ARMOR-NODE-SOLAR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑SOLAR](https://github.com/JuanenRac/ARMOR-NODE-SOLAR)|0.8.1.7|ソーラーゲートウェイノード。ESP32-S3 ファームウェア、パネル、Voltronic / MPP Solar インバーターと Pylontech・ANT-BMS バッテリーのプロトコル。|
|<img src="icons/repos/ARMOR-NODE-ELECTRICAL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑ELECTRICAL](https://github.com/JuanenRac/ARMOR-NODE-ELECTRICAL)|0.6.9|電気ノード。シリアル回線上の PZEM メーターを扱うファームウェア、Web パネル、MQTT、メーターのフレーム、開閉操作のルール。|
|<img src="icons/repos/ARMOR-NODE-ALARM.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑ALARM](https://github.com/JuanenRac/ARMOR-NODE-ALARM)|0.6.8|警報ノードとパネル。有線ゾーン、サイレン、Zigbee デバイス、セット・遅延・警報・PIN のルールを備え、サーバーがなくても監視を続けます。|
|<img src="icons/repos/ARMOR-NODE-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑HMI](https://github.com/JuanenRac/ARMOR-NODE-HMI)|0.6.3|Guition JC1060P470C (ESP32-P4) 用のタッチパネル。壁面画面でのシステム状態表示、警戒の設定・解除・確認応答、プッシュトゥトークの音声。|
|<img src="icons/repos/ARMOR-NODE-SOLAR-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NODE‑SOLAR‑HMI](https://github.com/JuanenRac/ARMOR-NODE-SOLAR-HMI)|0.3.6|ソーラータッチ画面。ESP32-P4 搭載の 7 インチ壁面画面にバッテリーとインバーターを表示します。実機の基板で動作し、ネットワーク更新と音声にも対応します。|
|<img src="icons/repos/ARMOR-HARDWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑HARDWARE](https://github.com/JuanenRac/ARMOR-HARDWARE)|0.3.3|筐体設計（レーダーコーナーエンクロージャー。ソーラー、電気、アラームノード用のチェックボックス付き）およびベンチ受け入れマトリックス。|

### 🧠 中核サービス
|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/ARMOR-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑SERVER](https://github.com/JuanenRac/ARMOR-SERVER)|0.8.4.7|中央サーバー。永続化された状態、ユーザー、イベント、警報、機器、自動化、カメラ、署名付きノード更新、通知、リモートアクセス。|
|<img src="icons/repos/ARMOR-SERVER-AI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑SERVER‑AI](https://github.com/JuanenRac/ARMOR-SERVER-AI)|0.3.9|モーション監視サービス、ビジュアルプロファイル選択、説明可能な融合ポリシー、エンジンレジストリ。|
|<img src="icons/repos/ARMOR-VISION.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑VISION](https://github.com/JuanenRac/ARMOR-VISION)|0.2.2|カメラゾーン、マスク、検出ルール（うろつき、1訪問につき1イベント）。検出器モデルはまだありません。|
|<img src="icons/repos/ARMOR-VOICE-AI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑VOICE‑AI](https://github.com/JuanenRac/ARMOR-VOICE-AI)|0.4.3|オフライン音声サービス：8言語の15コマンド、壁面パネルの音声ターン、署名付きトークンで確認された武装および武装解除。|
|<img src="icons/repos/ARMOR-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑NETWORK](https://github.com/JuanenRac/ARMOR-NETWORK)|0.2.2|ローカルネットワークの監視。ネットワーク上の機器、インターネットの状態、変化を把握しますが、観測のみを行います。|

### 💠 オペレータークライアント
|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/ARMOR-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO)|0.8.4.8|運用コンソール。警報、機器、自動化、履歴、PTZ、レーダーマップ、太陽光・電気メニュー、ノード更新、2D/3D デザイナー。|
|<img src="icons/repos/ARMOR-ANDROID-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑ANDROID‑CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL)|0.8.2.1|Android 用のオペレータークライアント。警戒の設定・解除、警報、機器、ライブレーダー、太陽光、履歴、通知、音声アシスタント、ノード設定。|
|<img src="icons/repos/ARMOR-IOS-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑IOS‑CONTROL](https://github.com/JuanenRac/ARMOR-IOS-CONTROL)|0.1.6|iPhone 用オペレータークライアント：状態、武装、アラーム、アラームパネル、カメラ、アシスタント。8 言語対応。|
|<img src="icons/repos/ARMOR-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ARMOR‑WATCH](https://github.com/JuanenRac/ARMOR-WATCH)|0.0.7|最小構成のウォッチクライアント：スマートフォンが送るアラーム通知を表示し、1タップでアラームを確認。ウォッチにセッションや鍵は置きません。|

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

**EH3D Fabrication Suite** は、プリント基板（PCB）の迅速な試作、CAMツールパスの準備、コンピュータビジョン検査、ピック＆プレース（PnP）管理、およびマルチマシーンCNC/レーザー制御に特化した、専用のマルチリポジトリソフトウェアエコシステムです。**HYDRA-UMC**ハードウェアノード（STM32H7 + Jetson Orin NX + Hailo NPU）とのネイティブな相互運用性を提供し、産業用フライスシステム（ESP32-S3 RS-232ゲートウェイ経由のBungard CCD）、CNCルーター（JuanenCNC）、ダイオードレーザー彫刻機（JuanenLaser）を含む工房の機械群と連携します。

**アップデーター：** [EH3D-UPDATER](https://github.com/JuanenRac/EH3D-UPDATER) がこのエコシステムのリポジトリを検出・インストール・更新します。[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) は6つすべてに対して同じことを行います。

<!-- progress:eh3d -->
`\[██████████░░░░░░░░░░] 50%` — 実際のデータから算出しています。43 件のリポジトリがそれぞれ自分のマニフェストで宣言している成熟度と検証の根拠に加えて、公開済みのリリース、テスト、成功しているCI、8 言語のドキュメントが元です。100% は、完全に統合され実機で動作するエコシステムを指します。
<!-- /progress:eh3d -->

<!-- status:eh3d -->
### 🚦 エコシステムの状態

エコシステム全体について実際のデータから算出しており、手作業では書いていません。リポジトリの 90 % 以上で緑、60 % 以上で黄、30 % 以上でオレンジになります。

| 分野 | 状態 | 進捗 | 備考 |
| --- | :---: | --- | --- |
| ソフトウェア | 🟠 | `█████▎░░░░ 53%` | 43 件中 23 件のリポジトリが、各自のマニフェストで宣言した成熟度で少なくとも「機能する」段階です。 |
| テスト | 🟢 | `█████████▏ 91%` | 43 件中 39 件のリポジトリに自動テストがあります。 |
| 継続的インテグレーション | 🟢 | `██████████ 100%` | 43 件中 43 件のリポジトリで、メインブランチの直近の CI 実行が成功しています。 |
| 公開リリース | 🟢 | `██████████ 100%` | 43 件中 43 件のリポジトリが、少なくとも 1 つのリリースを公開しています。 |
| ドキュメント | 🟢 | `██████████ 100%` | 43 件中 43 件のリポジトリに、8 言語すべての README があります。 |
| シミュレーション | 🟡 | `███████▉░░ 79%` | 43 件中 34 件のリポジトリが、少なくともシミュレーターで検証されています。 |
| 実機 | 🔴 | `░░░░░░░░░░ 0%` | ハードウェアに依存する 17 件のうち 0 件が、ベンチまたは現場で検証されています。残りは実機で動かしたことがありません。 |
| 本番運用 | 🔴 | `░░░░░░░░░░ 0%` | 43 件中 0 件のリポジトリが、確立済みまたは本番運用の段階です。 |
<!-- /status:eh3d -->

## 🏗️ EH3D Fabrication Suite の仕組み

1. **中央管理**: **EH3D-SUITE-LAUNCHER** マニフェストからスイートのプログラムを見つけて起動し、統一プロジェクト ファイル `.eh3dproj` を管理します。ネットワーク上の機械（HYDRA-UMC と ESP32 ゲートウェイ）の検出と更新の取りまとめは計画中です。
2. **CAM処理パイプライン**: 特化したCAD/CAMツールが個々の製造ステージを処理します：

   * **EH3D-ISOCAM**: Gerber レイヤーの銅箔の絶縁を、正確なオフセットと複数パスで行います。銅箔の除去と Voronoi 方式は計画中です。
   * **EH3D-DRILLPRO**: Excellon/NCドリル処理、ドリルビットテーブル、ディープホール掘削サイクル。
   * **EH3D-ROUTEPRO**: 基板外形フライス加工、タブ作成、ランプエントリー戦略。
   * **EH3D-BUNGARD-GUI**: Bungard CCD マシン向けのモダンなインターフェース：ランチャーと、作業の平面図・アイソメ図を表示するビューア。
   * **EH3D-PHOENIX-LASER**: レーザー切断用のラスターディザリングアルゴリズムとベクトル出力変調。
   * **EH3D-STENCILCAM**: SMDはんだペーストステンシル生成のためのペーストマスク処理。
3. **実行とリアルタイム制御**: **EH3D-PHOENIX-CNC**は 1 つのウィンドウから機械を動かし（ジョグ、ゼロ設定、Gコード実行、経路表示。現在は模擬マシン上）、マシン制御プログラムの基盤となります。マシンのノードを通じて穴あけ・ルーティングのジョブを計画・実行する**EH3D-SERVER**、地形Zプロービング用の**EH3D-AUTOLEVEL**、手動ゼロ設定（G54/G55）やジョギング用の**EH3D-NODE-HMI-GUI**と統合されています。
4. **エッジAIと検査**: **EH3D-VISION-STUDIO**は、HYDRA-UMCのHailo NPUを活用して、リアルタイムのカメラアライメント、自動位置合わせマーク（フィデューシャル）検出、およびツール摩耗検査を実行します。
5. **アセンブリと補助データ**: **EH3D-PHOENIX-PNP**はセントロイドのピック＆プレース座標とフィーダーを管理し、**EH3D-TOOL-MANAGER**はすべてのCAMモジュール間で統一されたツール crib データベースを維持します。**EH3D-NODE-PNP-FEEDER**は機械のテープフィーダーを駆動し、**EH3D-NODE-PNP-HEAD**はヘッドのノズル、真空、Z軸を制御します（どちらも骨組み段階で、シミュレーターでのみ試験済み）。
6. **3Dプリント**: **EH3D-PHOENIX-3DP**は3Dプリントを準備します。STL・OBJ・3MFモデルを読み込み、危険な温度を拒否する制限付きでG-codeにスライスし、MoonrakerやOctoPrintのプリンターへ、または**EH3D-SERVER**経由でジョブを送ります。現時点ではシミュレーターでのみ試験済みです。

## 📁 EH3D Fabrication Suite プロジェクトカタログ

### 💠 中核制御とオペレーター向けクライアント
|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-SUITE-LAUNCHER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑SUITE‑LAUNCHER](https://github.com/JuanenRac/EH3D-SUITE-LAUNCHER)|0.1.6|マニフェストからスイートのプログラムを見つけて起動し、最近のプロジェクトと、ファイルの SHA-256 付きプロジェクト ファイル（.eh3dproj）を保持します。ウィンドウとネットワーク上の機械の検出は計画中です。|
|<img src="icons/repos/EH3D-COMMON.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑COMMON](https://github.com/JuanenRac/EH3D-COMMON)|0.5.4|共有データモデル：整合性チェック付きの .eh3dproj プロジェクトコンテナ、マシンテレメトリの型、そして各 ESP32 ノードがコピーして使うファームウェアベース。|
|<img src="icons/repos/EH3D-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DOCS](https://github.com/JuanenRac/EH3D-DOCS)|0.2.1|エコシステムのドキュメント、組立ガイド、ゲートウェイの技術仕様、統合マニュアル。|
|<img src="icons/repos/EH3D-SPEC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑SPEC](https://github.com/JuanenRac/EH3D-SPEC)|1.1.0|プロジェクトファイル `.eh3d` の仕様 1.0：プロジェクト全体を 1 つのファイルにまとめ、プログラムごとにブランチを持ちます。JSON Schema、適合性テストベクター、バリデーターが付属します。|
|<img src="icons/repos/EH3D-CORE-LIBS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑CORE‑LIBS](https://github.com/JuanenRac/EH3D-CORE-LIBS)|0.2.3|Gerber RS-274X、Excellon ドリルファイル、G コード（GRBL・Marlin・PlanetCNC 方言）を読む Rust 製リーダー。破損したファイルにも耐えます。|
|<img src="icons/repos/EH3D-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑UPDATER](https://github.com/JuanenRac/EH3D-UPDATER)|0.1.5|エコシステム自身のリポジトリを検出、インストール、更新します（検証によるアトミック、GITHUB\_TOKEN不要）。|
|<img src="icons/repos/EH3D-HYDRA-BRIDGE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑HYDRA‑BRIDGE](https://github.com/JuanenRac/EH3D-HYDRA-BRIDGE)|0.0.6|EH3D と HYDRA-UMC の両エコシステムをつなぐアダプター(計画中・コードはまだありません)。|
|<img src="icons/repos/EH3D-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑SERVER](https://github.com/JuanenRac/EH3D-SERVER)|0.4.6|REST と websocket のインターフェースを持つ Rust 製サーバー。ユーザー、機械、ジョブを管理し、DRILLPRO と ROUTEPRO のライブラリで穴あけ・ルーティングのジョブを計画し、機械ごとに一度に 1 つのジョブだけを実行します。|
|<img src="icons/repos/EH3D-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑STUDIO](https://github.com/JuanenRac/EH3D-STUDIO)|0.3.7|EH3D-SERVER 向けの Rust 製 Web クライアント。|

### 💠 ドリル／ルーター／ミリングのプロジェクト：
|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-DRILLPRO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DRILLPRO](https://github.com/JuanenRac/EH3D-DRILLPRO)|0.3.5|Bungard CCD マシン向けの従来の DOS ソフトの穴あけ作業フローを Rust で再実装：8 言語のテキストモード画面、シミュレータまたは実機に対応。|
|<img src="icons/repos/EH3D-ROUTEPRO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑ROUTEPRO](https://github.com/JuanenRac/EH3D-ROUTEPRO)|0.3.2|Bungard CCD マシン向けの従来の DOS ソフトのルーティング（切削）作業フローを HP-GL プロットファイルから Rust で再実装：8 言語のテキストモード画面、シミュレータまたは実機に対応。|
|<img src="icons/repos/EH3D-BUNGARD-GUI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑BUNGARD‑GUI](https://github.com/JuanenRac/EH3D-BUNGARD-GUI)|0.4.8|Bungard CCD マシン向けのモダンなインターフェース：従来の穴あけ・ルーティングプログラムのランチャーと、テーブル上の作業ビューア。|
|<img src="icons/repos/EH3D-PHOENIX-CNC.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑CNC](https://github.com/JuanenRac/EH3D-PHOENIX-CNC)|0.3.7|EH3D のマシン制御プログラムの共通基盤：ジョグ、ゼロ設定、G コード実行、経路表示で模擬マシンを動かすウィンドウ。8 言語対応。|
|<img src="icons/repos/EH3D-TOOL-MANAGER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑TOOL‑MANAGER](https://github.com/JuanenRac/EH3D-TOOL-MANAGER)|0.1.9|すべてのEH3D CAMツールにわたって摩耗時間、切削プリセット、送りを追跡する共有ツールcribデータベース。|

### 💠 レーザーのプロジェクト：
|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-PHOENIX-LASER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑LASER](https://github.com/JuanenRac/EH3D-PHOENIX-LASER)|0.2.8|画像ディザリング、ラスター/ベクター変換、動的PWM電力制御のためのレーザーCAMアプリ。|

### 💠 CAM のプロジェクト：
|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-ISOCAM.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑ISOCAM](https://github.com/JuanenRac/EH3D-ISOCAM)|0.3.1|Gerber レイヤーの銅箔の絶縁ミリング：銅箔の正確なオフセット、複数パス、工具が切れない隙間の確認、G コード。ウィンドウ、銅箔の除去、Voronoi 方式は計画中です。|
|<img src="icons/repos/EH3D-CAM-DEBUGGER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑CAM‑DEBUGGER](https://github.com/JuanenRac/EH3D-CAM-DEBUGGER)|0.1.9|機械に届く前に G コード プログラムを検査します。機械の加速度を考慮した所要時間と、材料への早送り、テーブル外の移動、主軸停止での切削、クランプ上を通るヘッドへの警報。3D シミュレーションは計画中です。|

### 💠 Gerber のプロジェクト：
|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-GERBERVIEWER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑GERBERVIEWER](https://github.com/JuanenRac/EH3D-GERBERVIEWER)|0.2.0|Gerberレイヤーの位置合わせと迅速な視覚化のための軽量CAM検査ツール。|

### 💠 Pick&Place のプロジェクト：
|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-STENCILCAM.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑STENCILCAM](https://github.com/JuanenRac/EH3D-STENCILCAM)|0.2.5|レーザーおよびプロッターSMDステンシル製造用の切削ツールパスを生成するペーストマスク変換ユーティリティ。|
|<img src="icons/repos/EH3D-PHOENIX-PNP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑PNP](https://github.com/JuanenRac/EH3D-PHOENIX-PNP)|0.2.8|ピック＆プレース実装：KiCad と CSV の位置ファイル、フィーダー、1〜6 ノズルのヘッドの実装順序。カメラと機械制御は計画中です。|

### 💠 ノードのプロジェクト：
|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-NODE-BUNGARD.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑BUNGARD](https://github.com/JuanenRac/EH3D-NODE-BUNGARD)|0.2.0|Bungard CCD 機械の筐体に取り付ける ESP32-S3 ノード。制御ユニットの RS-232 を Ethernet または Wi-Fi で扱い、機械のランプとスピンドルのドライブを同じ基板に載せます。|
|<img src="icons/repos/EH3D-NODE-BUNGARD-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑BUNGARD‑HMI](https://github.com/JuanenRac/EH3D-NODE-BUNGARD-HMI)|0.2.5|ESP32-P4 搭載の 10.1 インチタッチスクリーンで Bungard CCD マシンを制御：デスクトップ版の画面、8 言語の音声警告と音声命令、画面を経由しないハードウェア停止。|
|<img src="icons/repos/EH3D-NODE-BUNGARD-AUX.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑BUNGARD‑AUX](https://github.com/JuanenRac/EH3D-NODE-BUNGARD-AUX)|0.1.8|Bungard CCD マシンのドリルヘッド用 ESP32-S3 ノード：カメラ（OV2640 または OV5640）の映像を IP カメラ（RTSP と ONVIF）として配信し、レーザーでテーブルの高さを測り、スピンドルの回転数と温度を監視し、保護出力を備えます。|
|<img src="icons/repos/EH3D-NODE-HMI-GUI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑HMI‑GUI](https://github.com/JuanenRac/EH3D-NODE-HMI-GUI)|0.2.4|汎用の ESP32-P4/ESP32-C6 搭載 10 インチタッチスクリーン／モバイル手動コントローラー。リアルタイムのジョグ、ゼロ設定（G54/G55）、非常停止に対応。|
|<img src="icons/repos/EH3D-NODE-PNP-FEEDER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑PNP‑FEEDER](https://github.com/JuanenRac/EH3D-NODE-PNP-FEEDER)|0.0.8|ピック＆プレース機のテープフィーダー用 ESP32-S3 ノード。フレーム付き RS-485 バスで最大 32 台のスマートフィーダーのチェーンを駆動し、ポケット・テンション・ジャムを検出して EH3D-SERVER に報告します（ホスト試験済みのコアとシミュレーター。ファームウェアは未作成で、ハードウェアには何も接続していません）。|
|<img src="icons/repos/EH3D-NODE-PNP-HEAD.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑NODE‑PNP‑HEAD](https://github.com/JuanenRac/EH3D-NODE-PNP-HEAD)|0.0.8|ピック＆プレース機のノズルヘッド用 ESP32-S3 ノード。Z軸と回転軸、圧力検知付きの真空ポンプとバルブ、ブロー、照明、安全インターロックを備え、EH3D-SERVER に報告します（ホスト試験済みのコアとシミュレーター。ファームウェアは未作成で、ハードウェアには何も接続していません）。|

### 💠 PHOENIX のプロジェクト：
|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-PHOENIX-PCB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑PCB](https://github.com/JuanenRac/EH3D-PHOENIX-PCB)|0.3.5|EDA 環境：回路図入力、PCB レイアウト、検証ツール、回路シミュレーション、SMPS と RF 向けの専用モジュール。|
|<img src="icons/repos/EH3D-PHOENIX-CAD.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑CAD](https://github.com/JuanenRac/EH3D-PHOENIX-CAD)|0.2.6|筐体、シャーシ、ヒートシンクの設計に特化したパラメトリック機械 CAD。|
|<img src="icons/repos/EH3D-PHOENIX-3DP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PHOENIX‑3DP](https://github.com/JuanenRac/EH3D-PHOENIX-3DP)|0.2.2|3Dプリントを準備します。STL・OBJ・3MFモデルを読み込み、120のプリンタープロファイルを備え、安全な温度制限付きのG-codeにスライスし、Moonraker、OctoPrint、EH3D-SERVERと通信します（シミュレーターでのみ試験済み）。|
|<img src="icons/repos/EH3D-DESIGN-VERIFIER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DESIGN‑VERIFIER](https://github.com/JuanenRac/EH3D-DESIGN-VERIFIER)|0.1.1|相互検証と設計品質管理のための総合エンジニアリング検証ツール。|
|<img src="icons/repos/EH3D-VALIDATION-LAB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑VALIDATION‑LAB](https://github.com/JuanenRac/EH3D-VALIDATION-LAB)|0.1.0|基準となるユースケースとシステムのリグレッションテストを管理するテスト環境。|
|<img src="icons/repos/EH3D-DESIGN-HISTORY.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DESIGN‑HISTORY](https://github.com/JuanenRac/EH3D-DESIGN-HISTORY)|0.1.0|設計の意味的な履歴と論理的な変遷を保存するバージョン管理システム。|
|<img src="icons/repos/EH3D-PROJECT-PASSPORT.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑PROJECT‑PASSPORT](https://github.com/JuanenRac/EH3D-PROJECT-PASSPORT)|0.1.1|プロジェクトの完全な監査のために、保存・再現可能な技術パスポートを生成するジェネレーター。|
|<img src="icons/repos/EH3D-COMPONENT-INTELLIGENCE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑COMPONENT‑INTELLIGENCE](https://github.com/JuanenRac/EH3D-COMPONENT-INTELLIGENCE)|0.0.9|電子部品に関するメタデータで拡充された高度な技術データベース。|
|<img src="icons/repos/EH3D-MANUFACTURING-PROFILE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑MANUFACTURING‑PROFILE](https://github.com/JuanenRac/EH3D-MANUFACTURING-PROFILE)|0.1.0|各工場の機械の能力とサプライヤーの技術的制約を管理するプロファイルマネージャー。|
|<img src="icons/repos/EH3D-THERMAL-LAB.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑THERMAL‑LAB](https://github.com/JuanenRac/EH3D-THERMAL-LAB)|0.0.8|物理設計に直接連携する段階的な熱シミュレーションラボ。|
|<img src="icons/repos/EH3D-LAB-BRIDGE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑LAB‑BRIDGE](https://github.com/JuanenRac/EH3D-LAB-BRIDGE)|0.1.0|シミュレーションデータと実際のラボ測定値を直接つなぐ相関モジュール。|
|<img src="icons/repos/EH3D-DESIGN-EXPLORER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑DESIGN‑EXPLORER](https://github.com/JuanenRac/EH3D-DESIGN-EXPLORER)|0.1.1|設計の代替案やブランチを比較・分析するための探索環境。|

### 💠 ANDROID/IOS のプロジェクト：
|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-ANDROID-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑ANDROID‑CONTROL](https://github.com/JuanenRac/EH3D-ANDROID-CONTROL)|0.3.4|EH3D-SERVER 向けの Android アプリ（クライアント）。|
|<img src="icons/repos/EH3D-IOS-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑IOS‑CONTROL](https://github.com/JuanenRac/EH3D-IOS-CONTROL)|0.3.3|EH3D-SERVER 向けの iOS アプリ（クライアント）。|
|<img src="icons/repos/EH3D-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑WATCH](https://github.com/JuanenRac/EH3D-WATCH)|0.0.4|腕時計クライアント：機械の状態を表示し、ジョブの一時停止を依頼するだけで、非常停止は行いません。シミュレーターでのみ試しています。|

### 🛠️ 補完ツール
|リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp;|説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt="">|
|-|-|-|
|<img src="icons/repos/EH3D-VISION-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑VISION‑STUDIO](https://github.com/JuanenRac/EH3D-VISION-STUDIO)|0.2.4|画像から丸い基準マークを見つけ、画素をミリメートルに変換し、レンズの歪みを補正し、基板の回転と移動量を計算します。ライブカメラ、ニューラル ネットワーク、ウィンドウは計画中です。|
|<img src="icons/repos/EH3D-AUTOLEVEL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[EH3D‑AUTOLEVEL](https://github.com/JuanenRac/EH3D-AUTOLEVEL)|0.2.4|表面補正のための地形高さメッシュプロセッサー（Zプロービング）およびGコード補間。|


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

**SYNWAVE** は、デジタル FM・DAB の送信機とエキサイターのプロジェクトです。サーバー、Web Studio、本体パネル、モバイルと腕時計のクライアント、信号チェーン、FPGA、RF、周辺ハードウェアで構成されます。周波数と出力は設計目標であり、測定結果ではありません。

**アップデーター:** [SYNWAVE-UPDATER](https://github.com/JuanenRac/SYNWAVE-UPDATER)（初期版）がこのエコシステムのリポジトリを検出、インストール、更新し、[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) が処理を引き渡します。まだリリースのないリポジトリもあり、それらについては既定のチャンネルでインストールするものがありません。

<!-- progress:synwave -->
`\[█████████░░░░░░░░░░░] 45%` — 実際のデータから算出しています。27 件のリポジトリがそれぞれ自分のマニフェストで宣言している成熟度と検証の根拠に加えて、公開済みのリリース、テスト、成功しているCI、8 言語のドキュメントが元です。100% は、完全に統合され実機で動作するエコシステムを指します。
<!-- /progress:synwave -->

<!-- status:synwave -->
### 🚦 エコシステムの状態

エコシステム全体について実際のデータから算出しており、手作業では書いていません。リポジトリの 90 % 以上で緑、60 % 以上で黄、30 % 以上でオレンジになります。

| 分野 | 状態 | 進捗 | 備考 |
| --- | :---: | --- | --- |
| ソフトウェア | 🟠 | `████▊░░░░░ 48%` | 27 件中 13 件のリポジトリが、各自のマニフェストで宣言した成熟度で少なくとも「機能する」段階です。 |
| テスト | 🟡 | `███████▊░░ 78%` | 27 件中 21 件のリポジトリに自動テストがあります。 |
| 継続的インテグレーション | 🟢 | `██████████ 100%` | 27 件中 27 件のリポジトリで、メインブランチの直近の CI 実行が成功しています。 |
| 公開リリース | 🟢 | `█████████▎ 93%` | 27 件中 25 件のリポジトリが、少なくとも 1 つのリリースを公開しています。 |
| ドキュメント | 🟢 | `██████████ 100%` | 27 件中 27 件のリポジトリに、8 言語すべての README があります。 |
| シミュレーション | 🟡 | `████████▏░ 81%` | 27 件中 22 件のリポジトリが、少なくともシミュレーターで検証されています。 |
| 実機 | 🔴 | `█▍░░░░░░░░ 14%` | ハードウェアに依存する 7 件のうち 1 件が、ベンチまたは現場で検証されています。残りは実機で動かしたことがありません。 |
| 本番運用 | 🔴 | `░░░░░░░░░░ 0%` | 27 件中 0 件のリポジトリが、確立済みまたは本番運用の段階です。 |
<!-- /status:synwave -->

> [!IMPORTANT]
> **開発の初期段階。** ソフトウェアはハードウェアなしで開発とテストを進めています。初期状態では何も送信せず、実機では何も動かしていません。

## 🏗️ SYNWAVE の構成

- **サーバーとクライアント**: SYNWAVE-SERVER（TypeScript）は Web Studio、アプリ、SDK に HTTP、WebSocket、MQTT を提供します。
- **信号チェーン**: 素材の取り込み、符号化、多重化、編成の後、FPGA 段と送信許可を伴う RF 制御に渡ります。
- **ハードウェア**: キャリア基板、増幅段、電源、コントローラーのファームウェアは設計中で、完成した設計ではありません。
- **ハードウェアなし**: 機器はシミュレーションします。

## 📁 SYNWAVE プロジェクト一覧

### プラットフォームとクライアント
| リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp; | 説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-CORE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑CORE](https://github.com/JuanenRac/SYNWAVE-CORE) | 0.0.8 | SYNWAVE の共通モデル。他のリポジトリが土台にする契約と定義です。 |
| <img src="icons/repos/SYNWAVE-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑DOCS](https://github.com/JuanenRac/SYNWAVE-DOCS) | 0.0.9 | SYNWAVE の公開ドキュメントと、ブランド画像と全リポジトリの README を生成するツールです。 |
| <img src="icons/repos/SYNWAVE-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑SERVER](https://github.com/JuanenRac/SYNWAVE-SERVER) | 0.1.7 | SYNWAVE のサーバー。API、状態、オーケストレーションについてクライアントが接続する唯一の窓口です。 |
| <img src="icons/repos/SYNWAVE-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑STUDIO](https://github.com/JuanenRac/SYNWAVE-STUDIO) | 0.1.7 | コンピューターから SYNWAVE を設定・操作する Web アプリケーションです。 |
| <img src="icons/repos/SYNWAVE-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑HMI](https://github.com/JuanenRac/SYNWAVE-HMI) | 0.1.1 | ESP32-P4 タッチディスプレイ上の、装置のローカル操作卓です。 |
| <img src="icons/repos/SYNWAVE-HMI-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑HMI‑NETWORK](https://github.com/JuanenRac/SYNWAVE-HMI-NETWORK) | 0.0.1* | ローカル画面のネットワーク版で、Ethernet 付き ESP32-P4 タッチディスプレイで動きます。 |
| <img src="icons/repos/SYNWAVE-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑ANDROID](https://github.com/JuanenRac/SYNWAVE-ANDROID) | 0.0.7 | スマートフォンやタブレットから SYNWAVE を監視・操作する Android アプリです。 |
| <img src="icons/repos/SYNWAVE-IOS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑IOS](https://github.com/JuanenRac/SYNWAVE-IOS) | 0.0.1* | SYNWAVE を監視・操作する iPhone アプリ。実機では未確認です。 |
| <img src="icons/repos/SYNWAVE-WATCH-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑WATCH‑ANDROID](https://github.com/JuanenRac/SYNWAVE-WATCH-ANDROID) | 0.0.3 | 手首でアラートと簡単な状態を確認する Wear OS アプリです。 |

### 信号と制御のチェーン
| リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp; | 説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-MEDIA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑MEDIA](https://github.com/JuanenRac/SYNWAVE-MEDIA) | 0.0.5 | メディアの取り込み。符号化の前段となる入力、バッファ、リサンプリング、メタデータを担当します。 |
| <img src="icons/repos/SYNWAVE-ENCODER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑ENCODER](https://github.com/JuanenRac/SYNWAVE-ENCODER) | 0.0.9 | プロジェクトで独自開発する SYNWAVE の符号化エンジンです。 |
| <img src="icons/repos/SYNWAVE-MUX.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑MUX](https://github.com/JuanenRac/SYNWAVE-MUX) | 0.1.2 | 放送方式ごとの多重化を担当します。対象は FM と DAB です。 |
| <img src="icons/repos/SYNWAVE-BROADCAST.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑BROADCAST](https://github.com/JuanenRac/SYNWAVE-BROADCAST) | 0.0.5 | 放送サービスの編成と調整。プロファイル、継続性、切り替えを扱います。 |
| <img src="icons/repos/SYNWAVE-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑CONTROL](https://github.com/JuanenRac/SYNWAVE-CONTROL) | 0.0.7 | サービスとハードウェアの境界。抽象化、ドライバー、監視を担当します。 |
| <img src="icons/repos/SYNWAVE-FPGA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑FPGA](https://github.com/JuanenRac/SYNWAVE-FPGA) | 0.0.7 | FPGA 設計。信号経路のリアルタイム部分とハードウェア保護を担当します。 |
| <img src="icons/repos/SYNWAVE-RF.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑RF](https://github.com/JuanenRac/SYNWAVE-RF) | 0.0.3 | RF 制御。プロファイル、送信許可、校正データ、テレメトリを扱います。 |
| <img src="icons/repos/SYNWAVE-RF-ANALYZER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑RF‑ANALYZER](https://github.com/JuanenRac/SYNWAVE-RF-ANALYZER) | 0.0.7 | 出力信号から結合して取り出したサンプルの取得と測定を担当します。 |

### ハードウェアとファームウェア
| リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp; | 説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-HARDWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑HARDWARE](https://github.com/JuanenRac/SYNWAVE-HARDWARE) | 0.0.1 | キャリア基板の設計ファイル。変換器、クロック、小信号 RF、インターロックを含みます。 |
| <img src="icons/repos/SYNWAVE-PA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑PA](https://github.com/JuanenRac/SYNWAVE-PA) | 0.0.2 | FM と DAB を分けた電力増幅段と、そのフィルター・冷却の設計です。 |
| <img src="icons/repos/SYNWAVE-POWER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑POWER](https://github.com/JuanenRac/SYNWAVE-POWER) | 0.0.2 | 電源、直流配電、保護、電源投入順序の設計です。 |
| <img src="icons/repos/SYNWAVE-FIRMWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑FIRMWARE](https://github.com/JuanenRac/SYNWAVE-FIRMWARE) | 0.0.3 | モジュール内のコントローラー用ファームウェアです。増幅段、電源、補助監視を対象とします。 |

### サポート
| リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp; | 説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/SYNWAVE-OS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑OS](https://github.com/JuanenRac/SYNWAVE-OS) | 0.0.9 | 演算モジュール用の Linux イメージ。サービス、更新、復旧を含みます。 |
| <img src="icons/repos/SYNWAVE-INFRA.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑INFRA](https://github.com/JuanenRac/SYNWAVE-INFRA) | 0.0.2 | 配布まわり。パッケージ化、署名、構成部品一覧、展開、切り戻しを担当します。 |
| <img src="icons/repos/SYNWAVE-TOOLS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑TOOLS](https://github.com/JuanenRac/SYNWAVE-TOOLS) | 0.0.7 | 開発ツール。検証、診断、ログ解析、実験室向けの補助を提供します。 |
| <img src="icons/repos/SYNWAVE-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑UPDATER](https://github.com/JuanenRac/SYNWAVE-UPDATER) | 0.0.4 | SYNWAVE のリポジトリを検出、インストール、更新します。まだ初期版です。 |
| <img src="icons/repos/SYNWAVE-TEST.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑TEST](https://github.com/JuanenRac/SYNWAVE-TEST) | 0.0.7 | エコシステム全体向けのシミュレーター、適合性テストベクトル、試験ベンチです。 |
| <img src="icons/repos/SYNWAVE-SDK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[SYNWAVE‑SDK](https://github.com/JuanenRac/SYNWAVE-SDK) | 0.0.7 | SYNWAVE の公開 API を使うプログラム向けのクライアントライブラリです。 |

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

**NEXUSWAVE** は、アナログ FM 放送プラットフォームのプロジェクトです。IP 音声、音声処理、MPX ベースバンド上のステレオ MPX と RDS、現場ノードによる監視と送信機の管理、サーバー、Web Studio で構成されます。RF の生成や増幅は行いません。

**アップデーター:** [NEXUSWAVE-UPDATER](https://github.com/JuanenRac/NEXUSWAVE-UPDATER)（初期版）がこのエコシステムのリポジトリを検出、インストール、更新し、[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) が処理を引き渡します。まだリリースのないリポジトリもあり、それらについては既定のチャンネルでインストールするものがありません。

<!-- progress:nexuswave -->
`\[██████████▎░░░░░░░░░] 51%` — 実際のデータから算出しています。25 件のリポジトリがそれぞれ自分のマニフェストで宣言している成熟度と検証の根拠に加えて、公開済みのリリース、テスト、成功しているCI、8 言語のドキュメントが元です。100% は、完全に統合され実機で動作するエコシステムを指します。
<!-- /progress:nexuswave -->

<!-- status:nexuswave -->
### 🚦 エコシステムの状態

エコシステム全体について実際のデータから算出しており、手作業では書いていません。リポジトリの 90 % 以上で緑、60 % 以上で黄、30 % 以上でオレンジになります。

| 分野 | 状態 | 進捗 | 備考 |
| --- | :---: | --- | --- |
| ソフトウェア | 🟡 | `███████▋░░ 76%` | 25 件中 19 件のリポジトリが、各自のマニフェストで宣言した成熟度で少なくとも「機能する」段階です。 |
| テスト | 🟢 | `█████████▎ 92%` | 25 件中 23 件のリポジトリに自動テストがあります。 |
| 継続的インテグレーション | 🟢 | `██████████ 100%` | 25 件中 25 件のリポジトリで、メインブランチの直近の CI 実行が成功しています。 |
| 公開リリース | 🟢 | `█████████▎ 92%` | 25 件中 23 件のリポジトリが、少なくとも 1 つのリリースを公開しています。 |
| ドキュメント | 🟢 | `██████████ 100%` | 25 件中 25 件のリポジトリに、8 言語すべての README があります。 |
| シミュレーション | 🟡 | `████████▊░ 88%` | 25 件中 22 件のリポジトリが、少なくともシミュレーターで検証されています。 |
| 実機 | 🔴 | `█▏░░░░░░░░ 11%` | ハードウェアに依存する 9 件のうち 1 件が、ベンチまたは現場で検証されています。残りは実機で動かしたことがありません。 |
| 本番運用 | 🔴 | `░░░░░░░░░░ 0%` | 25 件中 0 件のリポジトリが、確立済みまたは本番運用の段階です。 |
<!-- /status:nexuswave -->

> [!IMPORTANT]
> **開発の初期段階。** ソフトウェアはハードウェアなしで開発とテストを進めています。基板はまだ設計されておらず、実機では何も動かしていません。

## 🏗️ NEXUSWAVE の構成

- **ノード**: 現場ノードは IP 音声を RDS 付きステレオ MPX にし、音声を処理し、信号を監視し、対応する送信機を管理します。
- **サーバーとクライアント**: NEXUSWAVE-SERVER（TypeScript）はノード、Web Studio、アプリ、SDK と HTTP、WebSocket、MQTT で通信します。
- **自律性**: サーバーは単一障害点ではなく、各ノードはサーバーなしでも動き続ける設計方針です。
- **ハードウェアなし**: ノードシミュレーターが契約どおりのメッセージを出力します。

## 📁 NEXUSWAVE プロジェクト一覧

### プラットフォーム基盤と契約
| リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp; | 説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-CORE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑CORE](https://github.com/JuanenRac/NEXUSWAVE-CORE) | 0.0.6 | NEXUSWAVEの共有コントラクト、モデル、スキーマ。 |
| <img src="icons/repos/NEXUSWAVE-API.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑API](https://github.com/JuanenRac/NEXUSWAVE-API) | 0.0.7 | NEXUSWAVEのバージョン管理されたHTTP、WebSocket、MQTTの契約。 |
| <img src="icons/repos/NEXUSWAVE-SDK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑SDK](https://github.com/JuanenRac/NEXUSWAVE-SDK) | 0.0.7 | NEXUSWAVE APIのクライアントライブラリ。 |
| <img src="icons/repos/NEXUSWAVE-DOCS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑DOCS](https://github.com/JuanenRac/NEXUSWAVE-DOCS) | 0.0.6 | NEXUSWAVEのドキュメント、ブランド、README生成ツール。 |
| <img src="icons/repos/NEXUSWAVE-TEST.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑TEST](https://github.com/JuanenRac/NEXUSWAVE-TEST) | 0.0.4 | NEXUSWAVEのシミュレーター、適合ベクトル、試験ベンチ。 |

### 音声、ノード、ハードウェア
| リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp; | 説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-AUDIO-DSP.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑AUDIO‑DSP](https://github.com/JuanenRac/NEXUSWAVE-AUDIO-DSP) | 0.0.6 | 再利用可能なDSPアルゴリズムとMPX・RDSエンジン。 |
| <img src="icons/repos/NEXUSWAVE-FIRMWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑FIRMWARE](https://github.com/JuanenRac/NEXUSWAVE-FIRMWARE) | 0.0.7 | NEXUSWAVEノード共通の組み込みソフトウェア。 |
| <img src="icons/repos/NEXUSWAVE-NODE-IP-MPX.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑IP‑MPX](https://github.com/JuanenRac/NEXUSWAVE-NODE-IP-MPX) | 0.0.8 | IP音声からステレオMPXとRDSへ。 |
| <img src="icons/repos/NEXUSWAVE-NODE-RDS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑RDS](https://github.com/JuanenRac/NEXUSWAVE-NODE-RDS) | 0.0.8 | RDS生成ノード。 |
| <img src="icons/repos/NEXUSWAVE-NODE-AUDIO-PROCESSOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑AUDIO‑PROCESSOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-AUDIO-PROCESSOR) | 0.0.6 | 音声処理と音源冗長化のノード。 |
| <img src="icons/repos/NEXUSWAVE-NODE-MONITOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑MONITOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-MONITOR) | 0.0.7 | 音声・MPX・RDSのモニター兼アナライザー。 |
| <img src="icons/repos/NEXUSWAVE-NODE-TRANSMITTER-CONTROL.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NODE‑TRANSMITTER‑CONTROL](https://github.com/JuanenRac/NEXUSWAVE-NODE-TRANSMITTER-CONTROL) | 0.0.6 | 送信機のテレメトリ、アラーム、権限付き制御。 |
| <img src="icons/repos/NEXUSWAVE-HARDWARE.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑HARDWARE](https://github.com/JuanenRac/NEXUSWAVE-HARDWARE) | 0.0.2 | 電子回路、機構、アナログMPX系。 |
| <img src="icons/repos/NEXUSWAVE-HMI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑HMI](https://github.com/JuanenRac/NEXUSWAVE-HMI) | 0.1.0 | 操作用のローカルタッチスクリーン。 |
| <img src="icons/repos/NEXUSWAVE-HMI-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑HMI‑NETWORK](https://github.com/JuanenRac/NEXUSWAVE-HMI-NETWORK) | 0.0.1* | ローカル画面のネットワーク版で、Ethernet 付き ESP32-P4 タッチディスプレイで動きます。 |

### サーバーとサービス
| リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp; | 説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-SERVER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑SERVER](https://github.com/JuanenRac/NEXUSWAVE-SERVER) | 0.1.0 | NEXUSWAVEのAPIサーバー。 |
| <img src="icons/repos/NEXUSWAVE-NETWORK.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑NETWORK](https://github.com/JuanenRac/NEXUSWAVE-NETWORK) | 0.0.3 | 転送、検出、安全な通信。 |
| <img src="icons/repos/NEXUSWAVE-MONITORING.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑MONITORING](https://github.com/JuanenRac/NEXUSWAVE-MONITORING) | 0.0.7 | サーバーのテレメトリ・アラームサービス。 |

### クライアントとツール
| リ⁠ポ⁠ジ⁠ト⁠リ⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp; | 説⁠明⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/NEXUSWAVE-UI.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑UI](https://github.com/JuanenRac/NEXUSWAVE-UI) | 0.0.4 | 共有Webコンポーネントとデザイン規則。 |
| <img src="icons/repos/NEXUSWAVE-STUDIO.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑STUDIO](https://github.com/JuanenRac/NEXUSWAVE-STUDIO) | 0.1.2 | NEXUSWAVEのWebコンソール。 |
| <img src="icons/repos/NEXUSWAVE-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑ANDROID](https://github.com/JuanenRac/NEXUSWAVE-ANDROID) | 0.0.6 | Androidでの遠隔操作と監視。 |
| <img src="icons/repos/NEXUSWAVE-IOS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑IOS](https://github.com/JuanenRac/NEXUSWAVE-IOS) | 0.0.1* | iPhone での遠隔操作と監視。実機では未確認です。 |
| <img src="icons/repos/NEXUSWAVE-WATCH-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑WATCH‑ANDROID](https://github.com/JuanenRac/NEXUSWAVE-WATCH-ANDROID) | 0.0.3 | Wear OSウォッチでの状態とアラーム。 |
| <img src="icons/repos/NEXUSWAVE-TOOLS.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑TOOLS](https://github.com/JuanenRac/NEXUSWAVE-TOOLS) | 0.0.5 | 試験・診断・保守のユーティリティ。 |
| <img src="icons/repos/NEXUSWAVE-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[NEXUSWAVE‑UPDATER](https://github.com/JuanenRac/NEXUSWAVE-UPDATER) | 0.0.5 | NEXUSWAVE のリポジトリを検出、インストール、更新します。まだ初期版です。 |

---

# 🧰 TOOLS

<p align="center">
  <img src="https://raw.githubusercontent.com/JuanenRac/JuanenRac/main/TOOLS_BANNER.svg" alt="TOOLS エコシステムのバナー" width="100%">
</p>

6つのエコシステムとは別に、第7のグループがあります。単独で成り立ち、時間とともに増えていく独立したツールです。

**アップデーター:** 専用のものはありません。[ELECTRO-HOBBY-3D-UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) はこのグループのツールの 1 つで、アップデーターを持つ 6 つのエコシステムそれぞれのアップデーターに処理を引き渡します。

<!-- progress:electro-hobby-3d -->
`\[██████████░░░░░░░░░░] 50%` — 実際のデータから算出しています。4 件のリポジトリがそれぞれ自分のマニフェストで宣言している成熟度と検証の根拠に加えて、公開済みのリリース、テスト、成功しているCI、8 言語のドキュメントが元です。100% は、完全に統合され実機で動作するエコシステムを指します。
<!-- /progress:electro-hobby-3d -->

<!-- status:electro-hobby-3d -->
### 🚦 エコシステムの状態

エコシステム全体について実際のデータから算出しており、手作業では書いていません。リポジトリの 90 % 以上で緑、60 % 以上で黄、30 % 以上でオレンジになります。

| 分野 | 状態 | 進捗 | 備考 |
| --- | :---: | --- | --- |
| ソフトウェア | 🟠 | `█████░░░░░ 50%` | 4 件中 2 件のリポジトリが、各自のマニフェストで宣言した成熟度で少なくとも「機能する」段階です。 |
| テスト | 🟡 | `███████▌░░ 75%` | 4 件中 3 件のリポジトリに自動テストがあります。 |
| 継続的インテグレーション | 🟢 | `██████████ 100%` | 4 件中 4 件のリポジトリで、メインブランチの直近の CI 実行が成功しています。 |
| 公開リリース | 🟢 | `██████████ 100%` | 4 件中 4 件のリポジトリが、少なくとも 1 つのリリースを公開しています。 |
| ドキュメント | 🟢 | `██████████ 100%` | 4 件中 4 件のリポジトリに、8 言語すべての README があります。 |
| シミュレーション | 🟠 | `█████░░░░░ 50%` | 4 件中 2 件のリポジトリが、少なくともシミュレーターで検証されています。 |
| 実機 | 🟢 | `██████████ 100%` | ハードウェアに依存する 2 件のうち 2 件が、ベンチまたは現場で検証されています。残りは実機で動かしたことがありません。 |
| 本番運用 | 🔴 | `░░░░░░░░░░ 0%` | 4 件中 0 件のリポジトリが、確立済みまたは本番運用の段階です。 |
<!-- /status:electro-hobby-3d -->

## 🧭 Tools グループの内容

このグループには、各エコシステムの上位にあり、どれにも依存しないプログラムが入っています。**Actions モニター**は、すべてのリポジトリのワークフローをローカルの1ページで監視します。完全版(センチネル付き)と軽量版があり、どちらにも AI ツールを接続できます。データとしてのセンチネルのパネル、低クォータモード、読み取り専用の GitHub App、このプロフィールの中央パネルをベースラインとして使う機能もあります。**スイートのアップデーター**は各エコシステムのアップデーターに処理を引き渡します。ダッシュボードにはこのグループ専用のタブがあり、各ツールのバージョン、リリース、CI、テストを表示します。進捗と状態は他の 6 つと同じ方法で計算されます。

## 📁 TOOLS プロジェクト一覧

| ツ⁠ー⁠ル⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | バ⁠ー⁠ジ⁠ョ⁠ン⁠&nbsp; | 概⁠要⁠&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<img src="icons/spacer.svg" width="1400" height="1" alt=""> |
| :--- | :--- | :--- |
| <img src="icons/repos/TOOLS-GITHUB-ACTIONS-MONITOR.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[TOOLS‑GITHUB‑ACTIONS‑MONITOR](https://github.com/JuanenRac/TOOLS-GITHUB-ACTIONS-MONITOR) | 2.2.7 | 所有するすべてのリポジトリの GitHub Actions ワークフローを監視し、赤いもの・止まっているもの・待機中のものをローカルの1ページに8言語で表示します。Grafana 用のメトリクス付き。 |
| <img src="icons/repos/TOOLS-GITHUB-ACTIONS-MONITOR-ANDROID.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[TOOLS‑GITHUB‑ACTIONS‑MONITOR‑ANDROID](https://github.com/JuanenRac/TOOLS-GITHUB-ACTIONS-MONITOR-ANDROID) | 0.1.4 | モニターの Android アプリ：自分のモニターの状態とアラートをスマートフォンで確認します（暫定版。スマートフォンではまだ試していません）。 |
| <img src="icons/repos/TOOLS-GITHUB-ACTIONS-MONITOR-WATCH.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[TOOLS‑GITHUB‑ACTIONS‑MONITOR‑WATCH](https://github.com/JuanenRac/TOOLS-GITHUB-ACTIONS-MONITOR-WATCH) | 0.0.2 | Android アプリのスマートウォッチ（Wear OS）版：CI の状態とアラートをひと目で確認します（骨組みのみ。まだ何も作られていません）。 |
| <img src="icons/repos/ELECTRO-HOBBY-3D-UPDATER.svg" width="32" height="36" align="absmiddle" alt="">&nbsp;[ELECTRO‑HOBBY‑3D‑UPDATER](https://github.com/JuanenRac/ELECTRO-HOBBY-3D-UPDATER) | 0.2.3 | 各エコシステムのアップデーターに処理を引き渡す、共通のウィンドウとコマンドライン。 |

\---

## 🤝 貢献 (Contributing)

各エコシステムは、それぞれのプロジェクトを持つ独立したイニシアチブです。各プロジェクトには独自の貢献ガイドラインがあります。詳細については、各リポジトリをご参照ください。

Issueのラベルは、このリポジトリ内にある [`.github/labels.yml`](.github/labels.yml) からすべてのHYDRA-UMCリポジトリ間で標準化され、[`.github/workflows/sync-labels.yml`](.github/workflows/sync-labels.yml) によって同期されます。リポジトリごとに手動で変更するのではなく、その1つのファイルを編集するだけで、すべての場所のラベルを一度に変更できます。以下のダッシュボードとは異なり、このリストは静的（動的検出ではなく、実際のGitHub Actionsマトリックス）です。そのため、新しく追加されたリポジトリには、実体の `hydra-umc.project.json` だけでなく、ここへのエントリも必要になります。

6つのエコシステムのすべてのパブリックリポジトリをカバーするリアルタイムのステータスダッシュボードは、各リポジトリ独自のマニフェスト（`hydra-umc.project.json`、`urtc.project.json`、`armor.project.json`、`eh3d.project.json`、`synwave.project.json`、`nexuswave.project.json`、およびクロスエコシステムリポジトリ用の `electro-hobby-3d.project.json`）によって自律的に検出され、固定リストなしで各リポジトリのデフォルトブランチから直接読み取られます。これは、プロジェクトのプッシュ時に（各リポジトリの `dashboard-dispatch.yml` を通じて）即座に、また安全ネットとして1時間に2回 [`.github/workflows/build-dashboard.yml`](.github/workflows/build-dashboard.yml) によって再生成され、GitHub Pagesを介して `docs/` から公開されます：[**juanenrac.github.io/JuanenRac**](https://juanenrac.github.io/JuanenRac/)。これには、スタック、デプロイターゲット、現在のバージョン、プロジェクトごとの実際の成熟度分類（scaffolding / functional / established / production。各プロジェクト独自のCHANGELOGから決定されます - [`HYDRA-UMC-UPDATER/registry.py`](https://github.com/JuanenRac/HYDRA-UMC-UPDATER/blob/main/src/hydra_umc_updater/registry.py) を参照）、その役割（API / UI / CLI / ファームウェア / ライブラリ / サービス / ツール）、親子関係のツリー、および今日実装されている内容に関するプロジェクトごとのメモが表示されます。[`ecosystem-catalog.json`](ecosystem-catalog.json) はそれらのエコシステムとそのマニフェストを1か所にまとめてリストしており、両者に不一致がある場合、ダッシュボードのビルドは実行を拒否します。

ダッシュボードの **コード** タブには、各リポジトリのコード、コメント、テスト、ドキュメントの行数を、コード・テスト・ドキュメントの積み上げ棒グラフ、プログラミング言語の内訳、日次の履歴、リポジトリ・エコシステム・種類で並べ替えと絞り込みができる表とともに表示します。**変更** ビューは各リポジトリの CHANGELOG を読み取り、バージョン、エントリ、編集可能な語句で判定した各エントリの種類(修正、追加、セキュリティ、ドキュメントなど)、GitHub タグの公開ペース、ランキング、各バージョンのエントリ、表の CSV / JSON 書き出しを示します。[`.github/workflows/code-stats.yml`](.github/workflows/code-stats.yml) が、[`scripts/code_stats.py`](scripts/code_stats.py) と [`code-stats-config.json`](code-stats-config.json) の規則で 1 日 1 回、浅いクローンからすべてを集計します。詳しくは [`docs/CODE_STATS.md`](docs/CODE_STATS.md) を参照してください。 行数は 7 つのグループで集計されます。6 つのエコシステムと Tools（Actions モニターとスイートのアップデーター）で、Tools はフィルターでもあり、グラフの系列でもあります。

ダッシュボードは何を対象にしているかを示し、GitHub が読み取りを拒否しても止まりません。エコシステムのカウンターの隣のカードに、所有者の公開リポジトリ数、ページに掲載している数、マニフェストのない数(**未分類**カードがその名前を示します)が表示され、前回のページ以降に新しく作られた、アーカイブされた、なくなったリポジトリは通知で一覧されます。GitHub API の読み取りは保存され、前回の読み取り以降に変更のないリポジトリは再読み込みせず、変更のない応答(ETag)はクォータを消費せず、クォータ切れや GitHub が応答しない場合は、ビルドを失敗させる代わりに、最後の正常な応答をその経過時間付きで保持します([`docs/GITHUB_READS.md`](docs/GITHUB_READS.md))。赤いビルドの定義は [`scripts/ci_rules.py`](scripts/ci_rules.py) の一つだけで、ローカルの Actions モニターと同じケースで検証されています([`docs/CI_RED_CONTRACT.md`](docs/CI_RED_CONTRACT.md))。

**ビルド**タブには、ワークフローの速度(成功した実行の p50 と p95)、実行がキューで待つ時間、同じコミットで失敗してから成功したワークフローが加わり、ローカルの Actions モニターと同じ定義を使います。**スクリプト**タブには、モニターと同じ 3 段階(情報・警告・エラー)のワークフロー lint の結果が、エコシステム・種類・ルール別に集計されて加わります。5 つのルールは `code-stats-config.json` で無効化やレベル変更ができます。概要には **Tools** グループ(Actions モニターとスイートのアップデーター)が各ツールのバージョン、進捗バー、フィルター付きで表示され、プロフィールのバッジは 6 つのエコシステムに Tools を加えた数を示します。 キューの待ち時間は、ローカルのモニターのようにジョブごとではなく、実行全体（作成から開始まで）のものです。API の追加読み取りが不要になります。

## 🧭 GitHub でのコラボレーション

[GitHubコラボレーションモデル](docs/GITHUB_COLLABORATION.md) では、中央のWiki1つ、エコシステムプロジェクト1つ、Discussionのスコープ、リリース基準、および共有自動化の境界を定義しています。中央管理されている [issueフォーム](.github/ISSUE_TEMPLATE/) および [プルリクエストテンプレート](.github/PULL_REQUEST_TEMPLATE.md) により、プロジェクトのマニュアルを複製することなく、ソフトウェア、ハードウェア検証、ドキュメント作成の作業を追跡可能にしています。

コミュニティヘルスのワークフローは意図的に手動であり、デフォルトではドライランに設定されています。`COMMUNITY\_HEALTH\_SYNC\_TOKEN` が設定されると、HYDRA-UMCマニフェストを公開するすべてのリポジトリにこれら管理されたテンプレートのみをコピーできます。プロジェクト固有のテンプレートが削除されることは決してありません。

**Copyright (C) 2026 JuanenRac (Electro Hobby 3D)** - GPL-3.0 License.

