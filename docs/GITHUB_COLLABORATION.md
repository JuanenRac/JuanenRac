<!--
=============================================================================
HYDRA-UMC / URTC Ecosystem - GitHub collaboration model
Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0 - see LICENSE.md
=============================================================================
-->

# GitHub collaboration model

## Single source of public technical documentation

`README.md`, its six translations and each repository's `docs/` directory are
the versioned technical source of truth. They are reviewed with the code and
checked by the project baseline. A GitHub Wiki must never copy protocol,
build, safety or API manuals from those files.

## One ecosystem Wiki, not fifty-five

Enable a Wiki only on `JuanenRac/JuanenRac`. Its purpose is navigation and
long-lived ecosystem context:

1. **Home:** what HYDRA-UMC and URTC are, the boundary between software
   readiness and hardware evidence, and a link to `README.md`'s own
   "Ecosystem Progress" reference bar for the current global percentage -
   never a number copied here, since that figure moves as the ecosystem
   does and a copy would silently go stale the next time it does (see
   "Single source of public technical documentation" above).
2. **Architecture map:** links to HYDRA-UMC-OS, HYDRA-UMC-SDK, firmware,
   Server and the public dashboard.
3. **Operator glossary:** terms such as CM5, URTC, bridge, fail-safe and
   maturity labels.
4. **Decision log:** concluded cross-repository decisions, each linking back
   to its issue, pull request or versioned document.

The Wiki is a navigation layer. When it needs a technical detail, it links to
the canonical repository file instead of duplicating it.

## Central GitHub Project: HYDRA-UMC Roadmap

Create one organization/account Project named **HYDRA-UMC Roadmap**. Add the
following fields:

| Field | Type | Purpose |
| --- | --- | --- |
| Repository | GitHub built-in | Link one scoped issue or pull request to its repository. |
| Affected repositories | text | One or more affected repository names, including cross-project work. |
| Family | single select | Manifest family, such as Platform Foundation or External Automation Bridges. |
| Maturity | single select | Scaffolding, Functional, Established, Production. |
| Evidence | single select | Documentation, Local test, Simulator, CM5, MCU, External machine, Safety validation. |
| Hardware dependency | single select | None, CM5, MCU, Vision/Hailo, Robot/actuator, External machine. |
| Priority | single select | Critical, High, Normal, Low. |
| Blocked by | text | Issue, pull request, delivery or physical dependency. |

Use seven views: **Ecosystem Backlog** (every item, table layout), **Active
Work** (board layout, grouped by Status), **Software toward 95%** (software
work with no unmet hardware dependency), **Awaiting Hardware** (blocked on
CM5/MCU/Vision/Hailo/Robot/External machine), **Safety Validation**
(anything whose Evidence is, or must become, Safety validation), **CM5
Field Testing** (Hardware dependency = CM5, Status = In progress - real
work actively running against the real board, not just planned), and
**Pending Human Decision** (Status = Blocked, and `Blocked by` starts with
the literal text `Decision:` - a real convention, not a Project field of
its own: use it when the block is a choice someone has to make, not a
missing PR/issue/delivery, e.g. `Decision: pick VacuumTable's own
pump/valve wiring vs the robot's generic 2-valve one before touching
SUITE's panel`). Do not use a Project field to declare a physical feature
done without an evidence link.

`tools/bootstrap_ecosystem_project.py` only creates each view with its own
name and layout - GitHub's Project view API has no filter argument, so the
actual filter for every view above (including the 5 that came before CM5
Field Testing/Pending Human Decision) is a one-time manual setup in the
Project UI, done once by whoever administers it.

The manual workflow `.github/workflows/bootstrap-ecosystem-project.yml`
creates or reconciles the public **HYDRA-UMC Roadmap** Project, its fields and
its structural views. It requires the account-level
`HYDRA_UMC_PROJECTS_TOKEN` secret and is dry-run by default. It does not add
issues automatically, because only scoped, evidence-based work belongs on the
Roadmap.

After the Project exists, `.github/workflows/seed-ecosystem-roadmap.yml` can
add the small, curated set of software-only draft items identified while
auditing the code. It is also idempotent and dry-run by default. These are planning
records, not public repository issues; convert one to an issue only when its
scope and owner are ready. `SEED_ITEMS` is a real, human-curated list, not
an automatic scan - a new repository (or a real recent plan for one that
already exists) never gets a draft item added on its own just because the
repository exists. Every run instead prints a real coverage report
(`UNCOVERED_REPOSITORY=...`, in both dry-run and `--apply`): which public
repositories under this account have no `SEED_ITEMS` entry mentioning them
at all yet. That is a prompt for a human to decide whether one is actually
ready to write, never something this script writes for itself.

The curated list covers four kinds of item, so the board shows movement and not
only what is left: work that has shipped (Status `Done`), scoped software work
that is ready or in progress, software work that waits for a person's decision
(Status `Blocked`, `Blocked by` starting with `Decision:`), and work that needs
hardware or an external tool (the `Hardware dependency` field is set and the item
is never marked done on software evidence alone). Each entry may set its own
`status`, `hardware` and `blocked_by`. A re-run sets Status and `Blocked by` only
when it creates an item, so a card moved by hand stays where it was put.

