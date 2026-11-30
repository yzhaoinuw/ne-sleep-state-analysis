# Next Steps

Use this checklist alongside `work_log.md`.

## Currently Hot

Active threads — read these first to know what work is in flight:

- [Grant figure: NE by sleep state](#grant-figure-ne-by-sleep-state-claude-opus-5-5-effort-low): figures and stats are done for 7 saline mice. Next: the user confirms with the PI whether she has new data to use instead, and which version (ΔF/F or relative to NREM) she wants.

When an agent (or human) creates or significantly updates a thread/plan here, include model + version, effort/thinking mode, and token budget (if known) in parentheses after the thread name or at the end of the status line, using the same compact convention as `work_log.md`.

Other sections below are background or paused; treat them as reference unless a new request reopens them.

## Grant figure: NE by sleep state (claude-opus-5-5, effort low)

Status: first version done 2026-11-29 (`results/`, `figures/`); executive report in `reports/2026-11-29_ne_by_sleep_state.md`. Not yet sent to the PI.

Remaining work:

- [ ] User to confirm with the PI whether she has new data (her email suggests so). If yes: get its format, how NE was normalized, and how sleep was scored, then adapt `load_recording` and run with `--dataset <dataset>`.
- [ ] Send the figure. The ΔF/F version is recommended; the relative-to-NREM version is what she suggested. Explain in one line why "relative" means a difference, not a ratio.
- [ ] Open, if she cares: whether mice also in the ChR2 opto group count as "controls"; whether to cut the saline injection out of Wake. Its time is in neither the `.mat` files nor the raw TDT tanks; only Mie could supply it.
