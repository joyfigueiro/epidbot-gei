# 09. The two case studies, and the three evidence levels

Expands **Section 4.4** (*GEI in Real-World Settings*). Section 4.4 rests on two archived
cases and one coded inventory. This document explains what each case can be cited for, and
what it cannot.

Portuguese version: [`../PT/09_estudos_de_caso.md`](../PT/09_estudos_de_caso.md).

---

## 1. The evidence levels

| Level | Meaning | What a claim may rest on |
| --- | --- | --- |
| **E1** | the full chain is archived in this repository: request, plan, retrieved data, derived series, generating code, figure, and an independent verification pass | results **and** execution paths |
| **E2** | the artifact chain is complete and re-runnable, in an external repository, but no interaction trace exists | results and reproducibility, **never** execution paths |
| **E3** | a coded request archetype from the corpus, with provenance and identifiers | demand: that requests of this kind occurred |

There is exactly one E1 case, one E2 case, and thirteen E3 archetypes in
[`../section_04_deployment_and_use/05_real_world_settings/EXAMPLE_INVENTORY.csv`](../section_04_deployment_and_use/05_real_world_settings/EXAMPLE_INVENTORY.csv).
The asymmetry is deliberate and stated: one chain is complete here, one is complete
elsewhere, and the rest is demand evidence.

## 2. Case 1 — Ipiranga (PR), dengue R<sub>t</sub>, 2025 (E1)

**The request.** *"Estimate the weekly effective reproduction number (Rt) for dengue in
Ipiranga, Paraná, Brazil, during 2025, and identify periods of sustained epidemic growth."*

**What is archived**, in [`../case_studies/01_ipiranga_dengue_rt/`](../case_studies/01_ipiranga_dengue_rt/README.md):

| Element | Where |
| --- | --- |
| The interaction transcript (redacted) | `documentation/interaction_transcript.md` |
| Two retrieved InfoDengue datasets with different coverage, with their RO-Crate metadata | `artifacts/data/` |
| Intermediate weekly and biweekly series | `artifacts/derived/` |
| The Python code recovered from the record of the final figure | `artifacts/code/` |
| The figure and its plot record | `artifacts/figures/` |
| A portable re-implementation of the estimator | `reproducibility/reproduce_rt.py` |
| The verification pass | `verification/` |

**What the verification found.** Re-executing the archived estimator on the archived data
reproduced the reported numbers across the 52 weeks compared, with a maximum absolute
difference in R<sub>t</sub> of 1.78 × 10⁻¹⁵ — floating-point rounding. It also **corrected
one narrative figure** in the earlier draft: "30/50 weeks" became **30/52**. The original
artifacts were left byte-identical; the corrections live in a separate `verification/` tree.
That separation is the point: an archive that silently edits itself is not an archive.

**What the verification did not do.** It did not recover the task plan, the chronological
sequence of tool calls, or the original numerical execution output. Those could not be
recovered, and the repository says so instead of reconstructing them. It also did not
establish that the sensitivity analysis in the verification pass was performed during the
original investigation — it was performed afterwards, and the manuscript says that too.

**A caution worth repeating.** Under sparse observations the R<sub>t</sub> estimates are
sensitive to the prior, and during zero-case windows they approach the prior mean as residual
infectiousness declines. Computational reproducibility is not epidemiological validity; the
sensitivity outputs are in `verification/outputs/sensitivity_*.csv`.

**Do not generalise from n = 1.** The case demonstrates what a completed GEI investigation
looks like and what its artifacts support. It is not evidence that investigations generally
complete this way.

## 3. Case 2 — Missing Years / Joinville (E2)

**What it is.** Premature mortality from breast (C50) and cervical (C53) cancer among women
in Joinville (SC), 2020–2024, analysed with mortality records from the Brazilian Mortality
Information System (SIM) and population data from IBGE, archived in its own repository:
**https://github.com/joyfigueiro/missing-years-joinville**

| Claim as used in the manuscript | File in that repository |
| --- | --- |
| 434 deaths (342 breast + 92 cervical); 70.5% before age 70 | `results/premature_mortality_ypll.csv` |
| 5,431 years of potential life lost before age 70 | same |
| Age-standardised rates 17.29 (Joinville) and 4.75 per 100k women, WHO 2000 | `results/rates_pooled_2020_2024.csv` |
| Rate ratio 1.25 (1.13–1.39) versus Brazil; cervical RR 0.90 (0.73–1.11) | `results/rate_ratio_tests.csv` |
| SMR 1.26 (1.13–1.40) | `results/smr_indirect_standardisation.csv` |
| No detectable breast trend in Joinville; SC and Brazil rise | `results/trend_tests.csv` |

**Why E2.** Data, code, results, figures and verification logs are archived and re-runnable;
the interaction trace is not. It is therefore cited for results and reproducibility, never
for how the investigation was executed.

**Three cautions already in that repository.** 5,431 is the exact per-record YPLL-70, and the
5,453 in the reference-age addendum is an age-group re-derivation (+0.41%), a validation and
not a replacement. The cervical deficit does not reach significance and is not evidence of
good screening. Race-specific rates were not computed, because no denominators were retrieved.

## 4. Geography is not affiliation

The distinction this repository now keeps, in both case studies:

| Documented | Not documented |
| --- | --- |
| **Where** the analysis was about: the municipality of Ipiranga (IBGE 4110508); the municipality of Joinville (SC) | **who** asked for it: no institutional affiliation of the requesting account is recorded in either archive |
| The public health professionals who reported the Joinville use, as the manuscript describes them | the institution they work for — the manuscript does not name it, and neither does this repository |

An earlier revision of `EXAMPLE_INVENTORY.csv` described the Ipiranga case as *"Municipal
health department (Ipiranga, PR)"*. That attributed an institutional context the archive
does not contain. It has been corrected, and the same treatment was applied to the Joinville
entry. See findings **F10** in [`AUDIT.md`](AUDIT.md).

The reason this matters beyond bookkeeping: the manuscript also states that usage statistics
are not attributed to individual institutions or geographic locations. An inventory that
names an institution for one case contradicts that statement, however small the case is.

## 5. The fifteen archetypes (E3)

`EXAMPLE_INVENTORY.csv` lists fifteen request archetypes with, for each: the coded context,
the analytical objective, the capability codes, the evidence level, the source identifiers
(`pid`), whether the text may be quoted verbatim, and a disclosure-risk rating. Read it as a
map of the demand evidence, not as a set of case studies. Two entries need care:

- **EX-13** (out-of-scope individual clinical question) is rated *high* risk and marked
  **never quote, in any form**. It exists only as evidence that the scope boundary is tested.
- **EX-04** (manuscript and pipeline support) is the circularity that Section 4.2 discloses:
  part of the `RES` category is the production of the manuscript that reports it.
