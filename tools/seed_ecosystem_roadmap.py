#!/usr/bin/env python3
# =============================================================================
# HYDRA-UMC / URTC Ecosystem - Roadmap seed automation
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0 - see LICENSE.md
# =============================================================================
"""Add evidence-based, software-only planning items to the central Roadmap.

Items are Project draft issues, not repository issues. They are intentionally
kept as planning records until their scope is accepted and a repository issue
is created. Re-running this script never duplicates a title already present in
the Project, and never changes the Status of a card that exists, because people move them.

The one exception is explicit: each board has STATUS_UPDATES (title -> status and
what blocks it) and RENAMES (old title -> new title), applied only with
--reconcile-status and only to the cards they list.

SEED_ITEMS below is a real, human-curated list, deliberately NOT an
automatic scan of every ecosystem repository - a real project existing does
not by itself mean a specific, scoped, evidence-based planning item is
ready to be written for it (that still takes a human deciding what the
actual next step is). What this script CAN do automatically, and does
every run: report which real public repositories under this account have
NO seed item mentioning them at all yet (see `uncovered_repositories()`
below) - a coverage signal for a human to act on, never a reason for this
script to invent one on its own.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

import bootstrap_ecosystem_project as bootstrap
from bootstrap_ecosystem_project import ROADMAP_NAMES, graphql, upsert_field, viewer_projects


SEED_ITEMS = (
    {
        "title": "Define SDK cross-client contract fixture suite",
        "repository": "HYDRA-UMC-SDK",
        "family": "SDK & Server",
        "maturity": "Functional",
        "evidence": "Local test",
        "priority": "High",
        "objective": "Version common discovery, authentication, machine-state, error and compatibility fixtures for all primary SDK consumers.",
        "acceptance": "SDK fixtures are versioned; Server, Studio, Android Control, iOS Control, Suite, Watch and bridges can consume the same fixture without device access.",
    },
    {
        "title": "Validate release manifests before application updates",
        "repository": "HYDRA-UMC-UPDATER + Android Control + Watch + iOS Control + OS",
        "family": "Applications",
        "maturity": "Functional",
        "evidence": "Local test",
        "priority": "High",
        "objective": "Define deterministic validation for update manifests before any download or installation path is accepted.",
        "acceptance": "Tests reject invalid semantic versions, non-HTTPS URLs, missing or mismatched hashes, unexpected signatures, excessive sizes and downgrades. Released so far: the firmware release carries a manifest of its images, Studio and the Suite check the signature over the header and the image, and the server can check an update manifest against its trusted keys.",
    },
    {
        "title": "Prove firmware artifact inventory reproducibility",
        "repository": "HYDRA-UMC",
        "family": "Platform Foundation",
        "maturity": "Established",
        "evidence": "Local test",
        "priority": "Normal",
        "objective": "Verify that declared sources and toolchain generate the expected firmware artifact inventory and checksums reproducibly.",
        "acceptance": "A non-mutating test compares the expected board, toolchain, artifact names and CRC inventory; public documentation states the supported matrix.",
    },
    {
        "title": "Harden Android update verification tests",
        "repository": "HYDRA-UMC-ANDROID-CONTROL",
        "family": "Applications",
        "maturity": "Established",
        "evidence": "Local test",
        "priority": "High",
        "objective": "Cover the complete update decision path without installing an APK during automated tests.",
        "acceptance": "Tests cover downgrade, invalid hash, unexpected signing certificate and user cancellation; documentation distinguishes download, verification and Android-confirmed installation.",
    },
    {
        "title": "Version the ROS2 interface plan and compatibility fixture",
        "repository": "HYDRA-UMC-BRIDGE-ROS2",
        "family": "External Automation Bridges",
        "maturity": "Functional",
        "evidence": "Local test",
        "priority": "High",
        "objective": "Freeze a versioned software-only plan for ROS2 topics, services, actions and expected QoS semantics.",
        "acceptance": "A JSON fixture and inverse-compatibility test prevent unreviewed topic, service, action or QoS changes before a real ROS2 adapter is introduced.",
    },
    {
        "title": "Fuzz OpenPnP profile parsing without machine I/O",
        "repository": "HYDRA-UMC-BRIDGE-OPENPNP",
        "family": "External Automation Bridges",
        "maturity": "Functional",
        "evidence": "Local test",
        "priority": "High",
        "objective": "Harden machine XML and board-identity parsing against malformed or oversized local input.",
        "acceptance": "Deterministic malformed-input fixtures prove that no recipe or batch data is leaked and no machine I/O is attempted.",
    },
    {
        "title": "Fail-safe GRBL parsing and offline evidence schema",
        "repository": "HYDRA-UMC-BRIDGE-CNC",
        "family": "External Automation Bridges",
        "maturity": "Functional",
        "evidence": "Local test",
        "priority": "High",
        "objective": "Make ambiguous, truncated and noisy GRBL responses fail safe in the CNC bridge.",
        "acceptance": "Fixtures prove that E-STOP and door state are never inferred from ambiguous text; a public JSON schema defines redacted offline evidence.",
    },
    {
        "title": "Add stale-interlock fixtures to the laser bridge",
        "repository": "HYDRA-UMC-BRIDGE-LASER",
        "family": "External Automation Bridges",
        "maturity": "Functional",
        "evidence": "Local test",
        "priority": "High",
        "objective": "Validate malformed, expired and incomplete safety-state input before any future laser integration.",
        "acceptance": "Fixtures cover key, enclosure and interlock expiry or invalid types; tests document that this bridge cannot arm, fire or alter guards.",
    },
    {
        "title": "Bound Printer3D slicer and Moonraker parsing",
        "repository": "HYDRA-UMC-BRIDGE-PRINTER3D",
        "family": "External Automation Bridges",
        "maturity": "Functional",
        "evidence": "Local test",
        "priority": "Normal",
        "objective": "Apply explicit size and time limits to slicer artefacts and Moonraker status parsing.",
        "acceptance": "Tests reject corrupt binary input, incomplete /printer/info responses and unknown API versions without executing G-code.",
    },
    {
        "title": "Sanitize untrusted content in Dashboard AI",
        "repository": "HYDRA-UMC-DASHBOARD-AI",
        "family": "Vision & AI",
        "maturity": "Functional",
        "evidence": "Local test",
        "priority": "Normal",
        "objective": "Ensure untrusted text and metadata cannot alter dashboard rendering or leave the intended trust boundary.",
        "acceptance": "Sanitization tests cover hostile content; public documentation states what data may remain on a LAN and what must never be exported.",
    },
    {
        "title": "Test Datalake ordering, deduplication and retention",
        "repository": "HYDRA-UMC-DATALAKE",
        "family": "SDK & Server",
        "maturity": "Functional",
        "evidence": "Local test",
        "priority": "Normal",
        "objective": "Exercise event ordering, duplicate delivery and retention policy with synthetic but realistic data volumes.",
        "acceptance": "Versioned event-schema fixtures cover out-of-order and duplicate events without using any production telemetry.",
    },
    {
        "title": "Define Cognitive Node inference budgets and cancellation",
        "repository": "HYDRA-UMC-COGNITIVE-NODE",
        "family": "Vision & AI",
        "maturity": "Functional",
        "evidence": "Local test",
        "priority": "Normal",
        "objective": "Bound inference time and resource cost and define deterministic behaviour for cancellation, timeout and non-structured model output.",
        "acceptance": "Local tests prove cancellation and timeout paths return a bounded, structured failure without issuing physical commands.",
    },
    {
        "title": "Prove industrial gateway reconnect idempotence",
        "repository": "HYDRA-UMC-GATEWAY-INDUSTRIAL",
        "family": "SDK & Server",
        "maturity": "Functional",
        "evidence": "Local test",
        "priority": "Normal",
        "objective": "Prevent duplicate command semantics during reconnect, back-pressure and retry handling.",
        "acceptance": "Tests cover duplicate messages, reconnection and queue pressure; the public contract defines idempotency behaviour for retries.",
    },
    {
        "title": "Harden MQTT broker ACL and slow-client behaviour",
        "repository": "HYDRA-UMC-MQTT-BROKER",
        "family": "SDK & Server",
        "maturity": "Functional",
        "evidence": "Local test",
        "priority": "Normal",
        "objective": "Validate topic ACLs, oversized payload handling and client back-pressure deterministically.",
        "acceptance": "Tests cover denied topics, large payloads and slow consumers; public documentation defines QoS, retention and credential policy.",
    },
    {
        "title": "Expand HIL transport ordering and cancellation tests",
        "repository": "HYDRA-UMC-HIL-BRIDGE",
        "family": "Robotics & Simulation",
        "maturity": "Functional",
        "evidence": "Local test",
        "priority": "Normal",
        "objective": "Strengthen deterministic simulation transport coverage before any hardware-in-the-loop claim.",
        "acceptance": "Tests cover ordering, timeout, cancellation and transport failure; documentation states the evidence required for a real HIL validation.",
    },
)


def _item(
    title: str,
    repository: str,
    family: str,
    maturity: str,
    evidence: str,
    priority: str,
    objective: str,
    acceptance: str,
    status: str = "Backlog",
    hardware: str = "None",
    blocked_by: str = "None",
) -> dict:
    return {
        "title": title,
        "repository": repository,
        "family": family,
        "maturity": maturity,
        "evidence": evidence,
        "priority": priority,
        "objective": objective,
        "acceptance": acceptance,
        "status": status,
        "hardware": hardware,
        "blocked_by": blocked_by,
    }


# Work that has shipped, kept on the board so the Roadmap shows what moved and
# not only what is left. Each one names what is now true, in the repositories
# listed.
DELIVERED_ITEMS = (
    _item(
        "Open machines and robots correctly assembled in Editor STL",
        "HYDRA-UMC-EDITOR-STL",
        "Applications",
        "Scaffolding",
        "Local test",
        "High",
        "Show CNC, laser, pick-and-place and robot models assembled at their home pose instead of as loose parts.",
        "Delivered: assembled view driven by the Suite kinematics, floating icon toolbar, per-part delete, right-button pan; checked against rendered views of the CNC, PnP and arms.",
        status="Done",
    ),
    _item(
        "Reproducible content hashes for image profiles",
        "HYDRA-UMC-OS-REBUILDER",
        "Platform Foundation",
        "Scaffolding",
        "Local test",
        "High",
        "Make two builds of one frozen profile record the same per-project content hash.",
        "Delivered: two real builds compared; only git metadata and bytecode caches differed and are now excluded, so every project hashes identically. Profiles can also pin the shared SDK commit.",
        status="Done",
    ),
    _item(
        "Build bridge projects into an image",
        "HYDRA-UMC-OS-REBUILDER + HYDRA-UMC-BRIDGE-AMR + HYDRA-UMC-BRIDGE-DROIDS",
        "Platform Foundation",
        "Scaffolding",
        "Local test",
        "High",
        "Let projects that depend on the shared SDK build inside the image chroot.",
        "Delivered: the SDK is provided inside the image before each project build; a real chroot build of two bridge projects completed.",
        status="Done",
    ),
    _item(
        "Explicit AMR state table and simulated AMR",
        "HYDRA-UMC-BRIDGE-AMR",
        "External Automation Bridges",
        "Established",
        "Simulator",
        "High",
        "State which order action is legal from which AMR state and rehearse whole jobs without a vehicle.",
        "Delivered: transition table, stop and recovery from every state, and a simulated AMR that imports no transport; covered by tests.",
        status="Done",
    ),
    _item(
        "Platform capability profiles and simulated droid",
        "HYDRA-UMC-BRIDGE-DROIDS",
        "External Automation Bridges",
        "Established",
        "Simulator",
        "High",
        "Refuse action triggers a platform cannot perform and rehearse jobs without real motion.",
        "Delivered: mobile-only and mobile-manipulator profiles, a stop that is never blocked, and a simulated droid with no transport; covered by tests.",
        status="Done",
    ),
    _item(
        "Split the server entry point and publish a route inventory",
        "HYDRA-UMC-SERVER",
        "SDK & Server",
        "Established",
        "Local test",
        "Normal",
        "Make the server easier to change and describe its routes in a machine-readable file.",
        "Delivered: camera, metrics, ecosystem, Bluetooth and upstream-relay code moved into modules; an OpenAPI document lists every route with its access level, status codes and the field names it reads, and the test run fails when it is stale.",
        status="Done",
    ),
    _item(
        "Record calibration provenance for anomaly verdicts",
        "HYDRA-UMC-ANOMALY-DETECTOR",
        "Vision & AI",
        "Established",
        "Local test",
        "Normal",
        "Make an alarm explainable and reproducible.",
        "Delivered: every verdict reports how many healthy windows the baseline was calibrated from; the numbers are persisted with the baseline.",
        status="Done",
    ),
    _item(
        "Name who ran a zone calibration",
        "HYDRA-UMC-SAFETY-ZONES",
        "Robotics & Simulation",
        "Established",
        "Local test",
        "High",
        "Show who calibrated a zone set when a stale calibration blocks the cell.",
        "Delivered: optional calibrated-by field, validated when present, named in the reason a stale calibration inhibits the cell.",
        status="Done",
    ),
    _item(
        "Keep the seven README translations in step",
        "Every repository (including HYDRA-UMC-DOCS-QA)",
        "Platform Foundation",
        "Established",
        "Local test",
        "Normal",
        "Catch a translation that drifts from the English original.",
        "Delivered: the shared check compares section structure and the set of external links across all seven languages; three bridge repositories that had drifted were brought up to date.",
        status="Done",
    ),
    _item(
        "Keep every repository's CI green",
        "Every repository",
        "Platform Foundation",
        "Established",
        "Local test",
        "High",
        "Find and fix failing workflows across the whole ecosystem.",
        "Delivered: a sweep of every repository's latest workflow runs, the causes fixed at the source, and a scan that reports zero failing workflows.",
        status="Done",
    ),
)

# Software work that is scoped and ready, or already being worked on.
NEXT_ITEMS = (
    _item(
        "Verify Editor STL's move gizmo and part colours on screen",
        "HYDRA-UMC-EDITOR-STL",
        "Applications",
        "Scaffolding",
        "Local test",
        "High",
        "Confirm the gizmo, the assembled view and per-part colours behave as designed in the real window, and make the gizmo move parts along the same axes the Fix button applies.",
        "A recorded walkthrough for one robot, one machine and one variant category; the gizmo axes match the applied transform.",
        status="In progress",
    ),
    _item(
        "Split the remaining server routes into modules",
        "HYDRA-UMC-SERVER",
        "SDK & Server",
        "Established",
        "Local test",
        "Normal",
        "Move the camera, robot and system routes out of the entry point, one group at a time.",
        "Each group registers through its own module; the whole contract suite passes unchanged after each move.",
        status="Ready",
    ),
    _item(
        "Describe request and response types in the route inventory",
        "HYDRA-UMC-SERVER + HYDRA-UMC-SDK",
        "SDK & Server",
        "Established",
        "Local test",
        "Normal",
        "Derive body and response schemas from real types instead of only field names.",
        "The generated OpenAPI document carries typed bodies for the write routes and is checked against the SDK fixtures.",
    ),
    _item("Separate telemetry, authorization and arming in the UAV bridge", "HYDRA-UMC-BRIDGE-UAV", "External Automation Bridges", "Established", "Simulator", "High",
          "Make states that must never be confused impossible to mix up with a real flight order.",
          "Delivered in code: single-use human confirmation, cell state read from settings and a heartbeat stop when the broker is lost. Open: the full state table against a simulated vehicle.",
          status="In progress"),
    _item(
        "Distinguish simulated, blocked and failed-delivery outcomes in the HIL bridge",
        "HYDRA-UMC-HIL-BRIDGE",
        "Robotics & Simulation",
        "Established",
        "Local test",
        "High",
        "Report which of the three happened on every public output and in the operational log.",
        "Three distinct result kinds, each with a test, and documentation of what each one means for a caller.",
    ),
    _item(
        "Prove restart-safe job execution in the dispatcher",
        "HYDRA-UMC-JOB-DISPATCHER",
        "SDK & Server",
        "Established",
        "Local test",
        "High",
        "Show that a job identity, its retries and a cancellation survive a restart without running an unsafe order twice.",
        "A restart test at every stage of a job; no order is executed twice and a cancelled job stays cancelled.",
    ),
    _item(
        "Persist orchestration state and cancellation across restarts",
        "HYDRA-UMC-ORCHESTRATOR",
        "SDK & Server",
        "Established",
        "Local test",
        "Normal",
        "Keep orchestration state and define what cancellation means after a restart.",
        "Restart tests for running, queued and cancelled work; documented cancellation semantics.",
    ),
    _item(
        "Publish a versioned connector schema and validator",
        "HYDRA-UMC-CONNECTOR-HUB",
        "Platform Foundation",
        "Scaffolding",
        "Local test",
        "High",
        "Describe connectors, pins, power and capabilities in one versioned schema and reject incompatible configurations before they reach a board or design tool.",
        "A schema with a compatibility fixture and a validator that refuses every incompatible combination in the fixture.",
    ),
    _item(
        "Define the incident contract for the local technician",
        "HYDRA-UMC-LOCAL-TECHNICIAN",
        "Vision & AI",
        "Scaffolding",
        "Local test",
        "Normal",
        "Fix the incident format, the minimum evidence, human approval and a diagnosis-only mode.",
        "A schema, a diagnosis-only default, and tests showing nothing is patched or updated without an approved, signed policy.",
    ),
    _item(
        "Split read, propose and execute permissions in the ops agent",
        "HYDRA-UMC-OPS-AGENT",
        "Vision & AI",
        "Scaffolding",
        "Local test",
        "Normal",
        "Limit the API to signed, approved, reversible plans with three separate permissions.",
        "Three permission levels enforced in the API and covered by tests; execution is refused for an unsigned or unapproved plan.",
        status="Blocked",
        blocked_by="Decision: which signing scheme the ecosystem adopts",
    ),
    _item(
        "Choose a shared signing scheme for releases",
        "HYDRA-UMC-UPDATER + HYDRA-UMC-ANDROID-CONTROL + HYDRA-UMC-OS-REBUILDER",
        "Platform Foundation",
        "Established",
        "Documentation",
        "High",
        "Pick one signing scheme (for example minisign or GPG) for release artefacts and image profiles.",
        "A written decision, the key-handling procedure, and a first artefact verified by the updater.",
        status="Blocked",
        blocked_by="Decision: signing scheme and key custody",
    ),
    _item("Define the development API, local authentication and plugin lifecycle", "HYDRA-UMC-DEV-SERVER", "Platform Foundation", "Scaffolding", "Local test", "Low",
          "Turn the development host into a documented service with local authentication and a plugin lifecycle.",
          "Delivered in code: a plugin registry with approval by digest and a separate process, with tests of its limits. Open: the full API description and the install and remove test.",
          status="In progress"),
    _item(
        "Restrict automatic repairs to reversible steps",
        "HYDRA-UMC-NODE-HEALING",
        "Platform Foundation",
        "Established",
        "Local test",
        "Normal",
        "Record a rollback decision before any repair runs and refuse steps that cannot be undone.",
        "Tests show each automatic step has a recorded rollback and an irreversible step is refused.",
    ),
    _item(
        "State frames, limits and rejection reasons in path planning",
        "HYDRA-UMC-PATH-PLANNER-3D",
        "Robotics & Simulation",
        "Established",
        "Local test",
        "Normal",
        "Make reference frames and kinematic limits explicit and say why a trajectory was rejected.",
        "Every rejection carries a machine-readable reason; frames and limits are part of the request and documented.",
    ),
    _item(
        "Version the physical parameters of the replica",
        "HYDRA-UMC-PHYSICS-REPLICA",
        "Robotics & Simulation",
        "Established",
        "Local test",
        "Low",
        "Present the replica as an estimate until calibration and bench evidence exist.",
        "Parameters carry a version; outputs are labelled as estimates; the calibration procedure is documented.",
    ),
    _item(
        "Add source, interval and version to every production report",
        "HYDRA-UMC-PRODUCTION-REPORTS",
        "SDK & Server",
        "Established",
        "Local test",
        "Low",
        "Make each report traceable to the data it was built from.",
        "Reports and exports include the source, the time window and the source version; covered by tests.",
    ),
    _item(
        "Normalize sample quality and stale state in the MTConnect adapter",
        "HYDRA-UMC-MTCONNECT-ADAPTER",
        "SDK & Server",
        "Established",
        "Local test",
        "Normal",
        "Give every sample an origin and quality, back off polling and mark stale values.",
        "Fixtures for good, missing and stale data; documented back-off; no value is shown as fresh after its source stops.",
    ),
    _item(
        "Build the per-robot OPC UA tree from live server state",
        "HYDRA-UMC-OPCUA-SERVER",
        "SDK & Server",
        "Established",
        "Local test",
        "Normal",
        "Replace the fixed placeholder tree with one generated from the server's robot state.",
        "Nodes appear and disappear with the robots; no dangerous write node is published; covered by a client test.",
    ),
    _item(
        "Bind each detection model to a runtime, checksum and accelerator class",
        "HYDRA-UMC-DETECTION-HEF + URTC-VISION-TOOL + HYDRA-UMC-VISION-NODE",
        "Vision & AI",
        "Established",
        "Local test",
        "Normal",
        "Show model, runtime version, checksum and accelerator class together, with a clear message when the device or model is invalid.",
        "One compatibility record per model checked before inference starts; tests for a missing device and a corrupt model.",
    ),
    _item(
        "Separate interpretation, proposal and authorization for language-driven actions",
        "HYDRA-UMC-VLA-ENGINE + HYDRA-UMC-SEMANTIC-PLANNER + HYDRA-UMC-VOICE-UI",
        "Vision & AI",
        "Established",
        "Local test",
        "High",
        "Require approval, cost limits and an explanation before a language-derived plan reaches an executor, with immediate cancellation and a trace per order.",
        "A three-stage flow with tests: nothing executes without an approval record, cancellation is immediate, every order has a trace. The released action engine can also attach a shared proof to a confirmation and accept an approval only once, both off by default.",
    ),
    _item(
        "Reject visual-servoing commands built on stale calibration",
        "HYDRA-UMC-VISUAL-SERVOING-API",
        "Vision & AI",
        "Established",
        "Local test",
        "High",
        "Version the coordinate transforms and refuse commands when the camera, target or calibration is out of date.",
        "Versioned transforms; tests refusing a stale calibration, a missing camera and an expired target.",
    ),
    _item(
        "Make telemetry back-pressure and drop policy explicit",
        "HYDRA-UMC-TELEMETRY-COLLECTOR",
        "SDK & Server",
        "Established",
        "Local test",
        "Normal",
        "Bound the buffer and drop lower-priority data first so telemetry can never slow a control path.",
        "A documented buffer limit and priority policy, with a load test showing control-path latency is unaffected.",
    ),
    _item(
        "Expose conflicts and sync age in the swarm sync",
        "HYDRA-UMC-SWARM-SYNC",
        "SDK & Server",
        "Established",
        "Local test",
        "Low",
        "Report conflicts, the winning writer and how old the last sync is as operational evidence.",
        "Conflict and age fields in the public status output, covered by a two-node test.",
    ),
    _item(
        "Make synthetic datasets reproducible and auditable",
        "HYDRA-UMC-SYNTHETIC-DATA-GEN",
        "Vision & AI",
        "Established",
        "Local test",
        "Low",
        "Store seed, configuration and asset provenance with each generated set.",
        "The same seed and configuration regenerate an identical set; the manifest records every asset's source and licence.",
    ),
    _item(
        "Guarantee stable JSON output and a non-interactive mode in the CLI",
        "HYDRA-UMC-TOOL-CLI",
        "Platform Foundation",
        "Established",
        "Local test",
        "Low",
        "Keep machine-readable output stable and never prompt for credentials in a log.",
        "A JSON output contract with a snapshot test and a non-interactive flag that fails instead of prompting.",
    ),
    _item(
        "Make the twin's compose file runnable or clearly a plan",
        "HYDRA-UMC-TWIN",
        "Robotics & Simulation",
        "Established",
        "Local test",
        "Normal",
        "Give every service in the compose file a real image definition, or mark the file as a non-runnable plan.",
        "`docker compose config` passes in CI and each service has a start command, or the file is documented as a plan.",
    ),
    _item(
        "Make the updater transactional",
        "HYDRA-UMC-UPDATER",
        "Applications",
        "Established",
        "Local test",
        "High",
        "Make download, validation, installation and rollback one transaction that leaves evidence of the hash, version before and version applied.",
        "Failure injection at each step leaves the previous version running; an evidence record is written for every attempt.",
    ),
    _item(
        "Show each child's state and version in the Suite launcher",
        "HYDRA-UMC-SUITE",
        "Applications",
        "Established",
        "Local test",
        "Normal",
        "Show state, version, start-up failures and recovery for every child, without treating an active launcher as a healthy service.",
        "A status view driven by each child's own health check; tests for a child that starts and then fails.",
    ),
    _item(
        "Show connection, companion version and server heartbeat before offering a critical action on the watch",
        "HYDRA-UMC-WATCH",
        "Applications",
        "Established",
        "Local test",
        "Normal",
        "Make the watch hide critical actions until the connection, companion version and heartbeat are confirmed.",
        "Tests for a lost connection, an old companion and a missing heartbeat, each hiding the critical action.",
    ),
    _item(
        "Define offline, loading and error states per device in Web Studio",
        "URTC-WEB-STUDIO",
        "URTC",
        "Established",
        "Local test",
        "Normal",
        "Keep configuration changes only after the server confirms them and show a state for every device.",
        "A state model with tests for each state and a change that is rolled back when the server refuses it.",
    ),
    _item(
        "Record adapter, firmware, bus and log artefact for every tester result",
        "URTC-TESTER",
        "URTC",
        "Established",
        "Local test",
        "Normal",
        "Make a PASS reproducible away from the computer that produced it.",
        "Each result stores the adapter, firmware, bus, outcome and log artefact; the record is exportable.",
    ),
    _item(
        "Verify target identity and firmware hash before declaring a flash successful",
        "URTC-FLASHER",
        "URTC",
        "Established",
        "Local test",
        "High",
        "Refuse to report success unless the target identity and firmware hash match.",
        "Tests for a wrong target and a wrong hash; a recovery procedure is documented for an interrupted flash.",
    ),
)

NEXT_ITEMS = NEXT_ITEMS + (
    _item(
        "Keep visual simulation apart from confirmation of real motion in Studio",
        "HYDRA-UMC-STUDIO",
        "Applications",
        "Established",
        "Local test",
        "High",
        "Make it impossible to read a simulated pose as a confirmed machine movement.",
        "Every motion control shows whether the pose is simulated or confirmed by the machine; tests cover both states.",
    ),
    _item(
        "Write a display compatibility matrix for the touch panel",
        "HYDRA-UMC-DSI",
        "Applications",
        "Established",
        "Documentation",
        "Low",
        "Document supported panels, orientation, refresh rate and the start-up sequence as a matrix to be filled in on hardware.",
        "A matrix in the documentation with every cell marked as measured or not yet measured.",
    ),
    _item(
        "Validate limits, axes, basic collisions and mesh paths when saving a URDF",
        "HYDRA-UMC-EDITOR-URDF",
        "Applications",
        "Established",
        "Local test",
        "Normal",
        "Refuse to save a model with impossible limits, unnormalized axes, colliding links or a missing mesh.",
        "A validator with one failing fixture per rule and a save that reports the first failure.",
    ),
    _item(
        "Show delivered, ready, blocked and hardware work on the Roadmap",
        "JuanenRac",
        "Platform Foundation",
        "Established",
        "Documentation",
        "Normal",
        "Make the Roadmap show what has moved and what is waiting, not only a backlog.",
        "Delivered: the seed carries a status, a hardware dependency and a blocker per item, and a re-run never moves a card that was moved by hand.",
        status="Done",
    ),
)

# Work that cannot be finished without hardware, an external tool or a person's
# decision. It stays visible so it is not forgotten and is never marked done on
# software evidence alone.
HARDWARE_ITEMS = (
    _item(
        "Bench-validate FDCAN, SPI and watchdog start-up",
        "HYDRA-UMC + URTC",
        "Platform Foundation",
        "Functional",
        "MCU",
        "High",
        "Turn the provisional clock, FDCAN check, SPI mode and watchdog timing into measured behaviour.",
        "A bench record for each path with the board, firmware version and measured values.",
        hardware="MCU",
    ),
    _item(
        "Validate the Hailo runtime path on the CM5",
        "HYDRA-UMC-DETECTION-HEF + HYDRA-UMC-VISION-NODE + HYDRA-UMC-VISION-STREAMER",
        "Vision & AI",
        "Established",
        "CM5",
        "High",
        "Run the accelerator wrappers against a real Hailo device.",
        "A recorded run with runtime version, model checksum and measured latency.",
        hardware="Vision/Hailo",
    ),
    _item(
        "Bring up the smart rack board and its presence sensors",
        "URTC-SMART-RACK",
        "URTC",
        "Established",
        "MCU",
        "Normal",
        "Replace simulated presence readings with a physical board.",
        "A bench record of the presence lines, tool identity and inventory limits on the first board.",
        hardware="MCU",
    ),
    _item(
        "Validate the legged-robot bridge against a real platform",
        "HYDRA-UMC-BRIDGE-DROIDS",
        "External Automation Bridges",
        "Established",
        "External machine",
        "Normal",
        "Exercise stand, sit, walk and hold against a real robot.",
        "A recorded session showing each action, the stop, and the refusal of an unsupported action.",
        hardware="Robot/actuator",
    ),
    _item(
        "Validate zone geometry and calibration on a physical cell",
        "HYDRA-UMC-SAFETY-ZONES + HYDRA-UMC-VISION-STREAMER",
        "Robotics & Simulation",
        "Established",
        "Safety validation",
        "Critical",
        "Confirm that a calibrated zone actually protects the space it describes.",
        "A safety validation record with the calibration, the measured coverage and an independent reviewer.",
        hardware="Robot/actuator",
    ),
    _item(
        "Rotate the IP camera administrator password",
        "HYDRA-UMC-SERVER + HYDRA-UMC-VISION-STREAMER",
        "Vision & AI",
        "Established",
        "External machine",
        "High",
        "Change the camera password without leaving the cameras unmanaged.",
        "The new password works on all four cameras and is stored only in the server's protected configuration.",
        status="Blocked",
        hardware="External machine",
        blocked_by="Needs the exact management command captured from the cameras' own app",
    ),
    _item(
        "Flash and first-boot a built image on a real CM5",
        "HYDRA-UMC-OS-REBUILDER + HYDRA-UMC-OS",
        "Platform Foundation",
        "Scaffolding",
        "CM5",
        "High",
        "Boot an image built from a frozen profile and check that every installed service starts.",
        "A recorded boot with the profile name, the installed versions and a health report.",
        hardware="CM5",
    ),
    _item(
        "Bench-test the laser interlock chain",
        "HYDRA-UMC-BRIDGE-LASER",
        "External Automation Bridges",
        "Established",
        "Safety validation",
        "Critical",
        "Prove key, door, extraction and alarm behave as the state machine says.",
        "A safety validation record for each interlock with an independent reviewer; nothing is armed by software.",
        hardware="External machine",
    ),
    _item(
        "Build and test the iOS control app",
        "HYDRA-UMC-IOS-CONTROL",
        "Applications",
        "Established",
        "Local test",
        "Normal",
        "Cover the native gaps (Bluetooth, notifications, widget, picture in picture) and confirm distribution.",
        "A build on a Mac, the native features exercised on a device, and the distribution route documented.",
        status="Blocked",
        blocked_by="Needs a Mac with Xcode and an iPhone",
    ),
)

# The state of the board after the latest round: what shipped, what is waiting for something outside the code, and the one open investigation.
CURRENT_ITEMS = (
    _item("Shared documentation and README parity checks in every repository", "HYDRA-UMC-SDK + every repository", "Platform Foundation", "Established", "Local test", "Normal",
          "One canonical documentation-policy check and one README translation-parity check, used by the CI of every repository, also rejecting internal codes and private links in public files.",
          "A change that breaks the policy fails the CI of the repository it touches; the checks live in one place.", status="Done"),
    _item("Every repository describes itself in its own manifest", "HYDRA-UMC-UPDATER + HYDRA-UMC", "Platform Foundation", "Established", "Local test", "Normal",
          "The dashboard and the updater have no catalogue of projects: each repository publishes its manifest and is found by it.",
          "A new repository with a manifest appears on the dashboard without editing anything else.", status="Done"),
    _item("Reproducible profile builds of the operating system image", "HYDRA-UMC-OS", "Platform Foundation", "Established", "CM5", "Normal",
          "Two builds of the same frozen commit still differ; the cause is not found yet (candidates: timestamps in package metadata, installation order, variable permissions or users).",
          "Two builds of the same commit give identical results, or the remaining differences are listed and justified.", hardware="CM5"),
    _item("Operations agent: a real diagnosis with a language model", "HYDRA-UMC-OPS-AGENT", "Vision & AI", "Functional", "Local test", "Low",
          "Run the diagnosis against a real model provider and record what it proposes for a real fault.",
          "A recorded run, with the human-approval step intact.", status="Blocked", blocked_by="Needs an API key for a model provider"),
    _item("Operations agent: a real network between its two roles", "HYDRA-UMC-OPS-AGENT", "Platform Foundation", "Functional", "Local test", "Low",
          "Today the edge and the control-plane roles exchange a snapshot file; a network transport needs two real hosts.",
          "The same exchange over the network between two machines, with the same checks.", status="Blocked", blocked_by="Needs two real hosts"),
)

# The strategy for the shared base, wave by wave (tools and CI, contracts and tests, signed packages, agent and security, clients, firmware), what has already
# shipped on the real CM5, and what has never met real hardware. Nothing here claims a hardware result: the items that need a board or a machine are Blocked and name it.
WAVE_ITEMS = (
    # ---- wave 0 and 1: one set of tools ----
    _item("Pin the shared SDK by tag in every repository", "HYDRA-UMC-SDK + every repository", "Platform Foundation", "Established", "Local test", "Normal",
          "Repositories that depend on the shared SDK follow its latest commit; pin each one to a tagged version and report the drift.",
          "Every dependent repository names an SDK tag, and a script lists the ones that do not."),
    _item("One tool-sync mechanism in the SDK with a check mode", "HYDRA-UMC-SDK + every repository", "Platform Foundation", "Established", "Local test", "High",
          "Version tools, documentation policy and README parity each have a sync script, and the copies of the validation script differ between repositories; one command should sync them all and `--check` should fail on drift.",
          "A pilot of three repositories, then batches of ten, each with the check green and the CI green."),
    _item("A single build dispatcher whose builds never change the version", "HYDRA-UMC + every repository", "Platform Foundation", "Established", "Local test", "High",
          "The build scripts of many repositories raise the version on every run, so a build is not repeatable; building and raising the version should be two steps.",
          "One dispatcher builds any repository, building leaves the version untouched and an explicit command raises it."),
    # ---- wave 2: contracts and tests ----
    _item("Generated client types from the contracts", "HYDRA-UMC-SDK + HYDRA-UMC-STUDIO + HYDRA-UMC-ANDROID-CONTROL + HYDRA-UMC-IOS-CONTROL", "SDK & Server", "Established", "Local test", "Normal",
          "The TypeScript, Kotlin and Dart clients write their types by hand; generate them from the SDK schemas and the typed route description.",
          "A changed schema regenerates the types and a stale type fails the build of each client."),
    _item("Measure test coverage and set a floor in every repository", "HYDRA-UMC-DOCS + every repository", "Platform Foundation", "Established", "Local test", "Normal",
          "Coverage is measured in a few repositories only; measure it in the nightly run everywhere.",
          "Delivered in many repositories: coverage measured on every change with a floor. Open: the repositories still without one.",
          status="In progress"),
    _item("Host tests for the STM32 bootloaders and a nightly integration bench", "HYDRA-UMC + HYDRA-UMC-SDK", "Platform Foundation", "Functional", "Local test", "High",
          "The bootloaders compile and link but only their helper logic is tested on a computer; run their logic on the host and bring up the server, a client and a simulated controller together every night.",
          "Delivered: host tests of the flash and update paths of the bootloaders. Open: the nightly bench that starts the server, a client and a simulated controller together.",
          status="In progress"),
    # ---- wave 3: signed packages ----
    _item("Signed packages for every CM5 component", "HYDRA-UMC-UPDATER + HYDRA-UMC-OS + HYDRA-UMC-SERVER + HYDRA-UMC-STUDIO", "Platform Foundation", "Scaffolding", "Local test", "High",
          "The release key exists; each component should be published as an archive with a checksum and a detached Ed25519 signature, and the update manifest signed instead of carrying a SHA-256 only. The packaging tool now gives identical bytes from the same commit (tested) and a workflow builds the archives in Actions; the update manifest accepts an optional signature, key id, minimum bootloader and target.",
          "A component is packaged, signed and verified by the updater with the pinned key; an altered archive, a wrong key and a downgrade are refused. Not done yet: publishing the signed archives with each release and installing one on the CM5 through the updater."),
    # ---- wave 4: the CM5 update agent and security ----
    _item("Maintenance agent and Updates panel for the CM5", "HYDRA-UMC-OS + HYDRA-UMC-SERVER + HYDRA-UMC-STUDIO + HYDRA-UMC-SUITE", "Platform Foundation", "Scaffolding", "Local test", "High",
          "A privileged helper on the CM5 that installs signed packages, with routes in the server and an Updates panel in Studio, release notes first and a rollback that has been rehearsed.",
          "A component is updated and rolled back from Studio on the CM5 with the owner present, in a parallel directory first.",
          hardware="CM5"),
    _item("Two-factor sign-in and a list of sessions", "HYDRA-UMC-SERVER + HYDRA-UMC-STUDIO + HYDRA-UMC-ANDROID-CONTROL", "SDK & Server", "Functional", "Local test", "High",
          "Sign-in has a token with refresh and a lock after failures; add a second factor, a list of sessions an administrator can end, and a limit per source.",
          "Delivered in code: a second factor with recovery codes in the server and its screen in the Android app. Open: the list of sessions in every client and a try on a real phone.",
          status="In progress"),
    _item("Guided remote access, an own certificate authority for the broker, a firewall and an encrypted backup", "HYDRA-UMC-MQTT-BROKER + HYDRA-UMC-OS + HYDRA-UMC-SERVER", "Platform Foundation", "Scaffolding", "Local test", "Normal",
          "TLS for the broker exists and is optional; add a script that creates its own authority, a guided way to reach the CM5 from outside, a firewall profile and an encrypted backup with a restore test.",
          "Each piece has an install and a removal path, a restore from the backup works, and a firewall rule that is not confirmed is removed again.",
          hardware="CM5"),
    _item("History of connections and system events", "HYDRA-UMC-SERVER + HYDRA-UMC-STUDIO + HYDRA-UMC-ANDROID-CONTROL", "SDK & Server", "Functional", "Local test", "Normal",
          "Record who connects, from where and when, and what happened to the system, in one contract the clients read; never a password, token or PIN.",
          "A history view with tabs and filters in Studio and on the phone, and tests that nothing secret is recorded."),
    _item("Health report of each robot and service", "HYDRA-UMC-SERVER + HYDRA-UMC-SDK + HYDRA-UMC-STUDIO", "SDK & Server", "Functional", "Local test", "Normal",
          "Uptime, reset cause, CAN errors, temperature, link and version per robot and per service, with warnings in the server and a card in Studio.",
          "A contract with conformance fixtures, warnings raised from stale or bad reports, and the card in Studio."),
    _item("Install the industrial gateway stack on the CM5", "HYDRA-UMC-GATEWAY-INDUSTRIAL + HYDRA-UMC-OS", "Platform Foundation", "Functional", "CM5", "Normal",
          "The installer for the container stack would change the secrets of the services that already run, so it was left out of the last deployment.",
          "The stack is installed with the existing secrets kept, the services are healthy after a reboot and the previous state can be restored.",
          status="Blocked", hardware="CM5", blocked_by="Decision: the installer would change the secrets of the running stack"),
    # ---- wave 5: clients ----
    _item("Bring Studio's panels to the level of the sibling Studio", "HYDRA-UMC-STUDIO + HYDRA-UMC-SUITE", "Applications", "Functional", "Local test", "Normal",
          "Updates, security, history, preferences, notifications, installation export and guided tours, with the Suite following Studio instead of duplicating it.",
          "Each panel exists in Studio with tests in the eight languages, and the Suite reuses it."),
    _item("A shared client package for the phone, tablet and touch-panel apps", "HYDRA-UMC-ANDROID-CONTROL + HYDRA-UMC-IOS-CONTROL + HYDRA-UMC-DSI + HYDRA-UMC-WATCH", "Applications", "Established", "Local test", "Normal",
          "The iOS and touch-panel apps share most of their files by name; move the connection, state and command code into one package.",
          "One package used by the apps, with the existing tests passing unchanged."),
    _item("Tell every app when a newer signed version exists", "HYDRA-UMC-STUDIO + HYDRA-UMC-SUITE + HYDRA-UMC-DSI + HYDRA-UMC-WATCH + HYDRA-UMC-EDITOR-STL + HYDRA-UMC-EDITOR-URDF", "Applications", "Established", "Local test", "Low",
          "Several apps never learn about a new release; the CM5 agent updates Studio and the touch panel, the updater the desktop editors, and the watch follows the phone app.",
          "Each app shows a newer version only when its signature verifies, and never installs during an operation. Released so far: Studio and the Suite say that a newer release exists. Open: the other apps and the checks on real devices."),
    _item("Record the evidence per repository in its manifest and require it in the CI", "HYDRA-UMC-SDK + HYDRA-UMC-DOCS + every repository", "Platform Foundation", "Established", "Documentation", "Normal",
          "Maturity levels already follow the evidence; the manifest should also say what the evidence is, and the shared validation should refuse a level without it.",
          "A manifest field for the evidence, a check that a level above functional names it, and every repository filled in."),
    # ---- wave 6: firmware, safety and the real machines (nothing of this has met hardware) ----
    _item("A shared firmware base for the STM32 boards, with a check", "HYDRA-UMC", "Platform Foundation", "Scaffolding", "Local test", "Normal",
          "The G474, H745 CM7 and CM4 programs repeat shared code; keep one copy and fail the build when a copy drifts.",
          "The shared code is kept once and synchronised, and the check runs in the CI.", hardware="MCU"),
    _item("Ed25519 firmware signing in the STM32 bootloaders, with a transition period", "HYDRA-UMC", "Platform Foundation", "Functional", "Local test", "High",
          "The bootloaders verify an Ed25519 signature against a table of trusted keys, with a signed anti-rollback counter kept in an append-only log. The three bootloaders build for the MCU in the CI and the host tests cover a bad signature, an old counter and a power cut in the log.",
          "An image with a bad signature is refused on a board, a signed one is accepted, an old counter is refused and a recovery path over the debug port is rehearsed. Only the software and the host tests exist; no board has run it.",
          status="Blocked", hardware="MCU", blocked_by="The signed firmware release is published; flashing it on a populated board for the bench test is still missing, the software and host tests are done"),
    _item("Health of the robot node: uptime, reset cause, CAN errors, temperature", "HYDRA-UMC", "Platform Foundation", "Scaffolding", "Documentation", "Normal",
          "The controller boards should report their own health to the server over the existing links.",
          "A health frame sent by a board, read by the server and shown in Studio.",
          status="Blocked", hardware="MCU", blocked_by="Needs a populated controller board"),
    _item("Emergency stop path, software limits and safety interlocks", "HYDRA-UMC + HYDRA-UMC-BRIDGE-CNC + HYDRA-UMC-BRIDGE-LASER + HYDRA-UMC-SAFETY-ZONES", "Robotics & Simulation", "Scaffolding", "Safety validation", "Critical",
          "The controller firmware now has, in software and tested on the host only, a stop category per axis (immediate cut of the driver enable by default, set in the machine configuration), a normally-closed stop input with debounce and a stop frame on the CAN bus; the first of the two that fires latches. The global stop still reaches the server state; the limits and the interlocks are not built, so nothing may rely on any of it.",
          "A safety validation record for each path with an independent reviewer; nothing is armed by software alone. Nothing here has run on a populated board.",
          status="Blocked", hardware="Robot/actuator", blocked_by="Written in software and firmware (including a physical stop input read from the machine file) and tested on the host only; needs a populated board and an independent safety review"),
    _item("Real six-axis motion generation on the controller boards", "HYDRA-UMC", "Robotics & Simulation", "Scaffolding", "MCU", "High",
          "The README describes the design; real six-axis motion and S-curve profiles are not written, and the H745 CM7 program is a smoke-test stub.",
          "Motion measured on a board with the firmware version and the measured values recorded.",
          status="Blocked", hardware="MCU", blocked_by="Not written, and needs populated boards"),
    _item("Run each bridge against its real machine", "HYDRA-UMC-BRIDGE-CNC + HYDRA-UMC-BRIDGE-LASER + HYDRA-UMC-BRIDGE-OPENPNP + HYDRA-UMC-BRIDGE-PRINTER3D + HYDRA-UMC-BRIDGE-ROS2 + HYDRA-UMC-BRIDGE-AMR + HYDRA-UMC-BRIDGE-DROIDS + HYDRA-UMC-BRIDGE-UAV", "External Automation Bridges", "Functional", "External machine", "High",
          "All the bridges are functional and tested against fakes and emulators; none has touched a real machine, broker or controller.",
          "A recorded session per bridge showing each action, the stop and the refusal of what is not allowed.",
          status="Blocked", hardware="External machine", blocked_by="Needs the real machines; none has been connected"),
    _item("Keep the overlapping repositories separate and share code instead", "HYDRA-UMC-STUDIO + HYDRA-UMC-SUITE + HYDRA-UMC-IOS-CONTROL + HYDRA-UMC-DSI + HYDRA-UMC-DEV-SERVER + HYDRA-UMC-UPDATER + ELECTRO-HOBBY-3D-UPDATER", "Platform Foundation", "Established", "Documentation", "Low",
          "Some repositories do the same job (the two desktop clients, the two mobile clients, four updaters). The decision is that no repository is merged or archived; what they have in common moves into the SDK and shared packages instead.",
          "Delivered: the decision is taken and recorded; the shared code continues in the SDK and the shared packages, and no repository is merged or archived.",
          status="Done"),
    # ---- shipped (so the board shows what moved) ----
    _item("Deploy the ecosystem to the real CM5", "HYDRA-UMC-SERVER + HYDRA-UMC-OS + HYDRA-UMC-STUDIO", "Platform Foundation", "Functional", "CM5", "High",
          "Bring the server and its services on the owner's CM5 to the current versions, with a backup taken first.",
          "Delivered: the server and its services were updated on the real CM5 with backups kept beside them; the container gateway was left out on purpose.",
          status="Done", hardware="CM5"),
    _item("One-touch global STOP in every client", "HYDRA-UMC-SERVER + HYDRA-UMC-STUDIO + HYDRA-UMC-SUITE + HYDRA-UMC-ANDROID-CONTROL + HYDRA-UMC-IOS-CONTROL + HYDRA-UMC-DSI", "Applications", "Functional", "Local test", "High",
          "A stop of every robot and every valve and pump in one touch, whichever controller is selected, with a keyboard chord in Studio.",
          "Delivered: the server route stops every robot and switches the outputs off in its state; the clients call it and fall back to stopping robots one by one. The path from the server to a physical output is the unbuilt one.",
          status="Done"),
    _item("Maturity levels follow the evidence", "HYDRA-UMC-SDK + HYDRA-UMC-DOCS + every repository", "Platform Foundation", "Established", "Documentation", "Normal",
          "A level above functional needs a real run; repositories without one were lowered and the READMEs say what is only tested against fakes.",
          "Delivered: the levels were lowered where nothing ran on hardware, the definitions were corrected, and a claims check runs nightly.",
          status="Done"),
    _item("A documentation hub with a capability matrix and a threat model", "HYDRA-UMC-DOCS", "Platform Foundation", "Scaffolding", "Documentation", "Normal",
          "One place that says what each repository can do today, at which level of evidence, and what is trusted.",
          "Delivered: a capability matrix, a catalogue, a threat model, a publication check and a nightly comparison.",
          status="Done"),
    _item("A signed Android release and a sign-in loop fixed", "HYDRA-UMC-ANDROID-CONTROL", "Applications", "Functional", "Local test", "High",
          "Publish the app signed with its own key and stop the sign-in loop against an older server.",
          "Delivered: the release package is signed with the project's own key and the loop no longer repeats the sign-in.",
          status="Done"),
    _item("Share one updater core among the four updaters", "ELECTRO-HOBBY-3D-UPDATER + HYDRA-UMC-UPDATER + URTC-UPDATER + ARMOR-UPDATER", "Platform Foundation", "Established", "Local test", "Low",
          "Four updaters of similar size keep their own translations, catalogue and git code; one core with a catalogue per ecosystem would remove the copies. The first step is in: the names a family uses (user agent, environment variables, hidden files, state folder, manifest file) come from one profile class, the same file in three of the updaters with a test that pins its digest.",
          "One core used by the four, with each one's own tests passing unchanged. The updater is used daily, so the risk is high. The fourth updater is looked after separately and the rest of the core is not moved yet."),
    # ---- the state after the latest round ----
    _item("The safety zones publish a fault event when their state changes", "HYDRA-UMC-SAFETY-ZONES + HYDRA-UMC-SERVER + HYDRA-UMC-DOCS", "Robotics & Simulation", "Functional", "Local test", "Normal",
          "The safety zones publish a retained fault event on the broker when the safety state changes (inhibited as a warning, fault as an error, safe stop as critical, ready clears it), with the broker identity read from files, only on changes and with a minimum interval; it is off by default, only observes, and a broker that is down never changes or delays the verdict. The ops agent also hands the server the before and after of live HTTP and systemd incidents, not only manifest ones.",
          "Tested with a fake broker; documented. The JSON schema of the event is now a contract of the SDK and the server tells the kind of fingerprint apart. Open: a run against a real broker and the server, a switch in Studio and an emitter on the controller firmware.",
          status="In progress"),
)

# The state after the latest round of safety and installation decisions. Everything here is tested on a computer (or against fakes); none of it has met a physical machine.
LATEST_ITEMS = (
    _item("Visual servoing asks the safety zones before it moves", "HYDRA-UMC-VISUAL-SERVOING-API + HYDRA-UMC-SAFETY-ZONES", "Robotics & Simulation", "Functional", "Local test", "High",
          "A servo step is checked against the safety zones service, together with the age of the camera capture, before a motion is allowed; the check is a switch and it is configured in the service unit.",
          "Delivered in code: a step into a forbidden zone or from a stale capture is refused, with tests on both sides. Open: the service unit has to carry the address of the safety zones service by default, and nothing was run on a robot.",
          status="In progress"),
    _item("Approvals for language-driven actions are signed, expire and name the robot", "HYDRA-UMC-SEMANTIC-PLANNER + HYDRA-UMC-VLA-ENGINE + HYDRA-UMC-VOICE-UI + HYDRA-UMC-SERVER", "Vision & AI", "Functional", "Local test", "High",
          "An approval of an action proposed from language carries an HMAC, an expiry and the robot it is for, so it cannot be replayed on another robot or later; the risk table of the voice assistant is a configuration file.",
          "Delivered: a forged, expired or mismatched approval is refused in the tests of the planner, the VLA engine and the server. No robot was moved.", status="Done"),
    _item("Enable and disable a service from the server", "HYDRA-UMC-SERVER + HYDRA-UMC-SDK + HYDRA-UMC-STUDIO + HYDRA-UMC-SUITE", "SDK & Server", "Functional", "Local test", "Normal",
          "A contract and a route to switch a service on or off, and the same control in both desktop clients, with the state shown in the panels.",
          "Delivered: the contract is in the SDK with conformance vectors, the route is in the server and the clients call it. Not tried on the CM5 with the real units.", status="Done"),
    _item("TLS by default in new installations, with the choice kept in the settings", "HYDRA-UMC-SERVER + HYDRA-UMC-OS + HYDRA-UMC-STUDIO", "Platform Foundation", "Functional", "Local test", "High",
          "A fresh installation starts with TLS on and an existing one keeps its choice; the switch is in the settings of Studio.",
          "Delivered in code and tested for a fresh and an upgraded installation. Open: a fresh installation on the CM5 and the clients that trust its certificate.", status="In progress", hardware="CM5"),
    _item("The iOS and tablet apps trust a server certificate on first use and then pin it", "HYDRA-UMC-IOS-CONTROL + HYDRA-UMC-DSI", "Applications", "Functional", "Local test", "High",
          "Trust on first use with a visible fingerprint, a pin afterwards and a clear refusal when it changes.",
          "Delivered: the rules are unit tested in both apps. The screens have not run on a device.", status="Done"),
    _item("Orientation as quaternions and a shared Pose in the SDK", "HYDRA-UMC-SDK + HYDRA-UMC-VISUAL-SERVOING-API + HYDRA-UMC-VLA-ENGINE", "SDK & Server", "Established", "Local test", "Normal",
          "Angles and loose arrays gave frames that disagreed; a pose is a position in meters and a unit quaternion in a declared frame.",
          "Delivered: the Pose contract is in the SDK and the servoing and the VLA engine use quaternions. Open: the Go, Rust and TypeScript types of the SDK.", status="In progress"),
    _item("A stopped state that no job can start from", "HYDRA-UMC-SDK + HYDRA-UMC-SERVER + HYDRA-UMC-STUDIO", "Platform Foundation", "Functional", "Local test", "Normal",
          "A machine that is stopped stays stopped until an operator resets it; it is not idle.",
          "Delivered: the state is in the SDK, the server refuses jobs on it and the clients show it. Never seen on a real controller.", status="Done"),
    _item("One GRBL line shared by several clients, off by default", "HYDRA-UMC-BRIDGE-CNC", "External Automation Bridges", "Functional", "Local test", "Low",
          "A multiplexer lets more than one client talk to one GRBL controller without interleaving the commands; it is off unless it is switched on.",
          "Delivered: tested against a scripted line. Not tried on a real GRBL controller.", status="Done"),
    _item("Run the CM5 test bench end to end", "HYDRA-UMC-OS + HYDRA-UMC-SERVER + HYDRA-UMC-DOCS", "Platform Foundation", "Established", "CM5", "Normal",
          "The bench document lists what to run on the real CM5: the services, TLS, the multiplexer, the canary of the operations agent and the update paths. None of it has been run as a bench.",
          "A record per item with the versions and what was observed; a failure becomes a card.", hardware="CM5"),
)

# The developer node, the shared web kit and the shared meshes, and the server pieces that landed with them. Everything here is tested on a computer (or against fakes); none of it has met a physical machine.
RECENT_ITEMS = (
    _item("The developer node: evidence intake, repro cases, checkout cache and ecosystem CI, all closed by default", "HYDRA-UMC-DEVELOPER-NODE", "Platform Foundation", "Scaffolding", "Local test", "Normal",
          "A node for a development host that reads the evidence bundles of the local technician, keeps a cache of checkouts by revision, runs repro cases and the shared CI of a workspace only after a person approved the exact plan, and writes a status document.",
          "Delivered in code (first version): every part is off until switched on, every tuned value is in one configuration file, and the tests pass. It has not run on a real development host.", status="Done"),
    _item("Run the developer node on a real development host", "HYDRA-UMC-DEVELOPER-NODE + HYDRA-UMC-DEV-SERVER", "Platform Foundation", "Scaffolding", "Local test", "Normal",
          "Nothing of the node has run outside the tests: the bare mirror and the worktrees on a real disk, the approval at a terminal and the shared CI over a real workspace.",
          "A recorded run on one development host: an evidence bundle ingested, a repro case approved and run, a checkout cached and removed by the size limit, and the report of the shared CI."),
    _item("Show the status document of the developer node in Studio and the AI dashboard", "HYDRA-UMC-DEVELOPER-NODE + HYDRA-UMC-STUDIO + HYDRA-UMC-DASHBOARD-AI", "Applications", "Scaffolding", "Documentation", "Low",
          "The node writes a status document with the switches, the queue, the journal and the health; no client reads it yet.",
          "A panel that reads the document and shows the queue and the health, with tests in the eight languages."),
    _item("A shared TypeScript kit for the web clients: session, connection history, tours, preferences and an HTTP client", "HYDRA-UMC-STUDIO-KIT", "Applications", "Scaffolding", "Local test", "Normal",
          "One small package with no runtime dependencies for what the web clients repeat: the sign-in session, the connection history, guided tours, local preferences and an HTTP client with timeouts and bounded retries.",
          "Delivered (first version): the package builds and its tests pass against fakes for the network and the storage; it has not run inside a real browser or against the real server.", status="Done"),
    _item("Make Studio consume the shared web kit and try it in a browser", "HYDRA-UMC-STUDIO-KIT + HYDRA-UMC-STUDIO", "Applications", "Scaffolding", "Local test", "Normal",
          "Studio does not use the kit yet; the migration steps and how to check each one are written down.",
          "Studio uses the kit for its session and HTTP calls, its existing tests pass unchanged, and the sign-in, the history and a guided tour work in a real browser."),
    _item("Check the shared mesh package in a clean install of Studio and the Suite", "HYDRA-UMC-MESHES + HYDRA-UMC-STUDIO + HYDRA-UMC-SUITE", "Applications", "Functional", "Local test", "Low",
          "The meshes are published once as a release package with the SHA-256 of the archive and of each file; the repository holds only the manifest, and the CI checks that the manifest and the checksums agree. The download on demand and the refusal of a file that does not match have not been seen end to end.",
          "A clean install of each app downloads the package, shows the models, and refuses a package with one changed file, with the result recorded."),
    _item("The health of the whole ecosystem in one answer", "HYDRA-UMC-SERVER + HYDRA-UMC-SDK + HYDRA-UMC-STUDIO", "SDK & Server", "Functional", "Local test", "Normal",
          "One route lists every service that declares a port or a unit as ok, degraded, down or unknown, with a reason, its version against the version of its manifest, and when it was last heard; the last contact survives a restart.",
          "Delivered in code and tested; it is off until switched on. Not run against the full set of services on the CM5.", status="Done"),
    _item("Dead-man of the presence of the operator, off by default", "HYDRA-UMC-SERVER + HYDRA-UMC-WATCH", "Platform Foundation", "Functional", "Local test", "High",
          "When the numbered heartbeats of the watch stop, or the person says they left, the server acts on the robots that account holds; the heartbeat is authenticated and idempotent.",
          "Delivered in code, with tests for the heartbeat and for the stop of the beats. It has not been tried with a watch worn by a person or with a moving robot.", status="Done"),
    _item("The alarm of A.R.M.O.R. inhibits new starts in the safety zones, never stops a machine that runs", "HYDRA-UMC-SAFETY-ZONES", "Robotics & Simulation", "Functional", "Local test", "High",
          "An optional reading of the alarm state of A.R.M.O.R. from an MQTT broker; while the alarm is on, no new start is allowed.",
          "Delivered in code, off by default, tested against a fake broker. Not tried with a real broker or with the real alarm of A.R.M.O.R.", status="Done"),
    _item("One identity of the server for the services of the ecosystem", "HYDRA-UMC-SERVER + HYDRA-UMC-SDK + HYDRA-UMC-OS", "SDK & Server", "Functional", "Local test", "High",
          "A service accepts a signed token of the server instead of staying open: twelve Python services share one canonical module, the production reports, the semantic planner and the industrial gateway check it, and the health routes can demand it. The key is off by default.",
          "Delivered in code and tested on a computer. Open: a switch in Studio that hands the key to the services, the health checks of the containers once the key is on, and the MQTT and OPC UA credentials of the gateway.", status="In progress"),
    _item("Settings of the bridges signed by the server and applied only when the signature is valid", "HYDRA-UMC-SERVER + HYDRA-UMC-BRIDGE-DROIDS + HYDRA-UMC-BRIDGE-AMR + HYDRA-UMC-BRIDGE-OPENPNP", "External Automation Bridges", "Functional", "Local test", "Normal",
          "The retained settings message carries a sequence, an expiry and an HMAC; each bridge keeps its own key in a file and ignores an old, expired or unsigned message. The UAV bridge does not take settings this way.",
          "Delivered: the server, Studio, the Suite and three bridges are covered by tests, including a replayed message. Not tried with a real machine.", status="Done"),
    _item("No heavy local build: firmware, installers and packages are built in Actions", "HYDRA-UMC-SDK + HYDRA-UMC + HYDRA-UMC-ORCHESTRATOR + HYDRA-UMC-DOCS", "Platform Foundation", "Functional", "Local test", "Normal",
          "A shared lock makes the tools that compile refuse to run on the developer computer unless a person says so explicitly, and the compile-heavy checks report SKIPPED instead of building.",
          "Delivered: the lock is one canonical file with a test, the host tests and the contract checks use it, and the CI stays green.", status="Done"),
    _item("Official signed firmware of the boards, built in Actions and signed on the owner's machine", "HYDRA-UMC + HYDRA-UMC-SDK", "Platform Foundation", "Functional", "Local test", "High",
          "The images are built in Actions, the signature is made locally with the release key and the pre-release carries the signature; an official release needs a firmware that ran on a board.",
          "Signed images of firmware 0.3.1 are published. Open: flashing them on a populated board and writing the result down.",
          status="Blocked", hardware="MCU", blocked_by="Published and signed, but never flashed on a populated board"),
    _item("Move binaries out of git into releases and keep their hash", "HYDRA-UMC-DOCS + HYDRA-UMC-SDK", "Platform Foundation", "Scaffolding", "Documentation", "Normal",
          "Committed binaries swell the repositories; they should be published as release assets with a recorded SHA-256, without rewriting the history.",
          "A list of the binaries per repository, each replaced by a release asset and a hash, and a check that fails the CI when a new binary is committed."),
    _item("Shared tool copies that cannot drift", "HYDRA-UMC-SDK", "Platform Foundation", "Established", "Local test", "Normal",
          "The canonical tools are kept once in the SDK and copied to the repositories; the nightly check compares every copy and one-repository-at-a-time sync keeps a clean tree.",
          "Delivered: the nightly comparison reports no drift in the canonical tools and the shared test fixtures are synchronised.", status="Done"),
    _item("Dependency updates and code scanning, with the alerts closed", "HYDRA-UMC-SDK + HYDRA-UMC-DOCS", "Platform Foundation", "Established", "Local test", "Normal",
          "Weekly grouped dependency updates without automatic merging and weekly code scanning with the findings as warnings; the workflows were hardened so that a build uses the exact commit and pinned actions.",
          "Delivered: the cache-poisoning and test-URL alerts found by the scan are fixed; new findings are reviewed in batches.", status="Done"),
    _item("The industrial gateway behind the common identity, then MQTT and OPC UA", "HYDRA-UMC-GATEWAY-INDUSTRIAL + HYDRA-UMC-HIL-BRIDGE", "External Automation Bridges", "Functional", "Local test", "Normal",
          "The HTTP side of the gateway asks for the server's token (readers read, operators and administrators send commands); the broker credentials and the OPC UA side still use their own accounts.",
          "MQTT credentials derive from the common identity through the broker rules and OPC UA follows, each with tests; a field device that cannot sign in keeps its own account.", status="In progress"),
    # ---- the state after the latest overnight round ----
    _item("The SDK carries thirty-one contracts, with the fault event and the incident evidence bundle", "HYDRA-UMC-SDK + HYDRA-UMC-SERVER + HYDRA-UMC-OPS-AGENT", "SDK & Server", "Functional", "Local test", "Normal",
          "The fault event and the evidence bundle of an incident are closed contracts of the SDK with valid and invalid vectors; the server accepts the fault event, tells the kind of fingerprint apart and relays a trajectory check, and the ops agent can write a redacted, sealed evidence bundle (off by default).",
          "Delivered: the SDK tests, the contract checks and the server tests pass, and the readmes now count the contracts that exist. Open: a run of the emitter, the server and the ops agent together, and every consumer pinned to the latest SDK tag.",
          status="In progress"),
    _item("The trajectory check says when the orientation was not checked", "HYDRA-UMC-SEMANTIC-PLANNER + HYDRA-UMC-PHYSICS-REPLICA + HYDRA-UMC-SERVER + HYDRA-UMC-STUDIO", "Vision & AI", "Functional", "Local test", "Normal",
          "The replica solves position only, so a check that asks for an orientation returns an unchecked verdict instead of a pass; the server relays the check and Studio shows the verdict, with a ledger entry in the map panel.",
          "Delivered in code with tests on each side. Open: orientation in the replica itself, and the same panel in the Suite.",
          status="In progress"),
    _item("A signed, published package of the Studio kit that Studio can consume", "HYDRA-UMC-STUDIO-KIT + HYDRA-UMC-STUDIO", "Applications", "Scaffolding", "Local test", "Normal",
          "The kit is built in Actions as a tarball and published with its checksum and signature, so that Studio can depend on a released file instead of a git address.",
          "Delivered: the first signed tarball of the kit is published. Open: Studio consuming it, and the migration of its panels one by one.",
          status="In progress"),
    _item("Mobile control apps: a connection manager, a queue per robot and pairing by link", "HYDRA-UMC-ANDROID-CONTROL + HYDRA-UMC-IOS-CONTROL + HYDRA-UMC-DSI + HYDRA-UMC-WATCH", "Applications", "Functional", "Local test", "Normal",
          "The Android app keeps its connections in one manager with a command queue per robot and cancellation of jogs; the shared Dart package reads a pairing link, and the iOS and DSI apps and the watch follow the Android app.",
          "Delivered: the apps and the shared package pass their tests and the Android and watch packages are published. Open: trying it on a phone and a watch, and one rule for accepting a pairing link without a fingerprint.",
          status="In progress"),
)

NEWEST_ITEMS = (
    _item("Firmware 0.3.0: two-sector bootloader metadata, read-back gate and update backup, behind switches that are off", "HYDRA-UMC", "Platform Foundation", "Functional", "Local test", "High",
          "The signed firmware release carries these options switched off, with the board drivers of the H757 in simulation and hardened stop paths. Release 0.3.1 follows: it carries the manifest of its images, and the SPI bridge sends the header format that the bootloaders read.",
          "On a populated board: the default images boot, and each switch is tried with a power cut and the way back recorded. Today everything is tested on the host only.",
          status="Blocked", hardware="MCU", blocked_by="No populated board of the custom PCBs exists"),
    _item("Digital twin: sensitivity sweeps and grasp verification from measured poses", "HYDRA-UMC-TWIN", "Robotics & Simulation", "Established", "Local test", "Normal",
          "A synthetic pick-and-place scenario swept over physical parameters and mounting errors, and a grasp judged from measured poses, never from what a controller reports.",
          "Delivered in the 0.2.0 release with tests; a check that cannot run is never a pass. The model is synthetic and was not compared with a real cell.",
          status="Done"),
)

STOP_ITEMS = (
    _item("A signed release ends the global stop and is remembered across restarts, off by default", "HYDRA-UMC-SDK + HYDRA-UMC-SERVER + HYDRA-UMC-STUDIO + HYDRA-UMC-SUITE + HYDRA-UMC-BRIDGE-LASER", "SDK & Server", "Functional", "Local test", "High",
          "With a key configured, every stop is obeyed as before and a return to ready counts only when the server signed it; the newest signed announcement is kept on disk so an old one cannot be replayed after a restart.",
          "Delivered and released with tests, switched on from Studio or the Suite and off by default. Not tried with a real machine or a power cut on one.",
          status="Done"),
)

SEED_ITEMS = SEED_ITEMS + DELIVERED_ITEMS + NEXT_ITEMS + HARDWARE_ITEMS + CURRENT_ITEMS + WAVE_ITEMS + LATEST_ITEMS + RECENT_ITEMS + NEWEST_ITEMS + STOP_ITEMS


def _status(status: str, blocked_by: str = "None") -> dict:
    return {"status": status, "blocked_by": blocked_by}


# Explicit status decisions for cards that already exist on the HYDRA-UMC board, applied only with --reconcile-status. Evidence for each is in the changelog of the repository named.
HYDRA_STATUS_UPDATES = {
    "Firmware 0.3.0: two-sector bootloader metadata, read-back gate and update backup, behind switches that are off": _status("Blocked", "No populated board of the custom PCBs exists"),
    "Tell every app when a newer signed version exists": _status("In progress"),
    "A signed release ends the global stop and is remembered across restarts, off by default": _status("Done"),
    "Prove restart-safe job execution in the dispatcher": _status("Done"),
    "Restrict automatic repairs to reversible steps": _status("Done"),
    "Build the per-robot OPC UA tree from live server state": _status("Done"),
    "Define the incident contract for the local technician": _status("In progress"),
    "Separate interpretation, proposal and authorization for language-driven actions": _status("In progress"),
    "Choose a shared signing scheme for releases": _status("In progress"),
    "Split read, propose and execute permissions in the ops agent": _status("In progress"),
    "Keep the overlapping repositories separate and share code instead": _status("Done"),
    "Ed25519 firmware signing in the STM32 bootloaders, with a transition period": _status("Blocked", "The signed firmware release is published; flashing it on a populated board for the bench test is still missing, the software and host tests are done"),
    "Approvals for language-driven actions are signed, expire and name the robot": _status("Done"),
    "Bench-validate FDCAN, SPI and watchdog start-up": _status("Blocked", "No populated board of the custom PCBs exists"),
    "Bring up the smart rack board and its presence sensors": _status("Blocked", "No smart rack board has been built"),
    "Validate the legged-robot bridge against a real platform": _status("Blocked", "Needs a real legged robot"),
    "Validate zone geometry and calibration on a physical cell": _status("Blocked", "Needs a physical cell and an independent reviewer"),
    "Bench-test the laser interlock chain": _status("Blocked", "Needs a laser machine with its interlocks and an independent reviewer"),
    "Emergency stop path, software limits and safety interlocks": _status("Blocked", "Written in software and firmware (including a physical stop input read from the machine file) and tested on the host only; needs a populated board and an independent safety review"),
    "Signed packages for every CM5 component": _status("In progress"),
    "Share one updater core among the four updaters": _status("In progress"),
    "The safety zones publish a fault event when their state changes": _status("In progress"),
    "Official signed firmware of the boards, built in Actions and signed on the owner's machine": _status("Blocked", "Published and signed, but never flashed on a populated board"),
    "Separate telemetry, authorization and arming in the UAV bridge": _status("In progress"),
    "Two-factor sign-in and a list of sessions": _status("In progress"),
    "Measure test coverage and set a floor in every repository": _status("In progress"),
    "Define the development API, local authentication and plugin lifecycle": _status("In progress"),
    "Host tests for the STM32 bootloaders and a nightly integration bench": _status("In progress"),
    "Validate release manifests before application updates": _status("In progress"),
}

HYDRA_RENAMES: dict = {
    "Merge or archive the overlapping repositories": "Keep the overlapping repositories separate and share code instead",
}


def apply_status_updates(items, updates):
    """The definitions of a new board carry the same status and blocker the update gives to an existing card."""
    result = []
    for item in items:
        update = updates.get(item["title"])
        result.append(dict(item, **update) if update else item)
    return tuple(result)


SEED_ITEMS = apply_status_updates(SEED_ITEMS, HYDRA_STATUS_UPDATES)


def _now(status: str, acceptance: str, blocked_by: str = "None", **fields: str) -> dict:
    return dict(fields, status=status, acceptance=acceptance, blocked_by=blocked_by)


# What is true today for the HYDRA-UMC cards: only what is released or was seen working; the rest stays written as open.
HYDRA_PROGRESS = {
    "Run each bridge against its real machine": _now("In progress",
        "A recorded session per bridge showing each action, the stop and the refusal of what is not allowed. A real robot arm, 3D printer, CNC or laser and pick-and-place machine have been moved and stopped from the ecosystem, and the bridges and services talk through a real MQTT broker. The other bridges have not met a real machine and no session record is written."),
    "Mobile control apps: a connection manager, a queue per robot and pairing by link": _now("In progress",
        "Delivered and published. The Android app works on a real phone against the server and a real Wear OS watch has been used. Open: the iPhone app has not run on a device, and one rule for accepting a pairing link without a fingerprint."),
}
SEED_ITEMS = SEED_ITEMS + (
    _item("Run the controller firmware on development boards at the bench", "HYDRA-UMC", "Platform Foundation", "Functional", "MCU", "High",
          "Run the firmware on real development boards before the custom PCBs exist.",
          "Delivered: the firmware has been tried at the bench on a Nucleo and a G474 board. The custom PCBs are not built and nothing here is a safety validation.", status="Done", hardware="MCU"),
    _item("Use the Android control app on a real phone against the server", "HYDRA-UMC-ANDROID-CONTROL", "Applications", "Functional", "CM5", "High",
          "Check the published app on a real phone against the real server.",
          "Delivered: tried on a real phone against the server and it works.", status="Done", hardware="CM5"),
    _item("Run the OS agent and the display app on the Compute Module 5", "HYDRA-UMC-OS + HYDRA-UMC-DSI", "Platform Foundation", "Functional", "CM5", "High",
          "Run the system agent and the display application on the real module.",
          "Delivered: both work on the Compute Module 5.", status="Done", hardware="CM5"),
    _item("Every installed service starts and answers on the Compute Module 5", "HYDRA-UMC-SERVER + HYDRA-UMC-MQTT-BROKER", "SDK & Server", "Functional", "CM5", "High",
          "Check each installed service on the real module.",
          "Most installed services start and answer, and a real camera and voice have been used. Open: a list of the ones that do not, and the Hailo accelerator is not confirmed.", status="In progress", hardware="CM5"),
)
SEED_ITEMS = tuple(dict(item, **HYDRA_PROGRESS.get(item["title"], {})) for item in SEED_ITEMS)
HYDRA_STATUS_UPDATES.update({title: _status(entry["status"], entry["blocked_by"]) for title, entry in HYDRA_PROGRESS.items()})
STATUS_UPDATES: dict = HYDRA_STATUS_UPDATES
RENAMES: dict = HYDRA_RENAMES



COMPARED_FIELDS = ("Affected repositories", "Family", "Maturity", "Evidence", "Hardware dependency", "Priority")


def wanted_values(item: dict) -> dict[str, str]:
    return {"Affected repositories": item["repository"], "Family": item["family"], "Maturity": item["maturity"], "Evidence": item["evidence"],
            "Hardware dependency": item.get("hardware", "None"), "Priority": item["priority"]}


def pending_values(item: dict, entry: dict | None) -> dict[str, str]:
    """The fields of a card that differ from its definition (all of them for a new card): only those are written."""
    current = (entry or {}).get("values", {})
    return {name: value for name, value in wanted_values(item).items() if current.get(name) != value}


def releases_section(releases: dict[str, str]) -> str:
    """The published versions of the repositories of one board, as a table for the text of the board."""
    if not releases:
        return ""
    rows = "".join(f"| {name} | {tag} |\n" for name, tag in sorted(releases.items()))
    return f"\n## Published releases\n\n| Repository | Latest release |\n| --- | --- |\n{rows}"


def published_releases(token: str) -> dict[str, str]:
    """The newest release of every public repository of the board."""
    found: dict[str, str] = {}
    after = None
    while True:
        page = graphql(token, """
            query($after: String) { viewer { repositories(first: 100, after: $after, privacy: PUBLIC, ownerAffiliations: OWNER, isFork: false) {
              pageInfo { hasNextPage endCursor }
              nodes { name isArchived releases(first: 1, orderBy: {field: CREATED_AT, direction: DESC}) { nodes { tagName isDraft } } } } } }
            """, {"after": after})["viewer"]["repositories"]
        for node in page["nodes"]:
            release = next((entry for entry in node["releases"]["nodes"] if not entry["isDraft"]), None)
            if release and not node["isArchived"] and _belongs(node["name"]):
                found[node["name"]] = release["tagName"]
        if not page["pageInfo"]["hasNextPage"]:
            return found
        after = page["pageInfo"]["endCursor"]


def publish_releases(token: str, project_id: str) -> None:
    releases = published_releases(token)
    readme = bootstrap.PROJECT_README + releases_section(releases)
    current = graphql(token, "query($id: ID!) { node(id: $id) { ... on ProjectV2 { readme } } }", {"id": project_id})["node"]["readme"] or ""
    if current.strip() == readme.strip():
        print("ROADMAP_RELEASES=UNCHANGED")
        return
    _write(token, "mutation($input: UpdateProjectV2Input!) { updateProjectV2(input: $input) { projectV2 { id } } }",
           {"input": {"projectId": project_id, "readme": readme}})
    print(f"ROADMAP_RELEASES=WRITTEN repositories={len(releases)}")


def _write(token: str, query: str, variables: dict) -> dict:
    """One mutation, followed by a pause so that a long seeding stays far from the limits of the API."""
    result = graphql(token, query, variables)
    time.sleep(PAUSE)
    return result


PAUSE = 1.5


def resolve(state: dict[str, dict], title: str, renames: dict[str, str]) -> dict | None:
    """The existing card for an item: under its own title or, if it has not been renamed yet, under the title it used to have."""
    if title in state:
        return state[title]
    old = next((old for old, new in renames.items() if new == title and old in state), None)
    return state[old] if old is not None else None


def plan_creation(state: dict[str, dict], items, renames: dict[str, str]) -> list[dict]:
    """Items with no card yet, under neither their title nor the one they are renamed from."""
    return [item for item in items if resolve(state, item["title"], renames) is None]


def plan_renames(state: dict[str, dict], renames: dict[str, str]) -> list[tuple[str, str]]:
    """Cards that still carry an old title and whose new title is free."""
    return [(old, new) for old, new in renames.items() if old in state and new not in state]


def plan_status_updates(state: dict[str, dict], updates: dict[str, dict], renames: dict[str, str]) -> list[dict]:
    """The listed cards whose Status or Blocked by differs from the decision; a card that does not exist yet is created with the decision instead."""
    plan = []
    for title, decision in updates.items():
        entry = resolve(state, title, renames)
        if entry is None:
            continue
        target_blocked = decision.get("blocked_by", "None")
        if entry["status"] != decision["status"] or entry["blocked_by"] != target_blocked:
            plan.append({"title": title, "from": entry["status"] or "(empty)", "to": decision["status"],
                         "blocked_by": target_blocked, "previous_blocked_by": entry["blocked_by"]})
    return plan


def definition_problems(items, updates: dict[str, dict], renames: dict[str, str], select_fields: dict) -> list[str]:
    """Everything wrong with a board definition that can be known without GitHub: the options it uses, duplicate titles, a decision for an item that does not exist, a Blocked card that
    says nothing about what blocks it, and a Done card that claims hardware evidence for something physical without it."""
    problems: list[str] = []
    options = {field: {name for name, _ in values} for field, values in select_fields.items()}
    software_evidence = {"Documentation", "Local test", "Simulator", "Host harness", "Browser", "Emulator", "Live account"}
    seen: set[str] = set()
    for item in items:
        title = item["title"]
        if title in seen:
            problems.append(f"duplicate title: {title}")
        seen.add(title)
        for key, field in (("family", "Family"), ("maturity", "Maturity"), ("evidence", "Evidence"), ("priority", "Priority"),
                           ("hardware", "Hardware dependency"), ("status", "Status")):
            if item.get(key, "Backlog" if key == "status" else "None") not in options[field]:
                problems.append(f"{title}: {key} {item.get(key)!r} is not an option of {field}")
        if item.get("status") == "Blocked" and item.get("blocked_by", "None") in ("", "None"):
            problems.append(f"{title}: Blocked without a blocker")
        if item.get("status") == "Done" and item.get("hardware", "None") != "None" and item["evidence"] in software_evidence:
            problems.append(f"{title}: Done for hardware work on software evidence only")
    by_title = {item["title"]: item for item in items}
    for title, decision in updates.items():
        if title not in by_title:
            problems.append(f"status decision for an unknown item: {title}")
            continue
        if decision["status"] not in options["Status"]:
            problems.append(f"{title}: status {decision['status']!r} is not an option of Status")
        if decision["status"] == "Blocked" and decision.get("blocked_by", "None") in ("", "None"):
            problems.append(f"{title}: Blocked decision without a blocker")
        if by_title[title].get("status") != decision["status"] or by_title[title].get("blocked_by", "None") != decision.get("blocked_by", "None"):
            problems.append(f"{title}: the definition and the status decision disagree")
    for old, new in renames.items():
        if old in by_title:
            problems.append(f"renamed from a title that is still an item: {old}")
        if new not in by_title:
            problems.append(f"renamed to an unknown item: {new}")
    return problems


def discover_repository_names(token: str, owner: str) -> list[str]:
    """Every real, public, non-archived, non-fork repository name under
    `owner` - a plain paginated REST call (this script's own account-token
    already has the real access it needs; no separate discovery
    dependency, matching this script's own existing stdlib-only,
    urllib-based GraphQL calls above rather than adding
    hydra-umc-updater as a dependency here too)."""
    names: list[str] = []
    page = 1
    while True:
        request = urllib.request.Request(
            f"https://api.github.com/users/{owner}/repos?type=public&per_page=100&page={page}",
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {token}",
                "X-GitHub-Api-Version": "2026-03-10",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                batch = json.load(response)
        except urllib.error.HTTPError as error:
            raise RuntimeError(f"GitHub API HTTP {error.code} listing repositories for {owner!r}") from error
        if not batch:
            break
        names.extend(repo["name"] for repo in batch if not repo.get("archived") and not repo.get("fork"))
        if len(batch) < 100:
            break
        page += 1
    return names


_PREFIXES: tuple[str, ...] | None = None   # None: the HYDRA-UMC board, which covers what the other two do not


def _belongs(name: str) -> bool:
    if _PREFIXES is None:
        return not name.startswith(("URTC", "ARMOR", "EH3D", "SYNWAVE", "NEXUSWAVE", "TOOLS", "ELECTRO-HOBBY-3D"))
    return name.startswith(_PREFIXES)


def configure(name: str) -> None:
    """Choose the board: the seed items, the status decisions and the repositories it covers are those of that board."""
    global SEED_ITEMS, STATUS_UPDATES, RENAMES, _PREFIXES
    bootstrap.configure(name)
    if name == "hydra-umc":
        return
    from roadmap_defs import ROADMAPS
    SEED_ITEMS = tuple(ROADMAPS[name]["items"])
    STATUS_UPDATES = dict(ROADMAPS[name]["status_updates"])
    RENAMES = dict(ROADMAPS[name]["renames"])
    _PREFIXES = tuple(ROADMAPS[name]["prefixes"])


def uncovered_repositories(token: str, owner: str) -> list[str]:
    """Real repositories with zero SEED_ITEMS mentioning them anywhere in
    their own `repository` field (a multi-repo item like the SDK contract
    one above lists several names in one string, so this checks
    substring membership, not an exact match) - a coverage report only,
    never a reason to fabricate a seed item for one of these on its own."""
    real_names = [name for name in discover_repository_names(token, owner) if _belongs(name)]
    covered = {
        name
        for name in real_names
        if any(name in item["repository"] for item in SEED_ITEMS)
    }
    return sorted(set(real_names) - covered)


def project(token: str) -> dict:
    _, projects = viewer_projects(token)
    result = next((candidate for candidate in projects if candidate["title"] == bootstrap.PROJECT_TITLE), None)
    if result is None:
        raise RuntimeError(f"Project {bootstrap.PROJECT_TITLE!r} does not exist; run the bootstrap workflow first.")
    return result


def project_fields(token: str, project_id: str) -> dict[str, dict]:
    data = graphql(
        token,
        """
        query ProjectFields($projectId: ID!) {
          node(id: $projectId) {
            ... on ProjectV2 {
              fields(first: 100) {
                nodes {
                  ... on ProjectV2FieldCommon { id name dataType }
                  ... on ProjectV2SingleSelectField { options { id name } }
                }
              }
            }
          }
        }
        """,
        {"projectId": project_id},
    )["node"]
    return {field["name"]: field for field in data["fields"]["nodes"] if field}


def _all_items(token: str, project_id: str, item_fields: str) -> list[dict]:
    """Every item of the Project, following the cursor 100 items at a time."""
    query = """
        query ProjectItems($projectId: ID!, $after: String) {
          node(id: $projectId) {
            ... on ProjectV2 {
              items(first: 100, after: $after) {
                pageInfo { hasNextPage endCursor }
                nodes { %s }
              }
            }
          }
        }
        """ % item_fields
    nodes: list[dict] = []
    after = None
    while True:
        page = graphql(token, query, {"projectId": project_id, "after": after})["node"]["items"]
        nodes.extend(page["nodes"])
        if not page["pageInfo"]["hasNextPage"]:
            return nodes
        after = page["pageInfo"]["endCursor"]


def fetch_state(token: str, project_id: str) -> dict[str, dict]:
    """Every draft item of the Project by title: its item id, its draft id, its text, and its current Status and Blocked by (None when empty)."""
    nodes = _all_items(
        token,
        project_id,
        'id content { ... on DraftIssue { id title body } } '
        'status: fieldValueByName(name: "Status") { ... on ProjectV2ItemFieldSingleSelectValue { name } } '
        'blocked: fieldValueByName(name: "Blocked by") { ... on ProjectV2ItemFieldTextValue { text } } '
        + " ".join(f'f{index}: fieldValueByName(name: "{name}") {{ ... on ProjectV2ItemFieldTextValue {{ text }} ... on ProjectV2ItemFieldSingleSelectValue {{ name }} }}'
                   for index, name in enumerate(COMPARED_FIELDS)),
    )
    return parse_state(nodes)


def parse_state(nodes: list[dict]) -> dict[str, dict]:
    state: dict[str, dict] = {}
    for node in nodes:
        content = node.get("content") or {}
        title = content.get("title")
        if not title:
            continue
        state[title] = {
            "item_id": node["id"],
            "title": title,
            "draft_id": content.get("id"),
            "body": content.get("body") or "",
            "status": (node.get("status") or {}).get("name"),
            "blocked_by": (node.get("blocked") or {}).get("text") or "None",
            "values": {name: (node.get(f"f{index}") or {}).get("name") or (node.get(f"f{index}") or {}).get("text")
                       for index, name in enumerate(COMPARED_FIELDS)},
        }
    return state


def item_body(item: dict) -> str:
    if item.get("boundary"):
        boundary = item["boundary"]
    elif item.get("hardware", "None") == "None":
        boundary = (
            "This is software-only work. It must not connect to, command or claim validation "
            "of physical hardware, external machinery or safety systems."
        )
    else:
        boundary = (
            f"This work needs: {item['hardware']}. Do not mark it done, or claim validation, "
            "without a recorded bench, device or safety record."
        )
    return f"""## Objective
{item['objective']}

