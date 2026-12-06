# Supplementary material: Generalized Epidemic Intelligence and the EpidBot architecture

This repository holds the supplementary material for the manuscript

> **Generalized Epidemic Intelligence: A Framework for AI-Assisted
> Epidemiological Investigation**
> Joyce Figueiró Braga, Flávio Codeço Coelho, Beatriz Laiate
> (second version of the preprint, medRxiv; typeset with the LaTeX `article` class)

**Status of this repository.** This is the companion scientific material for the
**second version of the preprint** deposited on **medRxiv**. No venue decision is
recorded here, and no identifier is asserted in advance: the medRxiv DOI will be added
to this page and to `CITATION.cff` once it is assigned. Until then, cite the preprint
version and this repository with its version tag.

Portuguese version: [README.pt-BR.md](README.pt-BR.md). The narrative documentation lives in
two top-level folders with identical file names, [`EN/`](EN/README.md) and
[`PT/`](PT/README.md), each with fifteen mirrored documents covering architecture, results,
methodology, case studies, figures, complementary analyses, reproduction, ethics and the
audit. Translation status is tracked per document in [`EN/README.md`](EN/README.md) §3: the
scientific content is bilingual, and the technical working apparatus is English-only by
design. The audit of this repository against the final manuscript is in
[`EN/AUDIT.md`](EN/AUDIT.md) and [`PT/AUDITORIA.md`](PT/AUDITORIA.md).

---

## 1. What is in here

| What | Where | Corresponds to |
| --- | --- | --- |
| Documentation of the four architectural layers | `EN/01_architecture.md` | Section 3.1 |
| How a free-text request becomes an analytical plan | `EN/02_request_to_plan.md` | Section 3.2 |
| Orchestration, tool dispatch and adaptive repair | `EN/03_orchestration.md` | Section 3.3 |
| Provenance, traceability and reproducibility | `EN/04_traceability.md` | Section 3.4 |
| Data families reachable by the system | `EN/05_data_sources.md` | Section 3.1 |
| Ethics, data protection and known limitations | `EN/06_ethics_and_limitations.md` | Sections 3.4 and 6 (Limitations) |
| Every number in Section 4, with its source and its reading | `EN/07_results_section4.md` | Section 4 |
| How the Section 4 evidence was built, and what it cannot support | `EN/08_methods.md` | Sections 4.1–4.3 |
| The two case studies and the three evidence levels | `EN/09_case_studies.md` | Section 4.4 |
| Every figure and table, and whether it can be regenerated | `EN/10_figures_and_tables.md` | Section 4 |
| The analyses published here and not used in the manuscript | `EN/11_complementary_analyses.md` | Section 4 |
| How to reproduce everything, with the expected output | `EN/12_reproducing.md` | Section 3.4 |
| Why claim IDs read `C3`/`C4`/`C5` when the sections are 2/3/4 | `EN/CLAIM_ID_NAMESPACE.md` | Sections 2–4 |
| Figure 1 — conceptual framework of GEI, in PDF, SVG and PNG 600 dpi | `figures/manuscript/figure1_gei_framework.*` | Figure 1 |
| Figure 2 — EpidBot architecture, in PDF, SVG and PNG 600 dpi | `figures/manuscript/figure2_epidbot_architecture.*` | Figure 2 |
| Generator of Figures 1 and 2, and the layout report it produces | `figures/manuscript/src/gei_figures.py`, `figures/manuscript/verification/layout_report.txt` | Figures 1 and 2 |
| Figure 3 — screenshot of the six-task analytical plan, captured from a real investigation | `figures/manuscript/figure3/` | Figure 3 |
| Earlier architecture figure rendered with Graphviz, kept as an **alternative** and not used in the preprint | `figures/manuscript/alternatives/fig_architecture_legacy.png` | alternative to Figure 2 |
| Aggregate usage evidence | `data/*.csv` | Section 4 |
| Coded prompt corpus, capability marginals and audit figures | `data/audit/`, `figures/audit/` | Sections 3.4 and 4 |
| Code that rebuilds every table from the raw aggregates | `analysis/` | Section 4 |
| LaTeX tables ready to paste into the manuscript | `supplementary/*.tex` | Supplementary Tables S1 to S3 |
| Reference implementation of the pseudonymisation step | `analysis/pseudonymise_groups.py` | Section 2.1 |
| Section 4 evidence package: four subsections, methods, consistency audit, provenance register, disclosure policy | `section_04_deployment_and_use/` | Section 4 |
| Section 4 figures (PNG 300 dpi + vector PDF) and LaTeX tables | `section_04_deployment_and_use/figures/`, `tables/` | Section 4 |
| Scripts that rebuild every Section 4 table and figure | `section_04_deployment_and_use/scripts/` | Section 4 |
| Section 4 writing guide and claim-to-evidence map | `SECTION_4_WRITING_GUIDE.md`, `SECTION_4_EVIDENCE_MATRIX.csv` | Section 4 |

