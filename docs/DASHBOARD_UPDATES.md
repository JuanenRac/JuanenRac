# HYDRA-UMC Ecosystem Dashboard Update Protocol

The public dashboard at `https://juanenrac.github.io/JuanenRac/` is generated
from the public `hydra-umc.project.json` manifests that each ecosystem
repository publishes.

## Update paths

No workflow of this repository runs on a timer, a push starts none of them and
no other repository starts the build any more.

1. **On the maintainer's computer (the normal way).** The generator runs there
   and the result is committed and pushed.
2. **By hand in Actions.** Run `Build ecosystem status dashboard` from the Actions page, or
   `gh workflow run build-dashboard.yml -R JuanenRac/JuanenRac --ref main`.
   The figures of the Code and Scripts tabs come from `code-stats.yml`, which is
   also started by hand and must finish first.
3. **A pull request** generates and checks the page without publishing it.

4. **Sentinel tab.** The same build also reads, with the read-only token of the
   workflow, a small public-safe picture of the repositories: red workflows
   (the last finished run of each workflow on the default branch), releases
   ready (entries under `[Unreleased]` and the age of the last release), the
   state of the signature already verified, the public rulesets and, when the
   token may read them, the Actions settings, and the approximate computing
   minutes. The result is a short report made by fixed rules (no AI) and is
   written to `data/sentinel.json`, which is rebuilt from a whitelist: security
   alerts (not even a count), titles of pull requests and issues, people and
   branches are never kept or shown. Thresholds and sections are set in the
   `sentinel` block of `dashboard-config.json`.

The generator never trusts a repository-dispatch payload as dashboard data.
It independently discovers public repositories and reads their manifests, so
one malformed or stale notification cannot publish invented project metadata.

## One-time GitHub configuration

The dispatching workflow intentionally has no embedded credential. Create a
fine-grained personal access token for the `JuanenRac` resource owner,
restricted to the single `JuanenRac/JuanenRac` repository, with only the
**Contents: Read and write** repository permission. GitHub requires Contents
write to create a repository-dispatch event. Store it as the Actions secret
named
`ECOSYSTEM_DASHBOARD_DISPATCH_TOKEN` in every product repository that should
notify the dashboard.

Until that secret exists, each notifier exits successfully with an explicit
"not configured" message. Project builds and tests are therefore never made
dependent on dashboard credentials.

## Security boundary

- The token is exposed only to the single dispatch step and is never printed.
- Fork pull requests do not trigger the notifier because it listens only to
  pushes on the repository's `main` branch.
- The event contains only public repository name, commit SHA and ref (the build-finished event, only the repository name).
- The Builds tab keeps state and numbers only: the result and duration of each run and the minutes of computing; never who started a run, the branch or the text of a commit.
- The signatures of the releases are verified in the same read-only job, with public keys only (see `CI_EVIDENCE.md`); the page itself never calls GitHub and holds no key.
- `data/delivery-cache.json` (the verdict per release and the inferred builds) travels with the other generated files and is written only when its content changes.
- The central workflow validates public manifests independently and serializes
  publication through its existing concurrency group.

## When GitHub cannot be read

The generator never replaces what is published with a gap:

- If the CI, release and commit data cannot be read, the page keeps the last
  known version of them (read back from the page that is published), marks
  them with the date of that version and never shows them as current or as
  "no alerts".
- If an ecosystem that is on the published page cannot be read at all, the
  published page is kept as it is until GitHub answers again.
- The Errors / unknown tab lists the exact reason for each repository and
  shows when the page was generated, how long it took and how many
  repositories were resolved out of those attempted.
- The URTC rack tab shows the snapshot published in `data/rack-snapshot.json`
  (the format written by URTC-COMMON). Without that file, or with an unusable
  one, it says there is no data and shows no state.

## How current the central panel is

The central panel (the Sentinel reading, which other tools can use as a base line) is as old as the last build of the page. Start the build (see above) to refresh it;
`dashboard-keeper.yml` can also be started by hand and starts a build when the last one is old.

* **Time limits**: the gate has five minutes, the build thirty and the publishing job ten.

The page keeps the rule of no timestamp per run: an unchanged situation keeps the file as it is for up to an hour (`sentinel.stale_hours`), so a quiet panel is rewritten at
most once an hour. The `health` block of the Sentinel file holds numbers only, rounded in steps, never a moment:

| Field | Meaning |
|---|---|
| `gap_minutes` | minutes between the previous reading and this one (the real cadence), in steps of 5 |
| `age_minutes` | minutes from the reading of GitHub to the writing of the file (the generation itself), in steps of 5 |
| `build_queue_seconds` | seconds the run waited before it started (behind another run or for a runner), in steps of 30 |

The Sentinel tab compares the moment of the reading with the clock of the visitor and, when it is older than `sentinel.behind_minutes` (two hours by default), shows a notice
that the panel is behind and the figures are old. The notice is not a reading of GitHub: it is made in the browser, with nothing requested.
