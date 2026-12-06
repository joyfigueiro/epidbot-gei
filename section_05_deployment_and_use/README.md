# Section 4 — Generalized Epidemic Intelligence in practice

This folder holds the evidence for Section 4 of the manuscript. Section 3 explains
*how* EpidBot works; Section 4 asks *what the record shows when the architecture is
actually used*.

> **About the `5` in the folder and file names.** The manuscript merged Related Work
> into the Introduction, so the section documented here moved from 5 to 4. The names
> (`section_05_deployment_and_use/`, `SECTION5_METHODS.md`, `t5_*.tex`, `fig5_*.png`,
> `reproduce_section5.py`) were kept unchanged so that no link and no script breaks;
> the prose inside them was renumbered. `5` in a name is history, not a claim about
> the current manuscript.

The evidence base is not a set of constructed case studies. It is the operational
record of a live platform — 237 active accounts, 667 sessions and 6,967 messages over
the window that runs from 28 March to 10 November 2026 — together with 186
individually coded user requests.

> **On the length of the window.** The window runs from 28 March 2026 (first day of
> observation) to 10 November 2026 (last day of observation). That is **227 days
> elapsed** between the two endpoints — the value archived as `window_days` in
> `../data/audit/dashboard_payload_pseudonymised.json` — and **228 calendar days
> including both endpoints**. The two numbers describe one window counted two ways;
> the manuscript states one of them and never both in the same sentence. See
> [`methodology/PROVENANCE_REGISTER.md`](methodology/PROVENANCE_REGISTER.md) §P5.

## The argument of Section 4 — definitive subsection structure

Section 4 has four subsections. The evidence package keeps five folders, because the
first subsection draws on two distinct bodies of evidence; the mapping is explicit so
that no reader has to guess which folder feeds which subsection.

| Subsection | Question | Evidence folder(s) | Status |
| --- | --- | --- | --- |
| **4.1 Deployment and Usage Patterns** | Who used it, in which contexts, and how was that use distributed? | `01_deployment_and_user_base/` + `02_patterns_of_platform_use/` | counts verified; geography unavailable; no time series |
| **4.2 Epidemiological Requests and Analytical Objectives** | What were users trying to accomplish? | `03_epidemiological_requests/` | verified; sampling undocumented; coding provenance partial |
| **4.3 Composition of GEI Capabilities** | How were the five areas combined in real requests? | `04_gei_capability_composition/` | verified to the last cell |
| **4.4 GEI in Real-World Settings** | What does use look like in a real setting? | `05_real_world_settings/` + the external `missing-years-joinville` repository | one traced exemplar (E1) plus one external chain (E2) |

The two folder-to-subsection merges are deliberate:

- `01_` establishes scale and context structure; `02_` establishes the distribution of
  that activity (rhythm, concentration, depth). Both answer "deployment and usage
  patterns", and splitting them across two subsections would create a subsection with
  no interpretive content of its own.
- `05_` gains a second real-world case outside this repository: the Missing Years /
  Joinville analysis. It is a *coded request corpus plus a traced case plus one
  external reproducible chain*, not a collection of case studies.

## Structure

```
section_05_deployment_and_use/
├── 01_deployment_and_user_base/      README.md, derived/          -> 4.1
├── 02_patterns_of_platform_use/      README.md, derived/          -> 4.1
├── 03_epidemiological_requests/      README.md, CODING_GUIDE.md   -> 4.2
├── 04_gei_capability_composition/    README.md, derived/          -> 4.3
├── 05_real_world_settings/           README.md, EXAMPLE_INVENTORY -> 4.4
├── methodology/                      SECTION5_METHODS.md, CONSISTENCY_AUDIT.md,
│                                     VERIFICATION_REPORT.md, PROVENANCE_REGISTER.md,
│                                     DISCLOSURE.md
├── figures/                          fig5_1 … fig5_6 (PNG 300 dpi + PDF)
├── tables/                           t5_1 … t5_12 (LaTeX, booktabs)
└── scripts/                          reproduce_section5.py, make_section5_figures.py
```

