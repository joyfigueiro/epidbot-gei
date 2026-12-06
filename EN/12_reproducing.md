# 12. Reproducing everything, and what to expect

Expands **Section 3.4** (*Traceability and Reproducibility*) for the supplementary material
itself. This document is the practical test: run these commands and you should get exactly
these outcomes, including the three that fail on purpose.

Portuguese version: [`../PT/12_reproducao.md`](../PT/12_reproducao.md).

---

## 1. Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r analysis/requirements.txt
pip install -r figures/manuscript/src/requirements.txt   # only for Figures 1 and 2
```

`analysis/requirements.txt` is small on purpose: the tables are built with pandas, the
Section 4 figures with matplotlib and numpy, and nothing else.

## 2. The four commands

```bash
# 1. Section 4 tables: recompute from the corpus, compare with the archived marginals
python section_04_deployment_and_use/scripts/reproduce_section4.py --repo-root .

# 2. Section 4 figures: redraw from those tables
python section_04_deployment_and_use/scripts/make_section4_figures.py --repo-root .

# 3. The twelve group rows in three files still agree
python analysis/check_group_copies.py --repo-root .

# 4. Supplementary LaTeX tables, with invariant checks
python analysis/build_usage_tables.py --input data --output supplementary
```

## 3. Expected output

### Command 1 — ten passes, three designed failures

| Result | Check |
| --- | --- |
| pass | capability prevalence (n=141) matches `data/audit/capability_prevalence_gei.csv` for all five codes |
| pass | composition depth matches `data/audit/ncap_distribution.csv` |
| pass | co-occurrence matrix matches `data/audit/cooccurrence.csv` cell by cell |
| pass | objective distribution (n=186) matches `data/audit/objectives.csv` |
| pass | all-code prevalence (n=186) matches `data/audit/capability_prevalence.csv` |
| pass | context profile reproduces `data/audit/scope_profile.csv` |
| pass | sample funnel closes: 36 + 9 + 141 = 186 |
| pass | `S`-only stratum is not an objective code: 36 = 28 `META` + 8 `RES` |
| pass | weekday counts are additive: 6,967 = 6,967 |
| pass | group rows are **not** additive (expected): 10,937 > 6,967 |
| **FAIL** | tool-call extract present — no tool-call table exists; the "10,863 tool calls" figure is unsupported |
| **FAIL** | time series of activity present — only four cumulative snapshots and a weekday rhythm |
| **FAIL** | geographic or institutional distribution present — withheld by design |

The three failures are **findings, not bugs**. They are the script refusing to confirm
evidence that does not exist, which is the behaviour the manuscript claims. A run that made
them pass would be the problem.

Output: 18 derived tables and 12 LaTeX tables, plus `VERIFICATION_REPORT.md`.

### Command 3 — three copies, one truth

```
[pass] 12 groups x 7 shared columns agree across the three copies
[pass] active_users agrees wherever the canonical file reports it
```

Suppressed cells are allowed to differ from reported ones (the canonical file blanks
per-account rates below six accounts; the derived copy carries band midpoints for plotting).
Two *reported* values are not allowed to differ — which is exactly the error this script was
written to catch.

### Command 4 — supplementary tables

Validates that weekday counts sum to the message total and that no group row exceeds the
all-user total, then writes `table_s1`, `table_s2` and `table_s3`. Expected output is in
`supplementary/EXPECTED_OUTPUT.md`.

### Figures 1 and 2

```bash
python figures/manuscript/src/gei_figures.py figures/manuscript
```

Prints a JSON report per figure — canvas size, the three output paths, and any layout problem
found — and ends with `TOTAL ISSUES: 0`. The script measures every text block against its
container and samples every arrow against every panel, so a clean run is a machine-checked
claim, not an opinion. The archived clean run is `verification/layout_report.txt`.

**Figure 3 is not in this list** because it cannot be produced by any command. It is a screen
capture of a real session; see [`10_figures_and_tables.md`](10_figures_and_tables.md) and
[`../figures/manuscript/figure3/README.md`](../figures/manuscript/figure3/README.md).

## 4. What reproduction here does and does not mean

| Reproducible | Not reproducible |
| --- | --- |
| every table and chart in the supplement, from the archived data | the original investigations: re-issuing a natural-language request would take a different path |
| the arithmetic behind every number in Section 4 | the *orchestration* behind those numbers — no tool-call log exists |
| the Ipiranga estimator, from the archived data and code | the original plan and execution sequence of that case |
| Figures 1 and 2, from their script | Figure 3, by construction |

This is the distinction the manuscript draws between *traceability*, *re-execution* and
*computational reproducibility*, applied to the supplement itself.

## 5. If something disagrees

1. The manuscript wins over this repository; the repository wins over this page.
2. `reproduce_section4.py` writes its disagreements to `VERIFICATION_REPORT.md` — read that
   before reading anything else.
3. The canonical copies are `data/usage_by_group.csv` (platform aggregates) and the
   `derived/*.csv` files (Section 4 numbers). If a copy elsewhere disagrees, it is the copy
   that is wrong.