## Acceptance evidence
{item['acceptance']}

## Boundary
{boundary}
"""


def create_draft_item(token: str, project_id: str, item: dict) -> str:
    data = _write(
        token,
        """
        mutation CreateDraft($input: AddProjectV2DraftIssueInput!) {
          addProjectV2DraftIssue(input: $input) { projectItem { id } }
        }
        """,
        {"input": {"projectId": project_id, "title": item["title"], "body": item_body(item)}},
    )
    return data["addProjectV2DraftIssue"]["projectItem"]["id"]


def update_draft_item(token: str, draft_id: str, title: str, body: str) -> None:
    _write(
        token,
        """
        mutation UpdateDraft($input: UpdateProjectV2DraftIssueInput!) {
          updateProjectV2DraftIssue(input: $input) { draftIssue { id } }
        }
        """,
        {"input": {"draftIssueId": draft_id, "title": title, "body": body}},
    )


def set_text(token: str, project_id: str, item_id: str, field_id: str, value: str) -> None:
    _write(
        token,
        """
        mutation SetText($input: UpdateProjectV2ItemFieldValueInput!) {
          updateProjectV2ItemFieldValue(input: $input) { projectV2Item { id } }
        }
        """,
        {"input": {"projectId": project_id, "itemId": item_id, "fieldId": field_id, "value": {"text": value}}},
    )


def set_select(token: str, project_id: str, item_id: str, field: dict, option_name: str) -> None:
    option = next((candidate for candidate in field.get("options", []) if candidate["name"] == option_name), None)
    if option is None:
        raise RuntimeError(f"Project field {field['name']!r} has no option {option_name!r}.")
    _write(
        token,
        """
        mutation SetSelect($input: UpdateProjectV2ItemFieldValueInput!) {
          updateProjectV2ItemFieldValue(input: $input) { projectV2Item { id } }
        }
        """,
        {
            "input": {
                "projectId": project_id,
                "itemId": item_id,
                "fieldId": field["id"],
                "value": {"singleSelectOptionId": option["id"]},
            }
        },
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Create missing draft items instead of reporting the plan.")
    parser.add_argument("--reconcile-status", action="store_true",
                        help="Also apply the board's explicit STATUS_UPDATES (Status, Blocked by and the refreshed text) and RENAMES to cards that already exist. Cards that are not listed are never touched.")
    parser.add_argument("--roadmap", choices=ROADMAP_NAMES, default="hydra-umc", help="Which board to seed.")
    parser.add_argument("--releases", action="store_true", help="Also write the table of published releases into the text of the board.")
    parser.add_argument("--releases-only", action="store_true", help="Write only that table: no card is created or changed.")
    args = parser.parse_args()
    configure(args.roadmap)
    token = os.environ.get("HYDRA_UMC_PROJECTS_TOKEN", "")
    if not token:
        print("ROADMAP_SEED=FAIL HYDRA_UMC_PROJECTS_TOKEN is not configured", file=sys.stderr)
        return 2

    problems = definition_problems(SEED_ITEMS, STATUS_UPDATES, RENAMES, bootstrap.SELECT_FIELDS)
    if problems:
        for problem in problems:
            print(f"DEFINITION_PROBLEM={problem}", file=sys.stderr)
        print("ROADMAP_SEED=FAIL the board definition is inconsistent", file=sys.stderr)
        return 2

    viewer, _ = viewer_projects(token)
    target = project(token)
    if args.releases_only:
        if args.apply:
            publish_releases(token, target["id"])
        else:
            print(f"ROADMAP_RELEASES=PLAN repositories={len(published_releases(token))}")
        return 0
    state = fetch_state(token, target["id"])
    missing = plan_creation(state, SEED_ITEMS, RENAMES)
    renames = plan_renames(state, RENAMES) if args.reconcile_status else []
    status_plan = plan_status_updates(state, STATUS_UPDATES, RENAMES) if args.reconcile_status else []
    print(f"ROADMAP_SEED=PLAN project={target['url']} existing={len(state)} missing={len(missing)} renames={len(renames)} "
          f"status_updates={len(status_plan)} reconcile_status={args.reconcile_status} apply={args.apply}")
    for item in missing:
        print(f"PLAN_ITEM={item['title']}")
    for old, new in renames:
        print(f"PLAN_RENAME={old} -> {new}")
    for change in status_plan:
        print(f"PLAN_STATUS={change['title']} : {change['from']} -> {change['to']} (blocked by: {change['blocked_by']})")

    # Coverage-only, never blocking and never auto-fixed: SEED_ITEMS is a
    # real, human-curated list (see this module's own header) - a new
    # repository, or a repository whose real next step nobody has written
    # down yet, shows up here so a human can decide whether it needs one,
    # not so this script invents one on its own.
    uncovered = uncovered_repositories(token, viewer["login"])
    print(f"ROADMAP_SEED_COVERAGE=REPORT uncovered={len(uncovered)}")
    for name in uncovered:
        print(f"UNCOVERED_REPOSITORY={name}")

    if not args.apply:
        print("ROADMAP_SEED=DRY_RUN no Project item was created")
        return 0

    fields = project_fields(token, target["id"])
    if "Affected repositories" not in fields:
        upsert_field(token, target["id"], None, "Affected repositories", "TEXT")
        fields = project_fields(token, target["id"])
        print("FIELD=CREATED name=Affected repositories")
    required = {"Status", "Affected repositories", "Family", "Maturity", "Evidence", "Hardware dependency", "Priority", "Blocked by"}
    missing_fields = sorted(required.difference(fields))
    if missing_fields:
        raise RuntimeError(f"Roadmap is missing required fields: {', '.join(missing_fields)}")

    status_by_title = {change["title"]: change for change in status_plan}
    renamed_titles = {new for _, new in renames}
    created = 0
    reconciled = 0
    status_updated = 0
    renamed = 0
    for item in SEED_ITEMS:
        title = item["title"]
        entry = resolve(state, title, RENAMES)
        is_new = entry is None
        if is_new:
            item_id = create_draft_item(token, target["id"], item)
            created += 1
            print(f"ROADMAP_ITEM=CREATED title={title}")
            current_status = None
        else:
            item_id = entry["item_id"]
            current_status = entry["status"]
            reconciled += 1
            print(f"ROADMAP_ITEM=RECONCILED title={title}")
        # Status and "Blocked by" are set when the item is created (or when a field re-creation left them empty): they are what people move on the
        # board, and a plain re-run must not undo that. Only a listed decision, with --reconcile-status, changes them afterwards.
        if is_new or current_status is None:
            set_select(token, target["id"], item_id, fields["Status"], item.get("status", "Backlog"))
            set_text(token, target["id"], item_id, fields["Blocked by"]["id"], item.get("blocked_by", "None"))
        elif title in status_by_title:
            change = status_by_title[title]
            set_select(token, target["id"], item_id, fields["Status"], change["to"])
            set_text(token, target["id"], item_id, fields["Blocked by"]["id"], change["blocked_by"])
            status_updated += 1
            print(f"ROADMAP_ITEM=STATUS title={title} from={change['from']} to={change['to']}")
        # The text of a card is refreshed only for a listed one (a decision or a rename), so a card nobody listed keeps what a person wrote.
        if args.reconcile_status and not is_new and entry["draft_id"] and (title in STATUS_UPDATES or title in renamed_titles):
            body = item_body(item)
            if entry["title"] != title or entry["body"] != body:
                update_draft_item(token, entry["draft_id"], title, body)
                if entry["title"] != title:
                    renamed += 1
                    print(f"ROADMAP_ITEM=RENAMED from={entry['title']} to={title}")
        for name, value in pending_values(item, entry).items():
            if name == "Affected repositories":
                set_text(token, target["id"], item_id, fields[name]["id"], value)
            else:
                set_select(token, target["id"], item_id, fields[name], value)
    if args.releases:
        publish_releases(token, target["id"])
    print(f"ROADMAP_SEED=PASS created={created} reconciled={reconciled} status_updated={status_updated} renamed={renamed} url={target['url']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
