# Supplementary material: Generalized Epidemic Intelligence and the EpidBot architecture

This repository holds the supplementary material for the manuscript

> **Generalized Epidemic Intelligence: A Framework for AI-Assisted
> Epidemiological Investigation**
> Joyce Figueiró Braga, Flávio Codeço Coelho, Beatriz Laiate
> Preprint (medRxiv), **version 2** — DOI
> [10.64898/2026.06.18.26355985](https://doi.org/10.64898/2026.06.18.26355985). This repository is its scientific supplementary material.
> The DOI carries no version suffix: it identifies the preprint, and the version
> is stated here. Crossref records it as type `posted-content`, institution
> medRxiv, first posted 2026-06-22, and exposes no separate date for version 2,
> so none is asserted here.

Portuguese version: [README.pt-BR.md](README.pt-BR.md). The methodological documents
under `docs/en/` and `docs/pt/` exist in both languages, with the same content and the
same file names. Which documents are bilingual today, and which are not yet, is stated
explicitly in [`docs/README.md`](docs/README.md) rather than assumed here.

---

## Section numbering

The repository is aligned with the current version of the manuscript:

| # | Section |
| --- | --- |
| 1 | Introduction |
| 2 | Generalized Epidemic Intelligence |
| 3 | Implementation: EpidBot (3.1 to 3.4) |
| 4 | Generalized Epidemic Intelligence in Practice (4.1 to 4.4) |
| 5 | Discussion |
| 6 | Limitations |
| 7 | Conclusion |

Related Work was merged into the Introduction in this version, so every section from
the former Section 3 onwards moved down by one. **File and directory names that carry
a `5` were deliberately left unchanged** — `section_05_deployment_and_use/`,
`SECTION_5_*.csv`, `SECTION5_METHODS.md`, `t5_*.tex`, `fig5_*.png`,
`reproduce_section5.py` — because renaming them would break every link and every
script in the repository. Those names document **Section 4**. The prose inside them
was renumbered; the names were not. Claim identifiers in
`SECTION_5_EVIDENCE_MATRIX.csv` keep their historical `C5.x.y` prefix for the same
reason, and the `subsection` column carries the current number.

## 1. What is in here

| What | Where | Corresponds to |
| --- | --- | --- |
| Documentation of the four architectural layers | `docs/en/01_architecture.md` | Section 3.1 |
| How a free-text request becomes an analytical plan | `docs/en/02_request_to_plan.md` | Section 3.2 |
| Orchestration, tool dispatch and adaptive repair | `docs/en/03_orchestration.md` | Section 3.3 |
| Provenance, traceability and reproducibility | `docs/en/04_traceability.md` | Section 3.4 |
| Data families reachable by the system | `docs/en/05_data_sources.md` | Section 3.1 |
| Ethics, data protection and known limitations | `docs/en/06_ethics_and_limitations.md` | Sections 3.4 and 6 (Limitations) |
| Figure 1 — conceptual framework of GEI | `figures/GEI_framework_white.png` (as it appears in the preprint) | Figure 1 |
| Figure 2 — EpidBot architecture | `figures/EpidBot_architecture_white.png` (as it appears in the preprint) | Figure 2 |
| Figure 3 — analytical task plan | `figures/epidbot_task_plan.png` (screen capture of a real investigation) | Figure 3 |
| Figure 4 — analytical objectives | `section_05_deployment_and_use/figures/fig5_4_analytical_objectives.*` | Figure 4 |
| Figure 5 — capability prevalence and composition depth | `section_05_deployment_and_use/figures/fig5_1_capability_composition.*` | Figure 5 |
| Figure 6 — capability co-occurrence | `section_05_deployment_and_use/figures/fig5_2_capability_cooccurrence.*` | Figure 6 |
| Figure 7 — capabilities by user context | `section_05_deployment_and_use/figures/fig5_3_capability_by_context.*` | Figure 7 |
| Figure 8 — interdisciplinary complementarity | `figures/GEI_interdisciplinary_complementarity.png` (as it appears in the preprint) | Figure 8 |
| Reproducible variants of Figures 1 and 2, their generator and the layout report | `figures/manuscript/figure1_*`, `figure2_*`, `figures/manuscript/src/gei_figures.py`, `figures/manuscript/verification/layout_report.txt` | alternative to Figures 1 and 2 |
| Compact redrawn variants of Figures 1 and 2 — **proposals, pending author approval**. Figure 8 is not drawn: see `FINAL_AUDIT.md` O4 | `figures/manuscript/compact/*_compact.*`, generator `figures/manuscript/src/make_compact_figures.py` | alternative to Figures 1 and 2 |
| Architecture diagram rendered with Graphviz — an earlier rendering, superseded by Figure 2 and **not used in the manuscript**; kept as alternative material | `docs/figures/fig_architecture.png` | not a manuscript figure |
| Aggregate usage evidence | `data/*.csv` | Section 4 |
| Coded prompt corpus, capability marginals and audit figures | `data/audit/`, `figures/audit/` | Sections 3.4 and 4 |
| Code that rebuilds every table from the raw aggregates | `analysis/` | Section 4 |
| LaTeX tables ready to paste into the manuscript | `supplementary/*.tex` | Supplementary Tables S1 to S3 |
| Reference implementation of the pseudonymisation step | `analysis/pseudonymise_groups.py` | Sections 3.1 and 4.1 |
| Section 4 evidence package: four subsections, methods, consistency audit, provenance register, disclosure policy | `section_05_deployment_and_use/` | Section 4 |
| Section 4 figures (PNG 300 dpi + vector PDF) and LaTeX tables | `section_05_deployment_and_use/figures/`, `tables/` | Section 4 |
| Scripts that rebuild every Section 4 table and figure | `section_05_deployment_and_use/scripts/` | Section 4 |
| Section 4 writing guide and claim-to-evidence map | `SECTION_5_WRITING_GUIDE.md`, `SECTION_5_EVIDENCE_MATRIX.csv` | Section 4 |
| Material inventory: every figure, table and derived file, and whether the manuscript uses it | `SECTION_5_MATERIAL_INVENTORY.csv` | Section 4 |
| Second real-world case (breast and cervical cancer mortality, Joinville) | [joyfigueiro/missing-years-joinville](https://github.com/joyfigueiro/missing-years-joinville) | Section 4.4 |

**Figure pipeline.** Figures 1 and 2 are built from a single script, at 183 mm
(double column), and ship as vector PDF, editable SVG and 600 dpi PNG — nothing else.
The script measures every text block against its container and samples every arrow
against every panel before saving, so overflow and collisions are reported instead of
shipped. The constraints that are easy to lose when a framework is drawn — the five
functional areas must not read as a pipeline, the orchestrator must not read as a
layer above the others, consolidated knowledge must not read as a guaranteed output —
are encoded in the geometry and documented in
[`figures/manuscript/README.md`](figures/manuscript/README.md).

**Three classes of figure, recorded rather than implied.** The manuscript figures are
not all of the same kind, and the difference matters when a reader tries to verify one:

| Class | Figures | What it is | Can it be regenerated? |
| --- | --- | --- | --- |
| Original artwork | 1, 2, 8 | The artwork as it appears in the preprint, supplied by the authors | No — it is the source, not an output. A reproducible variant of 1 and 2 exists in `figures/manuscript/`, and it is labelled as a variant |
| Screen capture | 3 | A capture of the task plan shown by the interface during a real investigation | No — it is a record of a session, not a drawing. It is never redrawn |
| Reproducible quantitative output | 4, 5, 6, 7 | Drawn by `section_05_deployment_and_use/scripts/make_section5_figures.py` from the verified derived tables | Yes, and every number in them is read from a CSV, never typed |

`figures/manuscript/MANIFEST.csv` lists all eight with their class, their generator (or
`none` when there is none) and whether the manuscript uses them.

**Compact variants.** `figures/manuscript/compact/` holds redrawn versions of Figures 1
and 2 with fewer labels and larger type, generated by
`figures/manuscript/src/make_compact_figures.py`. They carry the suffix `_compact`, are
**proposals pending author approval**, and are not referenced by the manuscript. A
compact version of Figure 8 is **not** included: its caption is not available in the
repository and the only asset is a flattened PNG, so redrawing it would mean inventing
its content. That is open item O4 in [`FINAL_AUDIT.md`](FINAL_AUDIT.md).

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
[`section_05_deployment_and_use/README.md`](section_05_deployment_and_use/README.md).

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
section_05_deployment_and_use/
├── 01_deployment_and_user_base/      who used it, in which contexts
├── 02_patterns_of_platform_use/      how it was used, how concentrated
├── 03_epidemiological_requests/      what users were trying to do (+ CODING_GUIDE.md)
├── 04_gei_capability_composition/    how the five GEI areas were combined
├── 05_real_world_settings/           one traced investigation + 15 inventoried examples
├── methodology/                      SECTION5_METHODS.md, CONSISTENCY_AUDIT.md,
│                                     VERIFICATION_REPORT.md, PROVENANCE_REGISTER.md,
│                                     DISCLOSURE.md
├── figures/                          fig5_1 … fig5_6
├── tables/                           t5_1 … t5_12
└── scripts/                          reproduce_section5.py, make_section5_figures.py
```

Three documents matter most:

- `SECTION_5_WRITING_GUIDE.md` — the writing plan, the canonical numbers, the figure
  captions, the claims that must be removed, and the open decisions.
- `section_05_deployment_and_use/methodology/SECTION5_METHODS.md` — the full methods
  text, including the definitions of every counting unit and the eligibility rule that
  produces the denominator 141.
- `section_05_deployment_and_use/methodology/CONSISTENCY_AUDIT.md` — eighteen itemised
  findings: what reconciles, what is internally inconsistent, and what has no
  supporting evidence at all.
- `section_05_deployment_and_use/methodology/PROVENANCE_REGISTER.md` — what could not be
  recovered about how the evidence was produced: the model version used in the
  classification, the selection rule for the 186 requests, the original codelist, the
  definition of a "verified" account, and the window day-count ambiguity that has now
  been resolved.
- `section_05_deployment_and_use/methodology/DISCLOSURE.md` — what is published about
  users, what is withheld, and which two files contain text originating in a real
  interaction.

### Two material sets, both published

The repository publishes more than the manuscript uses, and the difference is recorded
rather than implied:

| Material set | Meaning | Listed in `SECTION_5_MATERIAL_INVENTORY.csv` as |
| --- | --- | --- |
| Main text | numbers, tables and figures cited in the manuscript | `used_in_manuscript = main` |
| Supplementary | material typeset as Tables S1–S3 and Figures S1–S3 | `used_in_manuscript = supplementary` |
| Complementary evidence | published, reproducible, **not** used in the manuscript | `used_in_manuscript = not_used` |
| External repository | Missing Years / Joinville artifacts, hosted in their own repository | `path` starting with `https://github.com/joyfigueiro/` |

Nothing has been deleted. Derived tables, the ten legacy figures in `figures/audit/`
that predate the current figure pipeline, and the `10,863` tombstone in
`SECTION_5_EVIDENCE_MATRIX.csv` all remain, so that decisions stay auditable.

### The second real-world case: Missing Years / Joinville (external repository)

Section 4.4 rests on two archived cases. The first is the Ipiranga dengue $R_t$
investigation in `case_studies/01_ipiranga_dengue_rt/` (evidence level E1). The second is
the Missing Years analysis of premature mortality from breast and cervical cancer among
women in Joinville (SC), 2020–2024, which lives in its own repository:

**https://github.com/joyfigueiro/missing-years-joinville** — at commit `fca6c929`, which is
the state this manuscript cites; the file-to-claim map for that commit is
`EVIDENCE_COMMIT.md` in that repository.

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
[`SECTION_5_MATERIAL_INVENTORY.csv`](SECTION_5_MATERIAL_INVENTORY.csv).

### Verification, not assertion

`reproduce_section5.py` recomputes every prompt-level statistic from the granular
corpus and compares it against the archived marginals. Any disagreement is reported as
a failure rather than silently resolved. An earlier draft of Section 4 quoted a figure
of 10,863 that appears in no file in this repository; the audit records why and what to
use instead.

One convention is deliberately relaxed here: the Section 4 package is English-only for
now, because it is revised daily while the section is being written. The bilingual rule
continues to hold for `docs/en/` and `docs/pt/`.

## 4. Data

`data/usage_snapshots.csv` records four successive extractions of the session log,
so that growth between extraction dates can be checked.
`data/usage_by_group.csv` records the same indicators broken down by user group.
`data/messages_by_weekday.csv` records the weekly rhythm of message volume.
`data/question_taxonomy.csv` records the eight analytic categories used to describe
what users ask, with representative paraphrased examples.

All files are aggregates. No user identifier, e-mail address, session identifier,
message text or IP address is included. See `data/DATA_DICTIONARY.md` and
`docs/en/06_ethics_and_limitations.md`.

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
pip install -r requirements.txt          # the whole dependency set, one step

# Check the documentation itself: section numbers, relative links, repository paths
python analysis/check_references.py --repo-root .

# Supplementary tables S1 to S3, and their invariants
python analysis/build_usage_tables.py --input data --output supplementary

# Section 4: rebuild every table, then every figure, from the coded corpus
python section_05_deployment_and_use/scripts/reproduce_section5.py
python section_05_deployment_and_use/scripts/make_section5_figures.py

# Reproducible variants of Figures 1 and 2 (PDF, SVG, PNG 600 dpi) and their checks
python figures/manuscript/src/gei_figures.py figures/manuscript

# Compact proposals for Figures 1, 2 and 8 — proposals, not manuscript figures
python figures/manuscript/src/make_compact_figures.py figures/manuscript/compact

# Complementary Ipiranga Rt figure, house style, read from the archived CSV
python case_studies/01_ipiranga_dengue_rt/figures/make_rt_complementary.py
```

`requirements.txt` at the root is the consolidated set; the two per-script files stay
because they answer a different question — the case-study file pins the exact versions of
the environment that executed the verification pass, and a verification re-run against a
different library version is not the same verification. Checked in a clean environment on
2026-12-07: the versions used and what each script reproduced are recorded in
[`FINAL_AUDIT.md`](FINAL_AUDIT.md) §6.

`check_references.py` is the guard against the failure this revision was about: it
fails if a document still points at the numbering used before Related Work was merged
into the Introduction (`Section 5` inside the evidence package, `Section 4.x` inside
`docs/en/01` to `04`), if a relative markdown link does not resolve, and it lists every
backticked repository path it cannot find so that a shorthand can be reviewed by hand.

`build_usage_tables.py` validates the invariants that the extraction must satisfy
(weekday counts sum to the message total; no group row exceeds the all-user total) and
writes the three LaTeX tables into `supplementary/`; expected output for the current
data is in `supplementary/EXPECTED_OUTPUT.md`.

`reproduce_section5.py` does the same for Section 4: it recomputes the prompt-level
statistics from `data/audit/EXPORT_prompts_anonymised.csv`, compares each result with
the archived marginal, writes 18 derived tables and 12 LaTeX tables, and exits non-zero
if an archival check disagrees. The report separates two kinds of check: ten archival
checks recompute a stored number and all pass, and three availability checks report
**NOT AVAILABLE** because the evidence does not exist in this repository — there is no
tool-call extract, no activity time series and no geography. `NOT AVAILABLE` is a
statement about the archive, not a test that failed: no computation is left unverified:
the three checks are non-computable. `make_section5_figures.py` then redraws the figures
from those tables, so no number in a figure is typed by hand.

## 6. Ethics and data protection

The usage evidence was produced for administrative analysis of a deployed public
health tool. It was minimised before publication: the extraction pipeline aggregated
the session log and discarded identifiers, and only aggregates left the production
environment. Group labels were replaced by codes assigned in random order before
publication, and rates per account are withheld for groups with fewer than six
accounts, so that no cell describes one or two identifiable accounts. No ethics approval, ethics waiver or formal legal determination is asserted in this
repository. The material is published as an administrative aggregate, and whether any
part of it constitutes personal data under the Brazilian General Data Protection Law
(Lei 13.709/2018) is a determination of the institutions responsible for the deployment
and for this publication, not a conclusion stated here. What was done to the data is
described above and in `methodology/DISCLOSURE.md`; what was formally decided about it
is not recorded in this repository.

The full statement — including the inventory of the two files that contain text
originating in a real interaction, the rule that out-of-scope requests are never quoted
in any form, and the disclosure that part of the `RES` category is the production of this
manuscript — is in
[`section_05_deployment_and_use/methodology/DISCLOSURE.md`](section_05_deployment_and_use/methodology/DISCLOSURE.md).

## 7. License

Two licences apply, and the split is by file type, not by directory:

| Material | Paths | Licence | File |
| --- | --- | --- | --- |
| Documentation, aggregate data tables, figures | every `.md`, `.csv`, `.tex`, `.png`, `.pdf`, `.svg` and `.json` file in the repository | CC BY 4.0 | `LICENSE` |
| Python code | every `.py` file — `analysis/`, `figures/manuscript/src/`, `section_05_deployment_and_use/scripts/`, `case_studies/**/reproducibility/`, `case_studies/**/verification/code/`, `case_studies/**/figures/` | MIT | `LICENSE-CODE` |

CC BY 4.0 requires attribution and requires that modifications be indicated, so a
redrawn figure or an edited table must say that it was changed. MIT requires that the
copyright notice and the permission notice be preserved in copies and substantial
portions of the code. Neither
licence covers third-party data redistributed in `case_studies/`: the two InfoDengue
Parquet files that came through the Mosqlimate API are **not** covered by either licence
here, and their redistribution terms are unresolved — see
[`case_studies/01_ipiranga_dengue_rt/NOTICE.md`](case_studies/01_ipiranga_dengue_rt/NOTICE.md).

This repository itself has no version tag, release date or DOI, and no Zenodo release
has been published. The DOI [10.64898/2026.06.18.26355985](https://doi.org/10.64898/2026.06.18.26355985) identifies the preprint, not the
repository.

## 8. How to cite

See `CITATION.cff`. If you use the aggregate data, please cite the preprint
(doi:10.64898/2026.06.18.26355985, version 2) and this repository at the commit hash you used: the
repository itself has no version tag and no DOI.

## 9. Contact

Joyce Figueiro Braga, School of Applied Mathematics, Fundacao Getulio Vargas,
Rio de Janeiro, Brazil. joyce.braga@fgv.br
