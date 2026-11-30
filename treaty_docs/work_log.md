# Work Log

Prepend new session notes to the top of this file.

Rotation policy: the live log holds at most the **5 most recent unique calendar dates**. When a new date would push the file past 5 unique dates, move the oldest 5 dates as a chunk into a new file at `work_log_archive/work_log_<earliest>_to_<latest>.md`. The live file always holds at most 5 unique dates; each archive file always holds exactly 5.

If today's date already has a `## YYYY-MM-DD` header at the top, add a new `###` session subsection under it rather than starting a second `## YYYY-MM-DD` header for the same date.

Update this log at the end of any substantive work session unless the user explicitly asks not to document it. **The log records decisions about the project, not the content of the work produced** — the diff already says what changed. See [Work Log Discipline](treaty_conventions.md#work-log-discipline) for what counts as substantive and what to skip.

## 2026-11-30

### `output/` split into `results/` and `figures/` (claude-opus-5-5, effort low)

- User found `output/` too generic. Tables and `stats_summary.txt` now go to `results/`, PDF/SVG/PNG to `figures/`; files moved with `git mv`, so history follows them.
- `--out DIR` replaced by `--dataset NAME`, which writes to `results/NAME/` and `figures/NAME/`. Default (no name) is the top level of both folders. Chosen so a new dataset keeps the same split without two path flags.
- Links in the report, README, project overview, AGENTS.md and next steps now point to the new places. Every relative link was checked to exist.
- Regenerating with the default settings leaves the CSVs and `stats_summary.txt` byte-identical. The PDF/SVG differ only in creation date and random clip-path IDs, so the committed figure files were kept.
- Verification:
  - `python ne_by_state.py`; `python -m pytest -q tests` (3 passed); `black -l 110 --check ne_by_state.py tests`
  - `~/.local/venvs/treaty/bin/treaty validate .`

## 2026-11-29

### Executive report; remote added (claude-opus-5-5, effort low)

- Project renamed by the user to `ne-sleep-state-analysis`; GitHub remote `origin` added at the user's request and `main` pushed. The GitHub repo is public, like the sibling analysis repos; AGENTS.md updated to say only code, `output/` and `reports/` go there.
- Short report in `reports/2026-11-29_ne_by_sleep_state.md`, following the `GlucoseProjectFiberNE/reports/` style (dated file, header line naming code/commit/results, Summary → method → results → caveats → next steps). Written in plain terms for the PI; recommends the plain ΔF/F figure.
- No analysis change; numbers taken from `output/` as produced at `0144ff1`.
- Revised on user feedback: both figure versions (ΔF/F and relative to NREM) now in the Summary side by side, with how B came about; the reason for subtracting rather than dividing is spelled out with the per-mouse ratios; the injection caveat explains what being "in Wake" means. Checked the raw TDT tanks (`StoresListing.txt`, stores 405/465/560/Fi/Pu1/Tick) and `saline_injections.m`: no injection marker anywhere, so injection times would have to come from Mie.
- Added a plain-language appendix of terms, linked from numbered superscripts at each term's first use. The user kept only RM ANOVA, Holm and Friedman/Wilcoxon; dF/F, SEM, p-values, paired t and one-value-per-mouse were judged too basic for the readers. Every mention of a file, figure or commit in the report is now a clickable link.
- Verification:
  - `~/.local/venvs/treaty/bin/treaty validate .`

### Grant figure: NE level in Wake/NREM/REM; repo created (claude-opus-5-5, effort low)

- Request (PI, by email via the user): NE level in Wake, NREM and REM for 5–6 control mice, a simple bar plot like her template (PNG on the user's Desktop, `~/Desktop/figure_demo`), basic stats, PDF/AI/SVG. She suggested normalizing to NREM.
- Dataset chosen: saline mice of Mie's 2022 collection (`20231006_new_data_for_testing_the_model/Mie_newdata/preprocessed_data/`), found via the user's `wake-ne-analysis` repo. That repo's `data/mie_groups_20261021/` copies have relabeled wake (4/5); the originals with 0/1/2 scores are used here. 7 of 11 files kept: `sal_15` is an ACh sensor, and `sal_477/484/486` have no REM scored. All 7 kept rather than trimming to her "5–6".
- "Normalize to NREM" = subtract the NREM mean. A ratio is meaningless because `ne` is ΔF/F against a whole-recording 405 fit, so NREM sits near 0. Both versions made; the user was told the plain ΔF/F figure is the more transparent one. Stats are identical for both.
- Per-mouse means over all seconds of each state, first 300 s skipped (as in `wake-ne-analysis`). Stats on per-mouse values: RM ANOVA → paired t, Holm (on the figure); Friedman / Wilcoxon as checks. Sensitivity: dropping 30 s after each state change, because NE lags state transitions.
- Result: Wake 1.69 ± 0.35, NREM −0.37 ± 0.11, REM −4.56 ± 0.46 % ΔF/F; Wake > NREM > REM in 7/7 mice; ANOVA F(2,12) = 77, p = 1.4e-7; pairwise Holm p 0.001 / 0.0002 / 0.0002. Unchanged in the 30-s sensitivity check.
- Colours keep her yellow/blue/purple but are made more distinct: her blue and purple failed the colourblind check of the dataviz palette validator (deutan ΔE 2.8). New set passes (ΔE ≥ 10).
- Started as a loose folder, then turned into this repo at the user's request (template v0.11.1, same answers as `GlucoseProjectFiberNE`, which stays on v0.10.0; treaty CLI in `~/.local/venvs/treaty` upgraded 0.10.0 → 0.11.1 to match). Script got CLI options and a single `load_recording` hook, because the PI may send new data.
- Verification:
  - `python -m pytest -q tests`: 3 passed
  - `black -l 110 --check ne_by_state.py tests`: clean
  - rerun of `ne_by_state.py` after the refactor: `stats_summary.txt` identical to the first run apart from the header line
  - `~/.local/venvs/treaty/bin/treaty validate .`

<!--
Each session entry follows this shape:

## YYYY-MM-DD

### Short title for what was done (model + version, effort/thinking mode, token budget if known)

- bullet describing what was added or changed
- another bullet — keep them high-level and user/agent-facing, not implementation play-by-play
- if relevant, intended profiling signal or measurement:
  - what to look for in logs / output
  - what numbers were observed
- Verification:
  - the exact command(s) that were actually run
  - what passed / what was confirmed

Model / effort / token info goes in the parentheses after the `###` title when available from the system. Use whatever the model or interface actually reports — do not estimate or hallucinate. Omit any field that the interface does not surface.

- **Model**: the version string the interface reports (e.g. `grok-4.3`, `gpt-4o`, `claude-opus-4-7`).
- **Effort / thinking mode**: the effort knob the interface reports (e.g. `high`, `low`, `extended thinking`). Omit if no such knob exists or its setting is not surfaced.
- **Token budget**: **output tokens for the session** (output + thinking/reasoning tokens for models that report them separately, e.g. Claude with extended thinking). This is the cleanest cross-agent proxy for "amount produced." Omit if the interface does not surface a count.

Purely human-driven work can use `(human)`. Mixed human + agent sessions can combine them, e.g. `(human + grok-4.3, high)`.

Keep the parenthetical compact. Examples:
- `(grok-4.3, high, ~18k out)`
- `(gpt-4o, high, ~22k out)`
- `(claude-opus-4-7, extended thinking, ~30k out)`
- `(grok-4.3, low)`

Newest entry goes on top. If the session did multiple distinct pieces of work, use multiple `###` subsections under one `##` date header.
-->