**Figure pipeline.** Figures 1 and 2 are built from a single script, at 183 mm
(double column), and ship as vector PDF, editable SVG and 600 dpi PNG — nothing else.
The script measures every text block against its container and samples every arrow
against every panel before saving, so overflow and collisions are reported instead of
shipped. The constraints that are easy to lose when a framework is drawn — the five
functional areas must not read as a pipeline, the orchestrator must not read as a
layer above the others, consolidated knowledge must not read as a guaranteed output —
are encoded in the geometry and documented in
[`figures/manuscript/README.md`](figures/manuscript/README.md).

## 2. What is not in here

The EpidBot application source code is not distributed in this repository. What is
distributed is (i) the documentation that describes the architecture, (ii) the
aggregate evidence that supports the usage analysis, and (iii) the code that turns
that evidence into the tables reported in the manuscript. Anyone can therefore
verify the arithmetic and the aggregation choices behind every number in Section 4
without access to the deployed system.

## 3. Section 4 — evidence package

Section 4 has four subsections — Deployment and Usage Patterns (4.1), Epidemiological
Requests and Analytical Objectives (4.2), Composition of GEI Capabilities (4.3), and GEI
in Real-World Settings (4.4). The evidence package keeps five numbered folders; the
mapping between folders and subsections is in
[`section_04_deployment_and_use/README.md`](section_04_deployment_and_use/README.md).

Section 4 asks what the operational record shows when the architecture is used. The
evidence is not a set of constructed case studies: it is the operational record of a
live platform (237 active accounts, 667 sessions, 6,967 messages) over a window that
runs from 28 March to 10 November 2026, together with 186 individually coded user
requests, plus one reproducible external analysis chain.

**How long the window is.** 28 March 2026 to 10 November 2026 is **227 days elapsed**
between the two endpoints (the archived `window_days`) and **228 calendar days including
both endpoints**. The two counts describe one window; the manuscript states one of them
and never both in the same sentence.

```
section_04_deployment_and_use/
├── 01_deployment_and_user_base/      who used it, in which contexts
├── 02_patterns_of_platform_use/      how it was used, how concentrated
├── 03_epidemiological_requests/      what users were trying to do (+ CODING_GUIDE.md)
├── 04_gei_capability_composition/    how the five GEI areas were combined
├── 05_real_world_settings/           one traced investigation + 14 archetypes
├── methodology/                      SECTION4_METHODS.md, CONSISTENCY_AUDIT.md,
│                                     VERIFICATION_REPORT.md, PROVENANCE_REGISTER.md,
│                                     DISCLOSURE.md
├── figures/                          fig4_1 … fig4_6
├── tables/                           t4_1 … t4_12
└── scripts/                          reproduce_section4.py, make_section4_figures.py
```

Three documents matter most:

- `SECTION_4_WRITING_GUIDE.md` — the writing plan, the canonical numbers, the figure
  captions, the claims that must be removed, and the open decisions.
- `section_04_deployment_and_use/methodology/SECTION4_METHODS.md` — the full methods
  text, including the definitions of every counting unit and the eligibility rule that
  produces the denominator 141.
- `section_04_deployment_and_use/methodology/CONSISTENCY_AUDIT.md` — eighteen itemised
  findings: what reconciles, what is internally inconsistent, and what has no
  supporting evidence at all.
