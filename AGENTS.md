# Guidelines and Tips for Agents

This file is the first thing any agent (Claude, Codex, or other) should read when joining a session on this repo. It defines the runtime, the common tasks, the conventions, and the project-specific reminders.

**Keep this file lean — aim for under 150 lines.** It is a quick-reference map, not a manual: when a topic needs more than a few tight lines, put the detail in the doc it points to and link there instead of growing this file. Generic treaty mechanics already live in [`treaty_docs/treaty_conventions.md`](treaty_docs/treaty_conventions.md); keep this file for the answers specific to *this* project.

## Startup Rule

At the beginning of a new chat or agent session for this project, read this file first and do not automatically read every markdown file in the repository. Use the [Documentation](#documentation) map below to decide which other files are relevant to the current task.

## Runtime Environment

When running code, tests, or the application for this repository, use:

- **Python:** the conda env `glucose_ne_spectra` (Python 3.11: numpy, scipy, pandas, matplotlib, statsmodels, pytest, black), shared with the sibling `GlucoseProjectFiberNE` repo. Or call `~/.conda/envs/glucose_ne_spectra/bin/python` directly. Don't use the cluster's base Python (3.7, no numpy).
- **Git:** RHEL 9 nodes have no system git; `module load git/2.50.1`.
- **Treaty CLI:** its own venv, `~/.local/venvs/treaty/bin/treaty`.
- The current dataset is small (7 files, ~5 MB each). The analysis runs in seconds on the login node, so no SLURM is needed. Larger new data may change that.

Typical startup:

```
module load git/2.50.1
module load miniforge3/25.11.0-1 && conda activate glucose_ne_spectra
```

After activation, use that environment for commands such as the verification command below, the app launch, import checks, and one-off scripts.

## Common Tasks

Short recipes for the things you'll usually do in a session.

Make the figures and stats (defaults = the 7 saline mice; writes `results/` and `figures/`):

```
python ne_by_state.py
python ne_by_state.py --src <folder> --pattern '<name>_{mouse}.mat' --mice 101 102 --dataset <dataset>
```

Verify the repo is in good shape — the CI-equivalent check:

```
~/.local/venvs/treaty/bin/treaty validate .
```

Run the fuller / slower checks, if this repo has a longer pass:

```
python -m pytest -q tests
```

Pre-flight checklist before committing:

- Formatter is clean: `black -l 110 --check ne_by_state.py tests`
- Verification is green (matches the CI check job): `~/.local/venvs/treaty/bin/treaty validate .`
- `git status` shows no data files staged (`.mat`, `.npy`, raw recordings; see `.gitignore`). `results/` (CSV/TXT) and `figures/` (PDF/SVG/PNG) are tracked on purpose.
- A new `treaty_docs/work_log.md` entry records the decisions made and the verification commands actually run — see [When To Update Treaty Docs](#when-to-update-treaty-docs).

If the change touches `ne_by_state.py`, run the tests and rerun it. Check that `results/stats_summary.txt` changes only where you meant it to.

## When To Update Treaty Docs

At the end of any substantive work session, prepend an entry to `treaty_docs/work_log.md` and bring `treaty_docs/next_steps.md` in line with it — unless the user asks you not to document it, says it is off the book, or the exchange was clearly trivial.

The rule that decides what goes in: **the work log records decisions about the project, not the content of the work produced.** The work itself is already in version control; the reasoning behind it is not. See [Work Log Discipline](treaty_docs/treaty_conventions.md#work-log-discipline) for what counts as substantive, what to skip, and how an entry is structured.

## Branch Handoff Discipline

Before switching away from an experimental or feature branch, fully resolve the work on that branch: confirm it holds all intended changes, that they are committed, and whether the user expects them merged, pushed, or intentionally parked.

Do not switch to the integration branch (`main`) or start new work elsewhere while important experimental-branch changes are only local, unmerged, or unverified. Pre-switch checks and the recovery procedure: [Branch Handoff](treaty_docs/treaty_conventions.md#branch-handoff).

## Updating The Treaty

Pulling upstream treaty refinements into this project is a maintainer's call — only do it when asked, and note it is distinct from updating `treaty_docs/work_log.md` / `treaty_docs/next_steps.md` content (above).

`treaty diff` shows this project's section-level drift from the template version it is pinned to; `treaty update --dry-run` previews the merge; `treaty update` applies it as a three-way merge and can leave conflict markers to resolve. Procedure: [Updating The Treaty](treaty_docs/treaty_conventions.md#updating-the-treaty).

## Documentation

Read these documents only as needed. The map below names each file and when it's worth opening.

- `treaty_docs/treaty_conventions.md` — the generic treaty mechanics: work-log criteria and structure, dated-entry and rotation rules, branch handoff, and how `treaty update` behaves. Maintained upstream — prefer not to edit it.
- `treaty_docs/work_log.md` and `treaty_docs/work_log_archive/` — recent implementation history, decisions, experiment outcomes, and verification breadcrumbs. Default to reading the two most recent dated entries; find anchors with `rg -n '^## [0-9]{4}-[0-9]{2}-[0-9]{2}' treaty_docs/work_log.md`.
- `treaty_docs/next_steps.md` — unfinished work from previous sessions. The "Currently Hot" pointer at the top names the active threads; read it first.
- `project_overview.md` — codebase structure, for onboarding or when a task touches an unfamiliar area. "What Looks Active vs. Legacy" and "Authored vs. Derived" are the two maps to check before editing anything.
- `README.md` — user-facing setup, packaging, usage, and input-file expectations.
- `CONTRIBUTING.md` (if present) — collaboration workflow, branch/test expectations, documentation conventions.

The same anchor-grep pattern works for any structured Markdown doc in the repo — `grep -n '^## ' <file>` for the section map, then a targeted slice read rather than loading the whole file.

## Commit Message Guidelines

- A short title line.
- A short body with flat bullet points when a commit bundles several user-requested changes.
- Bullets describe high-level added or changed behavior, not implementation details. For feature commits, mention only the user-facing behavior.
- Do not mention tests, docs, project memory updates, or behind-the-scenes implementation in a feature commit message unless that internal work is itself the commit's main purpose.

## Git Ownership Note

If Git reports a "detected dubious ownership" warning for this repo, mark the repository as safe rather than changing OS-level ownership:

```
git config --global --add safe.directory <absolute path to this repo>
```

Use forward slashes on Windows (`C:/path/to/repo`); quote the path on macOS / Linux (`"$HOME/path/to/repo"`).

## Project-Specific Reminders

Add domain-specific gotchas here. These are the things that aren't obvious from reading the code and that an agent would otherwise have to learn the hard way. This section, plus Runtime Environment and Common Tasks above, is where your project's own conventions belong — adding sections here always merges cleanly on `treaty update`.

- **Purpose:** figures for the PI (Maiken), first for a grant. She wants a simple bar plot of NE level in Wake, NREM and REM, with basic stats, as PDF/SVG/AI. Keep the figure style close to her template (bars, one connected square per mouse, significance brackets). Write anything meant for her in plain terms.
- **Source data is shared lab data.** Read it in place, never modify it, and never copy `.mat` files into this repo. The remote (`origin`, GitHub) is public: push code, `results/`, `figures/` and `reports/` only, never data.
- **"Relative to NREM" means subtracting, not dividing.** In the current files `ne` is ΔF/F (%) against a 405 fit over the whole recording, so every recording is centred near 0 and NREM is close to 0. A ratio to NREM would divide by about zero. Within-mouse stats are the same for raw and NREM-subtracted values; a test checks this.
- **One data point per mouse.** Stats compare the per-mouse state means: RM ANOVA, then paired t-tests with Holm correction (shown on the figure), with Friedman and Wilcoxon as checks. Never treat seconds as independent samples. With n = 7, the smallest Holm-corrected Wilcoxon p possible is 0.047, so Wilcoxon can't produce stars beyond `*`.
- **New data formats:** change `load_recording` only. It must return `(ne, ne_fs, scores)`, with 1-s scores coded 0 Wake, 1 NREM, 2 REM. If the new scores use other codes (e.g. 4/5 for High/Low Alertness wake in `wake-ne-analysis`), map them there. Check how the new `ne` was normalized before reading "relative" values.
- **Mouse selection:** the source folder has 11 saline files. `sal_15` is an ACh sensor, not NE, and `sal_477/484/486` have no REM scored. By folder name (`20220807_DPH_580_569`, …), the saline sessions are the controls of a diphenhydramine (DPH) experiment. Most of these mice also appear in the ChR2 opto group; whether that matters for a "control" label is unconfirmed.
