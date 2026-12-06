#!/usr/bin/env python3
"""Draw the complementary Ipiranga figure, in the repository house style.

What this figure is
-------------------
A publication-quality rendering of the dengue Rt series for Ipiranga (PR), 2025,
intended as a **complement** to the case study. It is not the archived plot 2735 and it
is not a manuscript figure. The archived plot stays byte-identical in
``artifacts/figures/ipiranga_rt_2025.png`` and is never redrawn.

Where the numbers come from
---------------------------
``verification/outputs/rt_weekly_reproduced.csv``, which the 2026-11-25 verification pass
produced by re-executing the archived estimator on the archived data. Nothing is
recomputed here and no number is typed: the script reads the CSV and draws it. If the CSV
is not the 52-week 2025 series, the script refuses to run.

Labels
------
Two label corrections are applied here, and they are the reason this figure exists.

* The left axis says **"Notified dengue cases (n)"**. The counts are weekly notified
  cases, not an incidence rate; ``inc100k`` is in the CSV but is not plotted.
* The band and the interval are labelled **"95% CrI"** (credible interval), not "95% CI".
  The posterior of the Cori et al. (2013) estimator is a Gamma distribution, and the two
  reported bounds are its 2.5th and 97.5th percentiles: a credible interval. Calling it a
  confidence interval is a terminology error, not a stylistic choice.

The same wording appears in ``reproducibility/reproduce_rt.py`` and in the archived plot.
It is deliberately **not** changed there: that script exists to be compared, pixel by
pixel, against the archived plot, and rewriting its legend would invalidate the archived
comparison in ``verification/outputs/diagnostics_comparison.txt``. A comment at the label
site in that file records the distinction.

Usage
-----
    python case_studies/01_ipiranga_dengue_rt/figures/make_rt_complementary.py
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# --------------------------------------------------------------------------- #
# House style
#
# These values are identical to apply_style() in
# section_05_deployment_and_use/scripts/make_section5_figures.py, so that the
# complementary figures of this repository look like one set. They are copied rather
# than imported, because this script must run from inside the case-study directory
# without reaching into another part of the repository.
# --------------------------------------------------------------------------- #

DPI = 300
CASES_COLOR = "#9ec3dd"
CASES_EDGE = "#6b9cc4"
RT_COLOR = "#c0603a"
BAND_COLOR = "#e08a63"
SHADE_COLOR = "#f6d3bb"


def apply_style() -> None:
    """Apply the shared matplotlib style of this repository."""
    plt.rcParams.update({
        "figure.dpi": 120,
        "savefig.dpi": DPI,
        "font.family": "DejaVu Sans",
        "font.size": 8.5,
        "axes.titlesize": 9.5,
        "axes.labelsize": 8.5,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "legend.fontsize": 8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.color": "#d9d9d9",
        "grid.linewidth": 0.6,
        "axes.axisbelow": True,
        "pdf.fonttype": 42,
    })


def load(path: Path) -> pd.DataFrame:
    """Read the verified weekly series and refuse anything that is not 52 weeks of 2025."""
    frame = pd.read_csv(path)
    required = {"SE", "casos", "Rt", "lo", "hi", "week"}
    missing = required - set(frame.columns)
    if missing:
        raise SystemExit(f"{path} is missing column(s): {sorted(missing)}")
    if len(frame) != 52:
        raise SystemExit(
            f"expected the 52-week 2025 series, found {len(frame)} rows in {path}; "
            "refusing to draw a figure from an unexpected slice"
        )
    years = pd.to_datetime(frame["week"]).dt.year.unique().tolist()
    if years != [2025]:
        raise SystemExit(f"expected only 2025, found {years} in {path}")
    return frame.reset_index(drop=True)


def runs(mask, min_len: int):
    """Return (start, end) index runs where ``mask`` holds for at least ``min_len`` steps."""
    found, start = [], None
    for index, flag in enumerate(mask):
        if flag and start is None:
            start = index
        if not flag and start is not None:
            found.append((start, index - 1))
            start = None
    if start is not None:
        found.append((start, len(mask) - 1))
    return [(a, b) for a, b in found if b - a + 1 >= min_len]


def draw(frame: pd.DataFrame, out_dir: Path) -> list[str]:
    """Render the complementary figure and write PNG and PDF."""
    x = np.arange(len(frame))
    fig, left = plt.subplots(figsize=(7.2, 3.1))

    left.bar(x, frame["casos"], width=0.72, color=CASES_COLOR, edgecolor=CASES_EDGE,
             linewidth=0.4, label="Notified cases")
    left.set_ylabel("Notified dengue cases (n)")
    left.set_ylim(0, max(frame["casos"].max() * 1.45, 4))

    right = left.twinx()
    right.spines["top"].set_visible(False)
    right.fill_between(x, frame["lo"], frame["hi"], color=BAND_COLOR, alpha=0.25,
                       linewidth=0, label="95% CrI")
    right.plot(x, frame["Rt"], color=RT_COLOR, linewidth=1.6,
               label="Rt (posterior mean)")
    right.axhline(1.0, color="#39424f", linestyle=(0, (4, 3)), linewidth=0.8,
                  label="Rt = 1")
    right.set_ylabel("Effective reproduction number (Rt)")
    right.set_ylim(0, max(frame["hi"].max() * 1.18, 4))
    right.grid(False)

    for start, end in runs(list(frame["lo"] > 1), 2):
        right.axvspan(start - 0.5, end + 0.5, color=SHADE_COLOR, alpha=0.55, zorder=0)

    ticks = x[::6]
    left.set_xticks(ticks, [f"SE{int(v)}" for v in frame["SE"].iloc[ticks]],
                    rotation=0)
    left.set_xlabel("Epidemiological week (InfoDengue)")
    left.set_xlim(-1, len(frame))

    left.set_title("Ipiranga (PR) — dengue Rt, 2025", loc="left")

    handles = left.get_legend_handles_labels()
    handles_right = right.get_legend_handles_labels()
    order = [0, 1, 2, 3]
    labels = (handles[1] + handles_right[1])
    drawn = (handles[0] + handles_right[0])
    left.legend([drawn[i] for i in order], [labels[i] for i in order],
                loc="upper left", frameon=False, ncol=2,
                bbox_to_anchor=(0.0, 1.0))

    note = ("Cori et al. (2013) estimator, 7-week window, gamma prior, 52 weeks. "
            "Band: 95% credible interval. Shaded columns: 95% CrI entirely above 1.")
    fig.text(0.005, -0.02, note, fontsize=6.8, color="#5b6673", ha="left", va="top")

    out_dir.mkdir(parents=True, exist_ok=True)
    written = []
    # No timestamp in the PDF, so a re-run reproduces it byte for byte.
    for suffix, extra in (("png", {"dpi": DPI}),
                          ("pdf", {"metadata": {"CreationDate": None, "ModDate": None}})):
        path = out_dir / f"ipiranga_rt_2025_complementary.{suffix}"
        fig.savefig(path, bbox_inches="tight", facecolor="white", **extra)
        written.append(str(path))
    plt.close(fig)
    return written


def main() -> None:
    """Read the verified series, draw the complementary figure and report it."""
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--csv", type=Path,
                        default=here.parent / "verification/outputs/rt_weekly_reproduced.csv",
                        help="verified weekly series (default: the archived verification output)")
    parser.add_argument("--out", type=Path, default=here,
                        help="output directory (default: this folder)")
    args = parser.parse_args()

    apply_style()
    frame = load(args.csv)
    written = draw(frame, args.out)
    n_above = int((frame["lo"] > 1).sum())
    print(f"weeks: {len(frame)}  cases: {int(frame['casos'].sum())}  "
          f"weeks with CrI entirely above 1: {n_above}")
    for path in written:
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