- `section_04_deployment_and_use/methodology/PROVENANCE_REGISTER.md` — what could not be
  recovered about how the evidence was produced: the model version used in the
  classification, the selection rule for the 186 requests, the original codelist, the
  definition of a "verified" account, and the window day-count ambiguity that has now
  been resolved.
- `section_04_deployment_and_use/methodology/DISCLOSURE.md` — what is published about
  users, what is withheld, and which two files contain text originating in a real
  interaction.

### Two material sets, both published

The repository publishes more than the manuscript uses, and the difference is recorded
rather than implied:

| Material set | Meaning | Listed in `SECTION_4_MATERIAL_INVENTORY.csv` as |
| --- | --- | --- |
| Main text | numbers, tables and figures cited in the manuscript | `used_in_manuscript = main` |
| Supplementary | material typeset as Tables S1–S3 and Figures S1–S3 | `used_in_manuscript = supplementary` |
| Complementary evidence | published, reproducible, **not** used in the manuscript | `used_in_manuscript = not_used` |
| External repository | Missing Years / Joinville artifacts, hosted in their own repository | `path` starting with `https://github.com/joyfigueiro/` |

Nothing has been deleted. Derived tables, the ten legacy figures in `figures/audit/`
that predate the current figure pipeline, and the `10,863` tombstone in
`SECTION_4_EVIDENCE_MATRIX.csv` all remain, so that decisions stay auditable.

### The second real-world case: Missing Years / Joinville (external repository)

Section 4.4 rests on two archived cases. The first is the Ipiranga dengue $R_t$
investigation in `case_studies/01_ipiranga_dengue_rt/` (evidence level E1). The second is
the Missing Years analysis of premature mortality from breast and cervical cancer among
women in Joinville (SC), 2020–2024, which lives in its own repository:

**https://github.com/joyfigueiro/missing-years-joinville**

| Claim cited in the manuscript | File in that repository |
| --- | --- |
| 434 deaths (342 breast + 92 cervical); 70.5 % before age 70; 5,431 YPLL before age 70 | `results/premature_mortality_ypll.csv` |
| Age-standardised rates 17.29 and 4.75 per 100k women (WHO 2000) | `results/rates_pooled_2020_2024.csv` |
| RR 1.25 (1.13–1.39) versus Brazil; cervical RR 0.90 (0.73–1.11), not significant | `results/rate_ratio_tests.csv` |
| SMR 1.26 (1.13–1.40), about 71 excess breast deaths | `results/smr_indirect_standardisation.csv` |
| No detectable breast trend in Joinville; Santa Catarina and Brazil rise | `results/trend_tests.csv` |
| Exact versus age-group YPLL reconciliation | `results/ypll_exact_vs_approximate.csv` |
| Revision note and audit trail of five interpretive corrections | `results/key_findings.md`, `REVIEW_2026-11.md` |

It is cited at **evidence level E2**: data, code, figures and verification logs are
archived and re-runnable, but no request, plan or tool-call record exists, so it supports
claims about results and reproducibility, never about execution paths. The full inventory
of external files, with the ones the manuscript actually cites, is in
[`SECTION_4_MATERIAL_INVENTORY.csv`](SECTION_4_MATERIAL_INVENTORY.csv).

### Verification, not assertion

`reproduce_section4.py` recomputes every prompt-level statistic from the granular
corpus and compares it against the archived marginals. Any disagreement is reported as
a failure rather than silently resolved. An earlier draft of Section 4 quoted a figure
of 10,863 that appears in no file in this repository; the audit records why and what to
use instead.

One convention is deliberately relaxed here: the Section 4 package is English-only for
now, because it is revised daily while the section is being written. The bilingual rule
continues to hold for `EN/` and `PT/`.

## 4. Data

`data/usage_snapshots.csv` records four successive extractions of the session log,
so that growth between extraction dates can be checked.
`data/usage_by_group.csv` records the same indicators broken down by user group.
`data/messages_by_weekday.csv` records the weekly rhythm of message volume.
`data/question_taxonomy.csv` records the eight analytic categories used to describe
what users ask, with representative paraphrased examples.

All files are aggregates. No user identifier, e-mail address, session identifier,
message text or IP address is included. See `data/DATA_DICTIONARY.md` and
`EN/06_ethics_and_limitations.md`.

### 4.1 Pseudonymisation of user groups

