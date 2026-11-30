"""NE level in Wake, NREM and REM sleep, per mouse, with within-mouse stats and a bar figure.

First use (2026-11, Maiken's grant): the saline (control) mice of Mie's 2022 collection, read-only from
  BrainFlowZZZ/20231006_new_data_for_testing_the_model/Mie_newdata/preprocessed_data/sal_<id>.mat
Each file has 1-s `sleep_scores` (0 Wake, 1 NREM, 2 REM) and `ne` = 100 * (465 - fitted 405) / fitted 405,
smoothed ~1 s, at ~10.17 Hz (preprocess_sleep_data.m). The fit spans the whole recording, so every
recording is centred near 0 and NE is in % dF/F relative to that recording's own baseline.

Per mouse: mean NE over all seconds of each state, skipping the first `--skip-s` seconds.
"Relative to NREM" = state mean minus that mouse's NREM mean (dF/F is centred near 0, so a ratio to
NREM would divide by ~0). Within-mouse stats are identical for raw and NREM-subtracted values.

New data in another format: adapt `load_recording` only; everything downstream takes (ne, fs, scores).

Usage: python ne_by_state.py [--src DIR] [--pattern 'sal_{mouse}.mat'] [--mice 569 578 ...] [--dataset NAME]
Writes stats tables to results/ and figures to figures/ (or results/NAME/ and figures/NAME/).
"""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import stats
from statsmodels.stats.anova import AnovaRM
from statsmodels.stats.multitest import multipletests

DEFAULT_SRC = Path(
    "/gpfs/fs3/archive/dkell12_lab/BrainFlowZZZ/20231006_new_data_for_testing_the_model/"
    "Mie_newdata/preprocessed_data"
)
# Saline mice with all three states scored. Left out: sal_15 (ACh sensor), sal_477/484/486 (no REM).
DEFAULT_MICE = [569, 578, 580, 588, 592, 600, 602]
STATES = {0: "Wake", 1: "NREM", 2: "REM"}
COLORS = {"Wake": "#D9A520", "NREM": "#2F7ED8", "REM": "#B0559E"}  # validated: CVD dE >= 10
PAIRS = [("Wake", "NREM"), ("NREM", "REM"), ("Wake", "REM")]


def load_recording(path):
    """Return (ne, ne_fs, scores): NE trace, its sampling rate (Hz), 1-s sleep scores (0/1/2)."""
    m = sio.loadmat(path, squeeze_me=True)
    return np.asarray(m["ne"], float), float(m["ne_frequency"]), np.asarray(m["sleep_scores"], float)


def per_second_ne(ne, fs, scores):
    """Mean NE in each complete 1-s score bin; returns arrays of equal length."""
    n = min(len(scores), int(len(ne) / fs))
    edges = np.floor(np.arange(n + 1) * fs).astype(int)
    sec_ne = np.add.reduceat(ne[: edges[-1]], edges[:-1]) / np.diff(edges)
    return sec_ne, scores[:n]


def state_means(sec_ne, scores, skip_s=300, guard_s=0):
    """Mean NE per state; guard_s drops that many seconds after each state change."""
    idx = np.arange(len(scores))
    keep = idx >= skip_s
    if guard_s:
        change = np.r_[True, scores[1:] != scores[:-1]]
        last_change = np.maximum.accumulate(np.where(change, idx, 0))
        keep &= idx - last_change >= guard_s
    out = {}
    for code, name in STATES.items():
        sel = keep & (scores == code) & np.isfinite(sec_ne)
        out[name] = sec_ne[sel].mean() if sel.any() else np.nan
        out[f"n_{name}_s"] = int(sel.sum())
    return out


def stars(p):
    return "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else "n.s."


