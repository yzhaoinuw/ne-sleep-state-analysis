# NE level in Wake, NREM and REM sleep: 7 saline control mice

*2026-11-29. Code: [`ne_by_state.py`](../ne_by_state.py) (`python ne_by_state.py`), results made at commit `0144ff1`. Results: [`output/`](../output/), all numbers in [`stats_summary.txt`](../output/stats_summary.txt). Made for the PI's grant figure.*

## Summary

- **NE is highest in Wake, lower in NREM and lowest in REM, in every one of the 7 mice** (Figure 1).
- **Two versions of the figure, same data and same stats:**
  - **A. ΔF/F as is**<sup>[1](#1-the-ne-signal-dff)</sup> (`output/ne_by_state_dFF`): each mouse's mean NE per state. Mean ± SEM<sup>[2](#2-sem-the-error-bars)</sup>, % ΔF/F: **Wake +1.7 ± 0.4, NREM −0.4 ± 0.1, REM −4.6 ± 0.5.** This is the data with no extra step, and the version we recommend.
  - **B. Relative to NREM** (`output/ne_by_state_relative_to_NREM`): made because the PI suggested normalizing to NREM. Each mouse's NREM mean is subtracted from all three of its states, so NREM is exactly 0: **Wake +2.1 ± 0.4, REM −4.2 ± 0.4.** It is a subtraction, not a division, because NREM is close to 0 in this signal (see [Data and method](#data-and-method)).
- **All differences are significant.**<sup>[3](#3-p-values-and-stars)</sup> Repeated-measures ANOVA<sup>[4](#4-repeated-measures-anova)</sup>: p = 1.4 × 10⁻⁷. Pairwise (paired t-tests<sup>[5](#5-paired-t-test)</sup>, Holm-corrected<sup>[6](#6-holm-correction)</sup>): Wake vs. NREM p = 0.001 (\*\*), NREM vs. REM p = 0.0002 (\*\*\*), Wake vs. REM p = 0.0002 (\*\*\*).
- The drop into REM is about twice the size of the Wake–NREM step.
- **The result is robust.** Non-parametric tests<sup>[7](#7-non-parametric-checks-friedman-and-wilcoxon)</sup> agree, and leaving out the 30 s after each state change (NE takes a few seconds to follow the state) gives the same answer.

| A. ΔF/F as is | B. Relative to NREM |
|---|---|
| ![NE by state, ΔF/F](../output/ne_by_state_dFF.png) | ![NE by state, relative to NREM](../output/ne_by_state_relative_to_NREM.png) |

*Figure 1. Mean NE in each state, as ΔF/F (A) and with each mouse's NREM mean subtracted (B). Bars: mean ± SEM over mice. Squares: one mouse, connected across states. Stars: paired t-tests, Holm-corrected, identical in A and B. Vector versions for the grant: `output/ne_by_state_dFF.{pdf,svg}` and `output/ne_by_state_relative_to_NREM.{pdf,svg}`; text stays editable in Illustrator.*

## Data and method

- **Mice:** 7 saline-injected mice from Mie's 2022 GRAB-NE fiber photometry collection with EEG/EMG sleep scoring (569, 578, 580, 588, 592, 600, 602). Of the 11 saline files, 4 were left out: one records ACh, not NE (`sal_15`), and three have no REM scored (`sal_477/484/486`). Source: `20231006_new_data_for_testing_the_model/Mie_newdata/preprocessed_data/`, read in place.
- **Recordings:** about 3.3 h analysed per mouse. Across mice, 37% of the time is Wake, 55% NREM and 8% REM (700–1,100 s of REM per mouse).
- **NE signal:** ΔF/F (%) of the 465 channel against the 405 channel fitted over the whole recording. So 0 is each recording's own average, not a biological zero. That is why NREM sits slightly below 0.
- **Why "relative to NREM" is a subtraction, not a division.** Because 0 is the recording's average and not "no NE", NREM sits close to 0 and slightly below it (−0.08 to −0.93 % across mice). Dividing by it means dividing by a small negative number:
  - **Wrong sign:** Wake ÷ NREM comes out negative and REM ÷ NREM positive.
  - **Arbitrary size:** each ratio mostly reflects how close that mouse's NREM happens to be to 0. Wake ÷ NREM is −1.3 in #600 and −15 in #580: 11× apart, although their Wake–NREM differences (+2.2 and +1.3 %) are less than 2× apart.

  ΔF/F is already a % change, so subtracting NREM gives "% above or below NREM" directly, which is how we read "normalize to NREM". A true ratio would need the raw fluorescence, not ΔF/F.
- **Per mouse:** NE is averaged over every second scored as each state. The first 5 min are skipped, as in our other NE analyses.
- **Stats on one value per mouse**<sup>[8](#8-why-one-value-per-mouse)</sup> (never on seconds): repeated-measures ANOVA, then paired t-tests with Holm correction. Friedman and Wilcoxon signed-rank tests as checks.

## Results

**Table 1. Mean NE per mouse, % ΔF/F.**

| Mouse | Wake | NREM | REM |
|---|---|---|---|
| 569 | +3.5 | −0.3 | −5.7 |
| 578 | +1.3 | −0.5 | −3.9 |
| 580 | +1.2 | −0.1 | −4.6 |
| 588 | +0.7 | −0.2 | −3.2 |
| 592 | +2.1 | −0.2 | −5.3 |
| 600 | +1.2 | −0.9 | −6.2 |
| 602 | +1.8 | −0.3 | −3.1 |
| **Mean ± SEM** | **+1.7 ± 0.4** | **−0.4 ± 0.1** | **−4.6 ± 0.5** |

**Table 2. Pairwise differences** (first state minus second, mean ± SEM over mice).

| Comparison | Difference, % ΔF/F | Range over mice | Mice in this direction | Holm p (paired t) |
|---|---|---|---|---|
| Wake vs. NREM | +2.1 ± 0.4 | +0.9 to +3.8 | 7 / 7 | 0.001 |
| NREM vs. REM | +4.2 ± 0.4 | +2.7 to +5.4 | 7 / 7 | 0.0002 |
| Wake vs. REM | +6.3 ± 0.7 | +3.9 to +9.2 | 7 / 7 | 0.0002 |

Checks:

- **Friedman:** p = 0.0009. **Wilcoxon, Holm-corrected:** p = 0.047 for each pair. With 7 mice that is the smallest p this test can give, so it can't show more than one star.
- **Leaving out 30 s after each state change:** differences +2.6, +4.2, +6.8 % ΔF/F, all p < 0.003.

## Caveats

- **ΔF/F is relative to each recording's average,** so the figure shows differences between states, not absolute NE levels. Comparing absolute NE between mice or groups would need another normalization.
- **These saline sessions are the controls of a diphenhydramine (DPH) experiment,** and most of these mice were also in the ChR2 opto group. Whether that matters for calling them "control" is not confirmed.
- **The saline injection may be inside the Wake average.** In these sessions each mouse got a saline injection, which means handling and a brief stress, so NE is likely high for a while afterwards. The mouse is awake then, so those minutes are scored Wake and enter the Wake mean like any other Wake second. Whether the injection fell inside the analysed recording, and when, is not recorded: the files and the raw recordings have no injection marker. If it is inside, it would push Wake NE up a little. The Wake > NREM difference is present in all 7 mice, so it is unlikely to come only from this, but it can't be ruled out without the injection times.
- n = 7 mice; sex not recorded in the files.

## Next steps

- The PI may have newer data for the grant. If so, the same script runs on it once its file format and NE normalization are known.
- The PI to choose between the two figure versions.

## Appendix: terms explained

The numbered superscripts in the text point here.

### 1. The NE signal, dF/F

The NE sensor (GRAB-NE) glows brighter when NE binds to it. It is read with two lights: 465 nm, where its brightness depends on NE, and 405 nm, where it doesn't. The 405 trace still follows everything else that changes brightness: slow bleaching, movement, blood flow. It is scaled to best match the 465 trace over the whole recording (the "fit"), and

  ΔF/F = (465 − fit) / fit × 100 %

is how far the NE channel is above or below what those non-NE effects predict. Because the fit spans the whole recording, each recording averages about 0, and all values are relative to that average.

### 2. SEM, the error bars

Mean ± SEM is the average over the 7 mice ± its standard error. SEM = SD / √n: it says how precisely the average is pinned down, and it shrinks as more mice are added. It is not how much mice differ from each other. That is the standard deviation (SD), here about 2.6 × the SEM (√7). The individual squares on the figure show the spread directly.

### 3. p-values and stars

A p-value is the chance of seeing a difference at least this large if NE were truly the same in the two states. A small p means chance alone is an unlikely explanation. It says how sure we can be that a difference exists, not how big it is; the size is the difference in % ΔF/F (Table 2). Stars: \* p < 0.05, \*\* p < 0.01, \*\*\* p < 0.001.

### 4. Repeated-measures ANOVA

One overall question first: does NE differ between the three states at all? "Repeated measures" means every mouse is measured in all three states, so states are compared within each mouse. Differences between mice, such as one mouse having higher values overall, are taken out and don't count as noise. A significant result says the states differ somewhere but not which ones; the pairwise tests answer that.

### 5. Paired t-test

Compares two states. For each mouse, take the difference (e.g. its Wake mean minus its NREM mean). The test asks whether the average of these 7 differences is far from 0 compared with how much they vary between mice. "Paired" means each mouse is its own control. These differences are the "Difference" column of Table 2.

### 6. Holm correction

Each test at p < 0.05 has a 5% chance of a false alarm. Three tests together have about a 14% chance that at least one is a false alarm. Holm's correction brings this back to 5% or less:

1. Sort the three p-values, smallest first.
2. Multiply the smallest by 3, the next by 2, the largest by 1.
3. If one comes out smaller than the one before it, raise it to that value, so the order is kept.
4. Compare each corrected p with 0.05 as usual.

The simpler Bonferroni correction multiplies all of them by 3. Holm gives the same protection and is never stricter. Here:

| Comparison | p before | × | Holm p |
|---|---|---|---|
| NREM vs. REM | 0.00007 | 3 | 0.0002 |
| Wake vs. REM | 0.0001 | 2 | 0.0002 |
| Wake vs. NREM | 0.0011 | 1 | 0.0011 |

### 7. Non-parametric checks: Friedman and Wilcoxon

The ANOVA and t-tests assume that the mouse-to-mouse differences roughly follow a bell curve, which can't really be checked with 7 mice. Friedman (three states, the counterpart of the ANOVA) and Wilcoxon signed-rank (two states, the counterpart of the paired t-test) don't assume this. They use only ranks: for Wake vs. NREM, whether each mouse's difference is positive or negative, and where its size ranks among the 7.

The price is that with few mice they can't reach small p-values. If there were no effect, all 128 (2⁷) patterns of up/down across 7 mice would be equally likely, and only 2 of them have all mice going the same way. So "7 of 7 mice agree" gives p = 2/128 = 0.016, the smallest possible. After Holm (× 3) that is 0.047: one star at most, however large the effect. This is why the stars on the figure come from the t-tests, and Wilcoxon is reported as a check.

### 8. Why one value per mouse

Each recording has thousands of seconds in each state, but seconds from the same mouse aren't independent: they share the mouse, its sensor expression and its fiber placement. Counting each second as a data point would make n run into the thousands and give tiny p-values. Those would only show that this mouse's seconds differ, not that the pattern holds across mice. The claim is about mice, so each mouse gives one mean per state, and n = 7.
