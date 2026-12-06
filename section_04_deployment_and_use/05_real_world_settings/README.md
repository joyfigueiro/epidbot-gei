# 4.4 GEI in Real-World Settings

**Question.** What does Generalized Epidemic Intelligence look like when it is
actually used?

**Short answer.** Two real-world cases anchor the subsection. One investigation is
traced end to end inside this repository, with data, code, figure and a verification
pass that caught an error in the original narrative; a second — the Missing Years
analysis of breast and cervical cancer mortality in Joinville — is archived and fully
reproducible in its own repository, at evidence level E2. Around them, a coded
inventory of fifteen request archetypes shows how the five areas appear across
contexts. The section is honest about the asymmetry: exactly one chain is complete
inside this repository, one is complete elsewhere, and the rest is demand evidence.

This is deliberately **not** a collection of constructed disease case studies. Every
example below came from the operational record.

## Evidence

| File | Content |
| --- | --- |
| `EXAMPLE_INVENTORY.csv` | fifteen archetypes (EX-01 to EX-15) with provenance and evidence level |
| `derived/failure_modes.csv` | seven friction categories |
| `derived/discovery_questions.csv` | the discovery-request cluster, with text |
| `../../case_studies/01_ipiranga_dengue_rt/` | the traced exemplar |
| [`missing-years-joinville`](https://github.com/joyfigueiro/missing-years-joinville) (external) | the second real-world case: data, scripts, results, verification logs |
| Figure `fig4_6` | friction observed in the record |
| Table `t4_10` | friction categories |

## The traced exemplar (EX-01)

Ipiranga (PR, IBGE 4110508) dengue $R_t$ for 2025 is the only investigation in this
repository with the full chain archived: request, plan, tool calls, retrieved data,
derived series, generating code, figure, and an independent verification pass. It is
also the only place where a claim about *execution* can be checked.

Its verification pass is itself part of the argument. Revision 2 re-executed the
archived estimator on the archived data and found one narrative figure wrong
("30/50 weeks" became **30/52**), resolved six flagged inconsistencies, and left the
original artifacts byte-identical, with the corrections living in a separate
`verification/` tree. That is the behaviour the manuscript claims for the
architecture, demonstrated on a real case rather than asserted.

Use it for: traceability, adaptive repair, and what a completed GEI investigation
looks like. Do not generalise from it: $n = 1$.

## The second case (EX-15) — Missing Years / Joinville, external repository

The Missing Years investigation — premature mortality from breast (C50) and cervical
(C53) cancer among women in Joinville (SC), 2020–2024 — is a real-world use of the
platform reported by public health professionals working in a municipal setting, and it is
archived with its full artifact chain in a separate repository:

**https://github.com/joyfigueiro/missing-years-joinville**

| Claim | File |
| --- | --- |
| 434 deaths (342 + 92); 70.5 % before age 70; 5,431 YPLL before age 70 | `results/premature_mortality_ypll.csv` |
| ASR 17.29 and 4.75 per 100k, WHO 2000 standard | `results/rates_pooled_2020_2024.csv` |
| RR 1.25 (1.13–1.39) versus Brazil; cervical RR 0.90 (0.73–1.11), n.s. | `results/rate_ratio_tests.csv` |
| SMR 1.26 (1.13–1.40), about 71 excess breast deaths | `results/smr_indirect_standardisation.csv` |
| No detectable breast trend in Joinville; SC and Brazil rise | `results/trend_tests.csv` |
| Exact versus age-group YPLL reconciliation | `results/ypll_exact_vs_approximate.csv` |
| Revision note and audit trail | `results/key_findings.md`, `REVIEW_2026-11.md` |

**Why it is E2 and not E1.** The artifact chain is complete and independently
re-runnable: data, scripts, results, figures and verification logs. What is not archived
is the interaction trace — no request, no plan, no tool-call sequence — for the same
reason as everywhere else in this repository. It is therefore cited for *results and
reproducibility*, never for *execution paths*. See
[`../methodology/PROVENANCE_REGISTER.md`](../methodology/PROVENANCE_REGISTER.md) §P9.

**Three cautions.**

1. 5,431 is the exact per-record YPLL-70. The 5,453 in the reference-age addendum is
   the age-group re-derivation (+0.41 %) and is a validation, not a replacement.
2. The cervical deficit is a point estimate that does not reach significance. It is not
   evidence of good screening.
3. Race-specific rates are not computed anywhere in that repository, because no
   denominators were retrieved. The race comparison is descriptive only.

**What it adds to the argument.** The Ipiranga case shows an investigation traced end to
end; Joinville shows that the outputs of such an investigation reach a real decision
context — the preparation of a research funding proposal on women's health — and that the
analysis was revised under review (five interpretive corrections in November 2026, with no
number in the proposal changed). The manuscript describes the professionals who reported
the use as public health professionals in Joinville and does not name the institution they
work for; this repository follows the manuscript and names no institution either. That is
the closest this evidence comes to institutional use, and it remains a claim about
artifacts, not about impact.

## The distribution (EX-02 to EX-14, plus EX-15 in the external repository)

Context shapes demand in a way that is worth a paragraph each:

| Context | Signature | Examples |
| --- | --- | --- |
| Internal core team | planning and construction; `PLAN` almost exclusive (5 of 7) | EX-02, EX-03, EX-04 |
| External academic | science production; `RES` 41.5 %, `TRAN` 19.5 % | EX-05, EX-06 |
| External government | documents, surveillance, all external forecasting | EX-07, EX-08, EX-09 |
| External international | orientation before analysis; `SURV` 21.1 %, `META` 36.8 % | EX-10, EX-11 |
| External walk-in | discovery; `META` 52.6 %, `I` 80.0 % of eligible | EX-12, EX-13 |

## Friction — and the one that matters

| Category | $n$ | % of 186 | Groups |
| --- | --- | --- | --- |
| Provenance / hallucination distrust | 9 | 4.8 | 4 |
| Report or artifact persistence | 6 | 3.2 | 3 |
| Artifact not delivered or not found | 4 | 2.2 | 3 |
| Stalled, slow or bottlenecked | 4 | 2.2 | 4 |
| Doubt about data coverage | 4 | 2.2 | 4 |
| Input or format incompatibility | 3 | 1.6 | 3 |
| Retry after failed execution | 1 | 0.5 | 1 |

Thirty-one mentions across 186 requests. The largest category is not a usability
complaint: **it is distrust that a number or a citation was invented**, and it appears
in four different workspace groups, internal included. Two smaller categories —
artifact persistence and artifact retrieval — are the same failure seen from both
sides: things were produced and could not be found again.

This is the strongest material in §4.4 for the Discussion, because it is a
substantive finding about what users of an agentic epidemiological system worry about,
and it is measurable.

## Discipline for this subsection

1. **Label every example with its evidence level** (E1/E3) in the text or the caption.
2. **Never quote EX-13.** It is an out-of-scope personal medical request. Its value is
   categorical — that the boundary is tested — and it must be described at the level
   of category, never content.
3. **Do not convert an archetype into a case study.** EX-07 is "government users asked
   for surveillance figures", not "a health department produced its surveillance
   report with EpidBot". The second claim needs an artifact and a counterpart we do
   not have.
4. **Do not claim institutional impact.** No file records what any institution did
   with an output.

## What may be claimed

- Real demand spans discovery, analysis, modelling, reporting and writing, with a
  context-specific signature for each.
- One investigation is traced end to end inside this repository, including a
  verification pass that found and corrected an error, and a second is archived and
  reproducible in an external repository at evidence level E2.
- Friction is documented and its leading category is provenance distrust, not speed.

## What may not be claimed

- That any archetype other than EX-01 completed successfully.
- That the platform changed a decision, a report or an outbreak response anywhere.
- That the fifteen archetypes are a complete taxonomy: they are a curated selection
  from a corpus whose sampling rule is undocumented.
- That the Joinville analysis demonstrates institutional impact. Its artifacts are
  archived and its numbers reproduce; what any institution did with them is not
  recorded.