User accounts in EpidBot can be attached to working groups. Group labels were
assigned by the deploying teams and carry institutional meaning, so they are not part
of the scientific claim and are not published. Each group appears under a code from
`G01` to `G12`. The codes were assigned in random order under a fixed seed, so neither
the code nor the row order carries information about group size, scope or chronology.
The mapping between codes and labels is kept in an internal key that is not part of
this repository; reviewers can request it from the corresponding author.

Three precautions apply to `data/usage_by_group.csv`. Active accounts are reported in
bands of one to two, three to five, six to ten, eleven to twenty, and more than twenty,
and the exact count appears only for groups with six or more accounts. Rates per
account are withheld below that threshold, because a rate computed over one or two
accounts describes those accounts individually. Rates per session are reported for
every group, since they aggregate distinct accounts and do not describe a person.

> **Note on additivity.** User groups are not mutually exclusive: a single account
> can belong to more than one group, and the two internal groups (`G05` and `G09`)
> share accounts. Rows of `usage_by_group.csv` therefore do not sum to the all-user
> totals in `usage_snapshots.csv`, and must not be added.

## 5. Reproduction

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r analysis/requirements.txt
python analysis/build_usage_tables.py --input data --output supplementary

# Section 4: rebuild every table, then every figure, from the coded corpus
python section_04_deployment_and_use/scripts/reproduce_section4.py
python section_04_deployment_and_use/scripts/make_section4_figures.py

# Figures 1 and 2: rebuild the manuscript artwork (PDF, SVG, PNG) and its checks
pip install -r figures/manuscript/src/requirements.txt
python figures/manuscript/src/gei_figures.py figures/manuscript
```

`build_usage_tables.py` validates the invariants that the extraction must satisfy
(weekday counts sum to the message total; no group row exceeds the all-user total) and
writes the three LaTeX tables into `supplementary/`; expected output for the current
data is in `supplementary/EXPECTED_OUTPUT.md`.

`reproduce_section4.py` does the same for Section 4: it recomputes the prompt-level
statistics from `data/audit/EXPORT_prompts_anonymised.csv`, compares each result with
the archived marginal, writes 18 derived tables and 12 LaTeX tables, and exits non-zero
if anything disagrees. Ten checks pass; three availability checks fail by design,
because no tool-call extract, no activity time series and no geography exist. `make_section4_figures.py` then redraws the figures from those
tables, so no number in a figure is typed by hand.

## 6. Ethics and data protection

The usage evidence was produced for administrative analysis of a deployed public
health tool. It was minimised before publication: the extraction pipeline aggregated
the session log and discarded identifiers, and only aggregates left the production
environment. Group labels were replaced by codes assigned in random order before
publication, and rates per account are withheld for groups with fewer than six
accounts, so that no cell describes one or two identifiable accounts. **No legal determination is asserted here.** What this
repository can state, and what its files can be checked against, is the minimisation
that was actually applied: aggregation at the extraction boundary, pseudonymisation of
group labels, and suppression of per-account rates for groups with fewer than six
accounts. Whether that suffices under the Brazilian General Data Protection Law
(Lei 13.709/2018) or under the GDPR is a determination for the institutions responsible
for the deployment, not a claim made by this repository. Likewise, **no ethics approval,
ethics waiver or institutional review board decision is asserted**, because none is
documented in this material.

The full statement — including the inventory of the two files that contain text
originating in a real interaction, the rule that out-of-scope requests are never quoted
in any form, and the disclosure that part of the `RES` category is the production of this
manuscript — is in
[`section_04_deployment_and_use/methodology/DISCLOSURE.md`](section_04_deployment_and_use/methodology/DISCLOSURE.md).

## 7. License

Text, figures and data tables: Creative Commons Attribution 4.0 International
(CC BY 4.0), see `LICENSE`.
Code in `analysis/`: MIT, see `LICENSE-CODE`.

## 8. How to cite

See `CITATION.cff`. If you use the aggregate data, please cite both the manuscript
and this repository, with its version tag.

## 9. Contact

Joyce Figueiro Braga, School of Applied Mathematics, Fundacao Getulio Vargas,
Rio de Janeiro, Brazil. joyce.braga@fgv.br