To keep the boards true to the real state of the work there is one explicit,
reviewable list per board, `STATUS_UPDATES` (title, status and what blocks it),
plus `RENAMES` (old title, new title) for cards whose wording changed. They are
applied only when the seed workflow runs with `reconcile_status` (the
`--reconcile-status` flag of the script): the listed cards get the decided Status,
`Blocked by` and refreshed text, and a renamed card is renamed instead of
duplicated. A card that is not listed is never touched, so finished work can be
marked `Done` without undoing anybody's moves. The dry run prints every planned
creation, rename and status change before anything is written, and an item that
needs hardware stays `Blocked` and names it until a recorded bench result exists.
The pure parts (the definitions, the planning, the option checks) have unit tests
in `tests/test_roadmap_seed.py`.

## Issues, pull requests and Discussions

The central issue forms in `.github/ISSUE_TEMPLATE/` collect reproducible
software defects, controlled hardware validation, improvements and public
documentation corrections. The pull-request template keeps versioning,
translations and safety boundaries visible during review. The matching
discussion forms in `.github/DISCUSSION_TEMPLATE/` guide announcements,
questions, ideas, integration validation and documentation conversations.

The synchronization workflow validates these shared templates before it writes
to a project. Its template-only commits carry `[skip ci]`, so they do not
launch a full project build for an administrative metadata-only update.

Enable Discussions only on `JuanenRac/JuanenRac` (or a future dedicated
community repository), never across every component. Recommended categories:

- **Announcements** for releases and dashboard changes.
- **Ideas** for architecture proposals before they become bounded issues.
- **Q&A** for public support, with accepted answers.
- **Integrations & Validation** for compatibility and evidence-based tests.
- **Documentation & Ecosystem** for public architecture and catalogue topics.

Issues remain for actionable, traceable work; Discussions remain for open
conversation and decisions.

## Releases and update channels

Create a GitHub Release only for an artefact that can be downloaded and
verified: APK, Wear APK, desktop package, CLI archive, firmware package or
future HYDRA-UMC-OS image/profile bundle. Every release must contain:

1. A tag matching the manifest version.
2. Human release notes derived from `CHANGELOG.md`.
3. The artefact and a `SHA256SUMS.txt` file.
4. Explicit target/platform and rollback or compatibility notes.
5. No credentials, machine backups, private logs or hardware claims not
   evidenced by a controlled test.

Android Control may use public release metadata as its update feed only after
the APK signature, package identifier and version checks succeed locally.

## Shared automation boundary

The current per-project CI keeps each stack's test command explicit. A future
reusable workflow may centralize only the deterministic common baseline;
firmware, Android, Rust, Flutter and bridge-specific tests remain in their
own repositories. Any caller must pin the reusable workflow deliberately and
retain least-privilege permissions.

## One board for each ecosystem

There are seven boards with the same fields and views, so whoever knows one knows
all of them: **HYDRA-UMC Roadmap**, **URTC Roadmap**, **A.R.M.O.R. Roadmap**,
**EH3D Fabrication Suite Roadmap**, **SYNWAVE Roadmap**, **NEXUSWAVE Roadmap** and
**TOOLS Roadmap** (the Actions monitor, its phone and watch apps and the updater of
the suite). Both workflows above take a `roadmap` input
(`hydra-umc`, `urtc`, `armor`, `eh3d`, `synwave`, `nexuswave` or `tools`). Every board except the HYDRA-UMC one has
their own families, hardware dependencies and evidence levels and their own curated
list of items (`tools/roadmap_defs.py`); the coverage report of a run only lists the
repositories that belong to the chosen board.

The EH3D board is built only from what exists or is decided. A program that is a plan
(an empty or not yet created repository) appears as a planning card in the family
*Planned applications*: Backlog, Scaffolding, documentation evidence, never done. The
evidence levels of that board include `ESP32 board` and `Real machine`; a card with
either of them is never marked `Done` until a recorded run exists. To create the board
and fill it, run the bootstrap workflow with `roadmap=eh3d` and `apply=true`, then the
seed workflow with `roadmap=eh3d` and `apply=true`; later, run the seed workflow with
`reconcile_status=true` on any board to apply its `STATUS_UPDATES` and `RENAMES`.

The seed workflow is started by a person, for one board at a time: with `apply` it
creates the cards that are missing, and with `reconcile_status` it touches only the cards
the definitions list. Two runs of the same board never overlap. If a run fails (for example
because the `HYDRA_UMC_PROJECTS_TOKEN` secret is missing or expired), it opens one issue
named `Roadmap sync failed: <board>` with the reason, updates it on later failures instead
of opening more, and closes it after the next good run. To change a card, edit the
definitions, push and run the seed workflow.