The writing plan for the section is in
[`../SECTION_5_WRITING_GUIDE.md`](../SECTION_5_WRITING_GUIDE.md); the claim-to-evidence
map is in [`../SECTION_5_EVIDENCE_MATRIX.csv`](../SECTION_5_EVIDENCE_MATRIX.csv); the
item-by-item inventory of every figure, table and derived file — and whether the
manuscript uses it — is in
[`../SECTION_5_MATERIAL_INVENTORY.csv`](../SECTION_5_MATERIAL_INVENTORY.csv).

## Two material sets, both published

The repository publishes more than the manuscript uses, and the difference is recorded
rather than implied:

| Material set | Meaning | Where it is listed |
| --- | --- | --- |
| `article_main` | numbers, tables and figures cited in the main text | `SECTION_5_MATERIAL_INVENTORY.csv`, column `used_in_manuscript` = `main` |
| `article_supplementary` | material typeset as supplementary (Tables S1–S3, Figures S1–S3) | same column = `supplementary` |
| `complementary_evidence` | published, reproducible, **not** used in the manuscript | same column = `not_used` |
| `external_repository` | Missing Years / Joinville artifacts, hosted in their own repository | same column, `path` starting with `https://github.com/joyfigueiro/` |

**Nothing has been deleted.** Analyses, derived tables and figures that the manuscript
does not use remain in the repository as complementary evidence, including the ten
legacy figures in `../figures/audit/` that predate the current figure pipeline, and the
`10,863` tombstone in the evidence matrix.

## Reproduce everything

```bash
python section_05_deployment_and_use/scripts/reproduce_section5.py
python section_05_deployment_and_use/scripts/make_section5_figures.py
```

The first script rebuilds all 18 derived tables, the twelve LaTeX tables and the
verification report, and exits non-zero if any recomputation disagrees with an archived
aggregate. The second draws the figures **from those tables only** — no number is typed
into a plotting script.

Last full run of the first script: **10 checks pass**, 3 availability checks fail by
design (no tool-call extract, no activity time series, no geography). The failures are
the documented boundary of the evidence, not defects to be fixed by editing the
documentation.

## Evidence levels

Every example in Section 4 carries one of these labels, and the distinction is stated
in the text rather than blurred:

| Level | Meaning | Present in the repository |
| --- | --- | --- |
| E1 | Request, plan, tool calls, data, code, figure and verification all archived | Ipiranga only (EX-01) |
| E2 | Data, code, figure and verification archived; interaction trace **not** archived | Missing Years / Joinville (external repository, EX-15) |
| E3 | Coded request record only (no execution trace) | all other examples |
| E4 | Mentioned in an administrative aggregate only | none used |

E2 is new in this revision: the Missing Years chain is complete as an *artifact* chain
and therefore stronger than E3, but it carries no request, plan or tool-call record, so
it cannot support claims about execution any more than E3 can.

## Two rules that keep the section honest

1. **Requested composition is not executed composition.** The corpus records what
   users asked for. It does not record which tools ran, whether the run succeeded, or
   what came out. §4.3 describes demand; §4.4 shows execution in two places and says
   which parts of each are archived.
2. **The record shows process, not outcome.** Sessions happened and requests were
   made. That is all the log supports, and
   [`../docs/en/06_ethics_and_limitations.md`](../docs/en/06_ethics_and_limitations.md)
   already says so.

## Where the numbers come from

| Layer | File | Role |
| --- | --- | --- |
| Raw aggregates | `data/usage_snapshots.csv`, `data/usage_by_group.csv`, `data/messages_by_weekday.csv`, `data/audit/S0_totals.csv` | extraction output, never edited |
| Granular record | `data/audit/EXPORT_prompts_anonymised.csv` | 186 rows, the only prompt-level source of truth |
| Archived marginals | `data/audit/capability_prevalence*.csv`, `cooccurrence.csv`, `ncap_distribution.csv`, `objectives.csv`, `scope_profile.csv` | verification targets |
| Derived | `*/derived/*.csv` | rebuilt from the granular record |
| Rendered | `tables/*.tex`, `figures/*` | manuscript inputs |
| External | `missing-years-joinville` (`results/`, `figures/`, `scripts/`) | §4.4 second case; linked, not copied |

