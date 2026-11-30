# Project Overview

This document orients a new agent (or human collaborator) to the codebase. It's the single most valuable artifact for getting useful work done quickly. Keep it current — when the active code path changes, update the relevant sections here.

## What This Repo Is

A small analysis repo that makes publication-style figures of **norepinephrine (NE) level across sleep states** (Wake, NREM, REM) from fiber photometry (GRAB-NE) recorded together with EEG/EMG sleep scoring. It was started in November 2026 for a grant figure requested by the PI (Maiken). The first dataset is the saline control mice of Mie's 2022 collection; the PI may send new data.

One script, [`ne_by_state.py`](ne_by_state.py), goes from per-mouse `.mat` files to per-mouse state means, within-mouse statistics, and two bar figures (PDF/SVG/PNG). Python 3.11 with numpy, scipy, pandas, statsmodels and matplotlib.

## Active Runtime Path

### 1. Entrypoint

[`ne_by_state.py`](ne_by_state.py), `main()`

- CLI options: `--src` (data folder), `--pattern` (file name with `{mouse}`), `--mice`, `--skip-s` (start of recording dropped, default 300 s), `--guard-s` (sensitivity check, default 30 s), `--dataset` (subfolder under `results/` and `figures/` for another dataset).
- Stops with an error if any mouse lacks one of the three states.

### 2. Pipeline steps (all in `ne_by_state.py`)

- `load_recording`: reads one file and returns `(ne, ne_fs, scores)`. **The only function to change for a new data format.**
- `per_second_ne`: averages NE within each 1-s score bin and drops incomplete seconds at the end.
- `state_means`: per-state mean NE, skipping the start of the recording and, for the sensitivity check, the seconds right after each state change.
- `run_stats`: repeated-measures ANOVA and Friedman across states; paired t-tests and Wilcoxon post hoc, Holm-corrected.
- `plot`: bars (mean ± SEM), one connected square per mouse, brackets from the Holm-corrected paired t-tests. Text stays editable (`pdf.fonttype 42`, `svg.fonttype none`) so the figure opens cleanly in Illustrator.

## Repo Structure Map

```text
ne-sleep-state-analysis/
|- AGENTS.md
|- CLAUDE.md                 # pointer to AGENTS.md
|- project_overview.md
|- README.md
|- ne_by_state.py            # the whole analysis
|- tests/test_ne_by_state.py
|- results/                  # CSV tables + stats_summary.txt (tracked)
|- figures/                  # PDF/SVG/PNG figures (tracked)
|- reports/                  # dated write-ups of results (Markdown)
|- treaty_docs/
|  |- treaty_conventions.md
|  |- next_steps.md
|  |- work_log.md
|  |- work_log_archive/
|- .copier-answers.yml       # treaty template pin
```

## What Looks Active vs. Legacy

### Active / relevant now

- [`ne_by_state.py`](ne_by_state.py)
- [`tests/test_ne_by_state.py`](tests/test_ne_by_state.py)

### Likely older or secondary

- None yet.

## Authored vs. Derived

### Authored — hand-edit these

- [`ne_by_state.py`](ne_by_state.py): generates everything in `results/` and `figures/`.

### Derived — never hand-edit; regenerate instead

- [`results/`](results/) and [`figures/`](figures/): regenerate with `python ne_by_state.py` (or with `--dataset NAME` for another dataset, which writes to `results/NAME/` and `figures/NAME/`). Figure tweaks the PI asks for go in `plot`, not in Illustrator.
- [`.copier-answers.yml`](.copier-answers.yml): written by `treaty init` / `treaty update`.

## Tests And Fixtures

- [`tests/`](tests/): fast unit tests on synthetic arrays (binning, skip/guard windows, and that NREM subtraction doesn't change the stats). They don't read real data.
- No fixtures. The real data lives outside the repo (below).

## User Data Expectations

Current source (read-only, shared lab data):
`/gpfs/fs3/archive/dkell12_lab/BrainFlowZZZ/20231006_new_data_for_testing_the_model/Mie_newdata/preprocessed_data/sal_<mouse>.mat`

Each file (MATLAB v5) holds:

- `sleep_scores`: one value per second, 0 Wake, 1 NREM, 2 REM (`num_class = 3`).
- `ne`: GRAB-NE ΔF/F (%) at `ne_frequency` ≈ 10.17 Hz. Made by `preprocess_sleep_data.m` (`.../20231006_new_data_for_testing_the_model/preprocess_sleep_data/`): 405 fitted to 465 over the whole recording, `100 * (465 − fit) / fit`, 1000-sample (~1 s) moving average, ×100 downsampling. The fit makes each recording average about 0.
- Also `eeg`, `emg`, `eeg_frequency` (unused here).

Raw sources (TDT tanks, Viewpoint `.exp`, sleep-score `.xlsx`) are in `.../Mie_newdata/saline_injection/<mouse>_sal/`, with the conversion script `saline_injections.m`.

## Practical Mental Model

1. [`README.md`](README.md)
2. [`results/stats_summary.txt`](results/stats_summary.txt): the current numbers
3. [`ne_by_state.py`](ne_by_state.py), top docstring and then `main`
4. [`treaty_docs/next_steps.md`](treaty_docs/next_steps.md)

## Questions Worth Clarifying Later

- What format the PI's new data comes in, and how its NE was normalized (this decides what "relative to NREM" can mean).
- Whether mice that are also in the ChR2 opto group count as "control" for the grant's purpose.
- Whether the saline injection itself (time not stored in the files) should be cut out of the Wake average.