def run_stats(df):
    """RM ANOVA + Friedman over the three states; paired t and Wilcoxon post hoc, Holm-corrected."""
    long = df.melt(id_vars="mouse", value_vars=list(STATES.values()), var_name="state", value_name="ne")
    aov = AnovaRM(long, "ne", "mouse", within=["state"]).fit().anova_table.iloc[0]
    fried = stats.friedmanchisquare(*(df[s] for s in STATES.values()))
    rows = []
    for a, b in PAIRS:
        d = df[a] - df[b]
        t = stats.ttest_rel(df[a], df[b])
        w = stats.wilcoxon(df[a], df[b])
        rows.append(
            dict(
                comparison=f"{a} vs {b}",
                mean_diff=d.mean(),
                sem_diff=d.sem(),
                t=t.statistic,
                p_t=t.pvalue,
                p_wilcoxon=w.pvalue,
                n_mice_a_gt_b=int((d > 0).sum()),
            )
        )
    pw = pd.DataFrame(rows)
    pw["p_t_holm"] = multipletests(pw.p_t, method="holm")[1]
    pw["p_wilcoxon_holm"] = multipletests(pw.p_wilcoxon, method="holm")[1]
    return aov, fried, pw


def plot(df, pw, relative, path_stem):
    names = list(STATES.values())
    vals = df[names].copy()
    if relative:
        vals = vals.sub(df["NREM"], axis=0)
    x = np.arange(3)
    plt.rcParams.update(
        {"pdf.fonttype": 42, "svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9}
    )
    fig, ax = plt.subplots(figsize=(2.3, 3.2))
    ax.bar(
        x,
        vals.mean(),
        width=0.7,
        color=[COLORS[s] for s in names],
        edgecolor="#333333",
        linewidth=0.8,
        yerr=vals.sem(),
        capsize=3,
        error_kw=dict(elinewidth=0.8, capthick=0.8, ecolor="#333333"),
        zorder=1,
    )
    for _, r in vals.iterrows():
        ax.plot(x, r.values, color="#555555", lw=0.7, zorder=2)
        ax.plot(x, r.values, "s", ms=4.5, mfc="white", mec="#222222", mew=0.8, zorder=3)
    ax.axhline(0, color="#333333", lw=0.8)
    # significance brackets: paired t, Holm-corrected
    top = np.nanmax(vals.values)
    span = top - min(np.nanmin(vals.values), 0)
    h, step = 0.04 * span, 0.11 * span
    for a, b, level in [("Wake", "NREM", 0), ("NREM", "REM", 0), ("Wake", "REM", 1)]:
        p = pw.loc[pw.comparison == f"{a} vs {b}", "p_t_holm"].iloc[0]
        i, j = names.index(a), names.index(b)
        y = top + step * (level + 0.6)
        ax.plot([i + 0.05, i + 0.05, j - 0.05, j - 0.05], [y, y + h, y + h, y], color="#222222", lw=0.8)
        ax.text((i + j) / 2, y + h, stars(p), ha="center", va="bottom", fontsize=9 if p < 0.05 else 7)
    ax.set_ylim(top=top + step * 2.6)
    ax.set_xticks(x, names)
    ax.set_xlim(-0.6, 2.6)
    ax.set_ylabel("NE, ΔF/F (%) relative to NREM" if relative else "NE, ΔF/F (%)")
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_title(f"n = {len(df)} mice", fontsize=8, color="#444444")
    fig.tight_layout()
    for ext in ("pdf", "svg", "png"):
        fig.savefig(f"{path_stem}.{ext}", dpi=300)
    plt.close(fig)


def summary_lines(df, aov, fried, pw, pw_guard, mice, skip_s, guard_s):
    rel = df[list(STATES.values())].sub(df["NREM"], axis=0)
    n = len(df)
    return [
        f"n = {n} mice ({', '.join(map(str, mice))}); first {skip_s} s skipped.",
        "NE = % dF/F (465 vs fitted 405, whole-recording fit); per-mouse mean over all seconds of each state.",
        "",
        "Mean ± SEM, % dF/F (raw | relative to NREM):",
        *[
            f"  {s:5s} {df[s].mean():6.2f} ± {df[s].sem():.2f}   |  {rel[s].mean():6.2f} ± {rel[s].sem():.2f}"
            for s in STATES.values()
        ],
        "",
        f"One-way repeated-measures ANOVA: F({aov['Num DF']:.0f},{aov['Den DF']:.0f}) = {aov['F Value']:.2f}, "
        f"p = {aov['Pr > F']:.2g}",
        f"Friedman (non-parametric check): chi2(2) = {fried.statistic:.2f}, p = {fried.pvalue:.2g}",
        "",
        "Post hoc, paired t-tests, Holm-corrected (stars on the figure); Wilcoxon signed-rank as a check:",
        *[
            f"  {r.comparison:14s} diff {r.mean_diff:6.2f} ± {r.sem_diff:.2f}  t = {r.t:6.2f}  "
            f"p_holm = {r.p_t_holm:.2g} ({stars(r.p_t_holm)})  Wilcoxon p_holm = {r.p_wilcoxon_holm:.2g}  "
            f"[{r.n_mice_a_gt_b}/{n} mice first > second]"
            for r in pw.itertuples()
        ],
        "",
        f"Sensitivity: dropping the first {guard_s} s after every state change (NE lags state transitions):",
        *[
            f"  {r.comparison:14s} diff {r.mean_diff:6.2f}  p_holm = {r.p_t_holm:.2g}"
            for r in pw_guard.itertuples()
        ],
        "",
        "Seconds per state per mouse:",
        df[["mouse"] + [f"n_{s}_s" for s in STATES.values()]].to_string(index=False),
    ]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--src", type=Path, default=DEFAULT_SRC, help="folder with the per-mouse files")
    ap.add_argument("--pattern", default="sal_{mouse}.mat", help="file name, {mouse} = mouse ID")
    ap.add_argument("--mice", nargs="+", default=DEFAULT_MICE, help="mouse IDs to include")
    ap.add_argument("--skip-s", type=int, default=300, help="seconds skipped at recording start")
    ap.add_argument(
        "--guard-s", type=int, default=30, help="sensitivity check: s dropped after state changes"
    )
    ap.add_argument(
        "--dataset", default="", help="subfolder name under results/ and figures/ for a non-default dataset"
    )
    args = ap.parse_args(argv)
    root = Path(__file__).parent
    res_dir, fig_dir = root / "results" / args.dataset, root / "figures" / args.dataset
    res_dir.mkdir(parents=True, exist_ok=True)
    fig_dir.mkdir(parents=True, exist_ok=True)

    per_mouse, guarded = [], []
    for mid in args.mice:
        sec_ne, scores = per_second_ne(*load_recording(args.src / args.pattern.format(mouse=mid)))
        per_mouse.append(dict(mouse=mid, **state_means(sec_ne, scores, args.skip_s)))
        guarded.append(dict(mouse=mid, **state_means(sec_ne, scores, args.skip_s, args.guard_s)))
    df, dg = pd.DataFrame(per_mouse), pd.DataFrame(guarded)
    missing = df[df[list(STATES.values())].isna().any(axis=1)]
    if len(missing):
        raise SystemExit(f"Mice missing a state, drop them with --mice: {missing.mouse.tolist()}")
    df.to_csv(res_dir / "ne_by_state_per_mouse.csv", index=False, float_format="%.4f")

    aov, fried, pw = run_stats(df)
    pw.to_csv(res_dir / "ne_by_state_pairwise_stats.csv", index=False, float_format="%.6g")
    _, _, pw_guard = run_stats(dg)

    lines = summary_lines(df, aov, fried, pw, pw_guard, args.mice, args.skip_s, args.guard_s)
    (res_dir / "stats_summary.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))

    plot(df, pw, relative=True, path_stem=fig_dir / "ne_by_state_relative_to_NREM")
    plot(df, pw, relative=False, path_stem=fig_dir / "ne_by_state_dFF")


if __name__ == "__main__":
    main()
