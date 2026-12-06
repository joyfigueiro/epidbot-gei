# 4.4 GEI in Real-World Settings

**Question.** What does Generalized Epidemic Intelligence look like when it is
actually used?

**Short answer.** Two real-world cases anchor the subsection. One investigation is
**partially reconstructed** inside this repository: recovered artifacts span the
request, a partial transcript, the retrieved data, the derived series, the generating
code and the figure, followed by a verification pass that caught an error in the
original narrative. A second — the Missing Years analysis of breast and cervical cancer
mortality in Joinville — is archived and reproducible in its own repository, at evidence
level E2. Around them, a coded inventory of fifteen examples shows how the five areas
appear across contexts. The section is honest about the asymmetry: **no chain is
complete anywhere** — what exists is one partial reconstruction here, one artifact chain
that can be re-run elsewhere, and demand evidence for the rest.

This is deliberately **not** a collection of constructed disease case studies. Every
example below came from the operational record.

## Evidence

| File | Content |
| --- | --- |
| `EXAMPLE_INVENTORY.csv` | fifteen examples with provenance and evidence level |
| `derived/failure_modes.csv` | seven friction categories |
| `derived/discovery_questions.csv` | the discovery-request cluster, with text |
| `../../case_studies/01_ipiranga_dengue_rt/` | the reconstructed case |
| [`missing-years-joinville`](https://github.com/joyfigueiro/missing-years-joinville) (external) | the second real-world case: data, scripts, results, verification logs |
| Figure `fig5_6` | friction observed in the record |
| Table `t5_10` | friction categories |

## The reconstructed case (EX-01)

Ipiranga (PR, IBGE 4110508) dengue $R_t$ for 2025 is the only investigation in this
repository with a chain of recovered artifacts spanning the request, a partial
transcript, the retrieved data, the derived series, the generating code and the figure.
It is the only place where anything about *execution* can be inspected at all.

**What it is not.** It is not a complete execution record. The original task plan, its
possible revisions, the complete chronological sequence of tool calls and the original
numerical execution output were not recovered. The archiving recovered what the platform
retained, not what the platform did. The recovered sequence is therefore a
**reconstruction of artifacts, not of execution paths**, and the reason for the second
data retrieval observed in the timestamps cannot be established from the artifacts.

**The verification pass.** Revision 2 re-executed the archived estimator on the archived
data, found one narrative figure wrong ("30/50 weeks" became **30/52**), resolved six
flagged inconsistencies, and left the original artifacts byte-identical, with the
corrections living in a separate `verification/` tree. That pass was conducted **by the
authors, at the authors' request** — it is not independent validation, and the manuscript
says so. Its value is that a mistake was found and corrected in public, not that an
outside party reproduced the work.

Use it for: what traceability and re-execution of a *preserved procedure* can and cannot
deliver. Do not use it as a demonstration that one specific adaptive decision was made
during the original session, and do not generalise from it: $n = 1$.

## The second case (EX-15) — Missing Years / Joinville, external repository

The Missing Years investigation — premature mortality from breast (C50) and cervical
(C53) cancer among women in Joinville (SC), 2020–2024 — is a real-world use of the
platform that reached a municipal funding proposal, and it is archived with its artifact
chain in a separate repository. The geography is documented; the institutional
affiliation of the professional who requested the analyses is **not** documented here,
and is therefore not asserted:

**https://github.com/joyfigueiro/missing-years-joinville**, at commit `fca6c929` — the state
this manuscript cites. `EVIDENCE_COMMIT.md` in that repository maps every quoted claim to its
file and records everything added since.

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

**What it adds to the argument.** The Ipiranga case shows how far a partial
reconstruction of an investigation can be pushed; Joinville shows that outputs of such
an investigation were prepared for a funding proposal on women's health in Joinville, and
that the analysis was revised under review (five interpretive corrections in November
2026). The proposal and the professional context are documented in the external
repository; the institutional affiliation of the requesting professional is **not**
recorded here, and this repository does not attribute the analysis to a named health
secretariat. That is the closest this evidence comes to institutional use, and it
remains a claim about artifacts, not about impact.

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
- One investigation is partially reconstructed inside this repository — recovered
  artifacts plus a verification pass, conducted by the authors, that found and corrected
  an error — and a second is archived and re-runnable in an external repository at
  evidence level E2. Neither is a complete execution record.
- Friction is documented and its leading category is provenance distrust, not speed.

## What may not be claimed

- That any archetype other than EX-01 completed successfully.
- That the platform changed a decision, a report or an outbreak response anywhere.
- That the fifteen archetypes are a complete taxonomy: they are a curated selection
  from a corpus whose sampling rule is undocumented.
- That the Joinville analysis demonstrates institutional impact, or that it was
  performed by, for or on behalf of a named institution. Its artifacts are archived and
  its numbers reproduce; what any institution did with them is not recorded.
- That the Ipiranga reconstruction validates the system. It documents a preserved
  procedure; it is not independent validation and it does not prove that a particular
  adaptive decision was taken.
