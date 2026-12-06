# Complementary figure — Ipiranga dengue Rt, 2025

This folder holds **one** figure: a publication-quality rendering of the dengue
effective reproduction number series for Ipiranga (PR) in 2025, drawn from the verified
weekly output of the case study. It exists as a complement to the case study, not as one
of the manuscript figures.

| File | Content |
| --- | --- |
| `make_rt_complementary.py` | the generator — reads the verified CSV, draws the figure |
| `ipiranga_rt_2025_complementary.png` | 300 dpi raster |
| `ipiranga_rt_2025_complementary.pdf` | vector |

```bash
python case_studies/01_ipiranga_dengue_rt/figures/make_rt_complementary.py
```

## What it is not

* It is **not** the archived plot. The archived plot is
  `artifacts/figures/ipiranga_rt_2025.png` (plot id 2735), it is byte-identical to what
  the investigation produced, and it is never redrawn.
* It is **not** the reproduction figure. That one is
  `verification/outputs/rt_2025.png`, written by `reproducibility/reproduce_rt.py`, and
  its purpose is to be compared pixel by pixel with the archived plot.
* It is **not** a manuscript figure. The eight figures typeset in the manuscript are
  inventoried in `../../figures/manuscript/MANIFEST.csv`.

## Numbers

Nothing is recomputed. The script reads
`../verification/outputs/rt_weekly_reproduced.csv`, which the 2026-11-25 verification
pass produced by re-executing the archived estimator on the archived data, and it refuses
to draw anything that is not the 52-week 2025 series. Current run: **52 weeks, 137
notified cases, 12 weeks whose 95% CrI lies entirely above 1**.

## The two label corrections

Both are terminology, not analysis. No number changes.

| Label | Before | Now | Why |
| --- | --- | --- | --- |
| Left axis | "notified cases / week" | **"Notified dengue cases (n)"** | States the unit and the disease; the bars are weekly notified counts, not a rate. `inc100k` is in the CSV and is not plotted |
| Interval | "Rt 95% CI" | **"95% CrI"** | The Cori et al. (2013) posterior is Gamma and the bounds are its 2.5th and 97.5th percentiles: a **credible** interval. Calling it a confidence interval is an error |

The same wording still appears in `reproducibility/reproduce_rt.py` and in the archived
plot, deliberately: that figure exists to be compared against the archived plot, and
rewriting its legend would invalidate the archived comparison. A `TERMINOLOGY` note in
that script records the distinction, and the corrected wording lives here, where the
figure is meant to be read rather than diffed.

## Style

The house style (fonts, grid, spines, palette, 300 dpi) is the same as
`section_05_deployment_and_use/scripts/make_section5_figures.py`, so the quantitative
figures of this repository read as one set. The values are copied into the script rather
than imported, so it runs from inside the case-study directory without reaching into
another part of the repository.