Discrepancies found while reconciling these layers are itemised, with recommended
actions, in [`methodology/CONSISTENCY_AUDIT.md`](methodology/CONSISTENCY_AUDIT.md).
What could not be recovered about how the evidence was produced is itemised in
[`methodology/PROVENANCE_REGISTER.md`](methodology/PROVENANCE_REGISTER.md). What is
published about users, and what deliberately is not, is in
[`methodology/DISCLOSURE.md`](methodology/DISCLOSURE.md).

## 4.4 — the second real-world case: Missing Years / Joinville

Section 4.4 is not limited to the Ipiranga trace. The Missing Years investigation —
premature mortality from breast (C50) and cervical (C53) cancer among women in
Joinville (SC), 2020–2024 — is archived, with data, scripts, results and verification
logs, in a separate repository:

**https://github.com/joyfigueiro/missing-years-joinville**

The files that support the numbers cited in the manuscript:

| Claim | File in the external repository |
| --- | --- |
| 434 deaths (342 breast + 92 cervical); 70.5 % before age 70; 5,431 YPLL before age 70 | [`results/premature_mortality_ypll.csv`](https://github.com/joyfigueiro/missing-years-joinville/blob/main/results/premature_mortality_ypll.csv) |
| ASR 17.29 (breast) and 4.75 (cervical) per 100k, WHO 2000 standard | [`results/rates_pooled_2020_2024.csv`](https://github.com/joyfigueiro/missing-years-joinville/blob/main/results/rates_pooled_2020_2024.csv) |
| RR 1.25 (1.13–1.39) versus Brazil; cervical RR 0.90 (0.73–1.11), not significant | [`results/rate_ratio_tests.csv`](https://github.com/joyfigueiro/missing-years-joinville/blob/main/results/rate_ratio_tests.csv) |
| SMR 1.26 (1.13–1.40), about 71 excess breast deaths | [`results/smr_indirect_standardisation.csv`](https://github.com/joyfigueiro/missing-years-joinville/blob/main/results/smr_indirect_standardisation.csv) |
| No detectable breast trend in Joinville; SC and Brazil rise | [`results/trend_tests.csv`](https://github.com/joyfigueiro/missing-years-joinville/blob/main/results/trend_tests.csv) |
| Exact versus age-group YPLL reconciliation (5,431 vs 5,453) | [`results/ypll_exact_vs_approximate.csv`](https://github.com/joyfigueiro/missing-years-joinville/blob/main/results/ypll_exact_vs_approximate.csv) |
| One-page summary and the November 2026 revision note | [`results/key_findings.md`](https://github.com/joyfigueiro/missing-years-joinville/blob/main/results/key_findings.md) |
| Audit trail of the five interpretive corrections | [`REVIEW_2026-11.md`](https://github.com/joyfigueiro/missing-years-joinville/blob/main/REVIEW_2026-11.md) |

Three cautions travel with this material:

1. **5,431 is the exact per-record value.** The 5,453 that appears in the reference-age
   addendum is the same quantity re-derived from age-group aggregates (+0.41 %) and is
   a validation, not a replacement.
2. **The cervical result is a point estimate that does not reach significance.** It is
   not evidence of good screening.
3. **The evidence level is E2, not E1.** The artifact chain is complete; the
   interaction trace is not archived (see `methodology/PROVENANCE_REGISTER.md` §P9).

The full inventory of external files, with which ones the manuscript cites, is in
[`../SECTION_5_MATERIAL_INVENTORY.csv`](../SECTION_5_MATERIAL_INVENTORY.csv).
