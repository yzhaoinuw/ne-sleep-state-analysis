# NE level across sleep states

Bar figure and basic statistics of norepinephrine (GRAB-NE fiber photometry) level in Wake, NREM and REM sleep, one value per mouse. Made for a grant figure requested by the PI (November 2026).

## Current result (7 saline control mice)

NE is highest in Wake, lower in NREM and lowest in REM in all 7 mice (repeated-measures ANOVA p = 1.4e-7; every pairwise difference p ≤ 0.001, paired t-tests, Holm-corrected). Full numbers: [`results/stats_summary.txt`](results/stats_summary.txt). Short write-up: [`reports/2026-11-29_ne_by_sleep_state.md`](reports/2026-11-29_ne_by_sleep_state.md).

| Figure | Files |
|---|---|
| ΔF/F (%) per state | `figures/ne_by_state_dFF.{pdf,svg,png}` |
| Same, relative to NREM (NREM mean subtracted) | `figures/ne_by_state_relative_to_NREM.{pdf,svg,png}` |

Per-mouse values: `results/ne_by_state_per_mouse.csv`. Pairwise tests: `results/ne_by_state_pairwise_stats.csv`.

## Run

```
module load miniforge3/25.11.0-1 && conda activate glucose_ne_spectra
python ne_by_state.py                       # default dataset -> results/ + figures/
python ne_by_state.py --help                # options for another dataset
python -m pytest -q tests
```

## Input

One `.mat` file per mouse with `ne` (ΔF/F %), `ne_frequency` (Hz) and `sleep_scores` (one per second: 0 Wake, 1 NREM, 2 REM). For other formats, adapt `load_recording` in `ne_by_state.py`. Data stays outside this repo; see [`project_overview.md`](project_overview.md#user-data-expectations).

## Method in brief

- Each mouse's NE is averaged over every second scored in each state. The first 5 min of each recording are skipped.
- "Relative to NREM" subtracts the mouse's NREM mean. The NE signal is centred near 0, so dividing by NREM would not make sense.
- Statistics use one value per mouse. Repeated-measures ANOVA, then paired t-tests with Holm correction (stars on the figure). Friedman and Wilcoxon signed-rank tests are reported as checks.
- Sensitivity check: dropping the 30 s after each state change (NE takes a few seconds to follow a state change) gives the same conclusions.
