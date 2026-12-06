# Provenance register — what could not be recovered

This register lists every element of the Section 4 evidence chain whose original
provenance is **not** recorded in this repository, what was searched, what the
documentation now says instead, and what would close the gap. It exists so that a
referee, a co-author or a future maintainer does not have to guess which sentences in
the manuscript are reconstructions.

It is the documentary counterpart of
[`CONSISTENCY_AUDIT.md`](CONSISTENCY_AUDIT.md): the audit records *what the numbers
support*; this register records *what the process behind the numbers is unknown*.

**Status key**

| Status | Meaning |
| --- | --- |
| `RESOLVED` | the original value was recovered, or the ambiguity was removed by an explicit definition |
| `NOT RECOVERED` | searched and not found; the limitation is stated in the manuscript |
| `NEVER RECORDED` | the quantity was never persisted anywhere, so no search could succeed |

---

## P1. Model identifier and version used to classify the 186 requests — `NOT RECOVERED`

**What is missing.** The capability and objective codes in
`data/audit/EXPORT_prompts_anonymised.csv` were produced in a single LLM-assisted
coding pass. Neither the model family, the model version, the decoding parameters
(temperature, top-p), nor the prompt template used in that pass is recorded anywhere
in this repository or in the aggregate extracts.

**Where it was searched.**

| Searched | Result |
| --- | --- |
| This repository, every `.md`, `.csv`, `.py`, `.tex`, `.json`, `.cff` file, for model names, versions, and `model`/`llm` fields | no match |
| `data/audit/EXPORT_*.csv` column headers | eight columns, none of them a model or run field |
| `data/audit/dashboard_payload_pseudonymised.json` | KPI block and chart payloads only; no coding metadata |
| Administrative usage reports of 2026-10-27, 2026-10-28, 2026-11-10 (18:51) and 2026-11-10 (23:55) | report platform activity; no record of the classification run |
| Git history of this repository (shallow clone, single commit) | no earlier state to inspect |

**Consequence.** The classification cannot be re-run on the same model version, so the
codes cannot be *reproduced*, only *audited*. Any claim of reproducibility attached to
the coding step would be false. What the repository does provide is the corpus, the
codebook and a machine check that the derived marginals recompute from the codes.

**How the documentation now handles it.** The manuscript must describe the procedure
as "single-coder, LLM-assisted classification, model version not retained", and must
not name a model. See `SECTION5_METHODS.md` §4.4 and consistency audit §A8.

**What would close it.** Any one of: the original coding-session export; the platform
request log for the coding run (model field + timestamp); the metadata of the
spreadsheet from which the CSV was exported.

---

## P2. Selection procedure for the 186 requests — `NOT RECOVERED`

**What is missing.** How the 186 requests were selected out of the 995 user questions
in the window. Whether the selection was random, stratified by context, purposive, or
convenience; whether it happened before or after the capability codes were defined;
and whether duplicate or near-duplicate requests were dropped.

**Where it was searched.** Same six locations as P1. No file states a selection rule;
no script in `analysis/` or `section_05_deployment_and_use/scripts/` performs a
selection step — they all read the 186 rows as given.

**What can be stated without inventing a rule.** These are properties of the archived
CSV, not a recovered procedure:

- `pid` runs from 1 to 186 with no gaps and no duplicates: the file is a renumbered
  export, and the original identifiers were not retained.
- The four largest contexts were sampled to nearly equal size — internal 43,
  government 45, academic 41, walk-in 38 — while the international context has 19.
  Equal allocation across the first four is consistent with a quota of about 40 per
  context; a fifth category at 19 is equally consistent with a smaller pool. **This is
  an inference from the counts, not a documented rule.**
- 63 of the 186 rows repeat a code combination already present in the file, and the
  discovery cluster contains verbatim-identical repeated requests (e.g. three copies
  of "Quais conjuntos de dados estão disponíveis? Mostre o catálogo"). The corpus was
  therefore **not** deduplicated by request text.
- The corpus covers 186 of the 995 questions recorded in the window (18.7 %), and
  nothing in the repository establishes that the remaining 809 were eligible for
  selection.

**Consequence.** No proportion computed on the 186 may be read as a share of all
questions, and no confidence interval or hypothesis test is appropriate. Every
prompt-level percentage in the manuscript is a description of the corpus.

**How the documentation now handles it.** The corpus is described as *purposive* in
every file that quotes a prompt-level percentage, and the sampling gap is listed as
open in `CONSISTENCY_AUDIT.md` §A7.

**What would close it.** The extraction query, the sampling script, or a dated note
from the coding session. If none exists, the manuscript should state how the corpus was
assembled in one sentence, even approximately.

---

## P3. Original codelist for the ten objective codes — `NOT RECOVERED`

The codes (`RES`, `META`, `DESC`, `TRAN`, `SURV`, `OOS`, `RISK`, `PLAN`, `FORE`,
`COMP`) are archived; their definitions are not. Every gloss in this repository is
marked as inferred and is reproducible only by cross-tabulation with the capability
codes. See consistency audit §A6.

**Critical distinction that the codes themselves invite.** `S` is a *capability* code
and `META` is an *objective* code. They overlap in meaning but are different variables,
and one consequence has already caused an error in a draft: the 36 prompts excluded
from the capability analysis are **S-only by capability**, and by objective they split
into **28 `META` and 8 `RES`**. They are not "36 `META` prompts". The split is now
machine-verified (`reproduce_section5.py`, check *"S-only stratum is not an objective
code"*) and published as
`../03_epidemiological_requests/derived/s_only_breakdown.csv`.

---

## P4. Coding date and coder identity — `NOT RECORDED`

The corpus carries no timestamp and no coder field. This compounds P1: without a date,
the coding cannot be matched to a model release, and without a coder field the
"single-coder" statement cannot name who coded.

---

## P5. Observation window: elapsed days versus inclusive days — `RESOLVED`

**What was wrong.** The window "2026-03-28 to 2026-11-10" was described as "227 days"
in some documents and, in one note of `SECTION_5_EVIDENCE_MATRIX.csv`, as a "245-day
window". The 245 was simply wrong; the 227 was right but ambiguous.

**The definition now used everywhere.**

- The window runs from **28 March 2026** (first day of observation) to **10 November
  2026** (last day of observation).
- **227** is the number of days *elapsed* between the first and the last day. It is the
  value archived in `data/audit/dashboard_payload_pseudonymised.json`
  (`window_days = 227`) and reported in `platform_totals.csv` and `t5_11`.
- **228** is the number of *calendar days, inclusive* of both endpoints.
- Both figures describe the same window counted two ways. The manuscript states one of
  them and never both in the same sentence.

**Action taken.** The `245` note is removed from the evidence matrix; `SECTION5_METHODS.md`
§2 defines the two counts; `t5_11` keeps `227.0` because that is the archived value, and
is now captioned as days elapsed.

---

## P6. Definition of a "verified" account — `NOT RECOVERED`

286 accounts are registered and 223 are verified, while 237 were active. Active cannot
exceed verified if the three form a funnel, so at least one flag is defined differently
than the label suggests. The definition was not recovered; the counts are therefore
reported in separate sentences and never as a conversion funnel
(consistency audit §A2).

---

## P7. Tool-call log — `NEVER RECORDED`

No table of tool invocations exists, at any granularity. This is why the manuscript
cannot claim executed composition, and why the earlier draft's "10,863 tool calls
across 36 functional categories" had no source (consistency audit §A1). The one
investigation that is partially reconstructed (see
`../../case_studies/01_ipiranga_dengue_rt/`) documents the absence explicitly: its
`documentation/interaction_transcript.md` states
that no tool-call log and no task plan were persisted, and lists the recovery checks
that were actually performed.

---

## P8. Task plan and tool sequence of the traced investigation — `NEVER RECORDED`

Same as P7, for the single case where the artifacts are otherwise archived — and it is
the most important entry in this register, because it is the one that bounds every claim
about traceability in the manuscript. The case study records the request, a partial
transcript, the data, the derived series, the generating code, the figure and a
verification pass; the task plan, its possible revisions and the individual tool calls are
unavailable. No chain complete anywhere in this repository. The case is cited as evidence
of traceability of *artifacts*, never of *execution paths*, and the distinction is stated
in its `README.md`, in `docs/en/04_traceability.md` and in Section 3.4 of the manuscript.

---

## P9. Missing Years / Joinville chain — `PARTIAL` (external repository)

The Joinville analysis is archived in a separate repository
([`joyfigueiro/missing-years-joinville`](https://github.com/joyfigueiro/missing-years-joinville))
with data, scripts, results and verification logs. What that repository does **not**
hold is the interaction trace of the requests that produced it, for the same reason as
P7. It is therefore cited at evidence level **E2**: the artifact chain is complete and
verifiable, the execution trace is not archived. See
`../05_real_world_settings/README.md`.

---

## Summary

| # | Item | Status | Where it is stated in the documentation |
| --- | --- | --- | --- |
| P1 | Model identifier and version of the classification | NOT RECOVERED | `SECTION5_METHODS.md` §4.4; audit §A8; this register |
| P2 | Selection procedure for the 186 | NOT RECOVERED | `SECTION5_METHODS.md` §4.2; audit §A7; this register |
| P3 | Codelist for objective codes | NOT RECOVERED | `CODING_GUIDE.md` §3; audit §A6 |
| P4 | Coding date and coder identity | NOT RECORDED | this register |
| P5 | Window day count | RESOLVED | `SECTION5_METHODS.md` §2; `t5_11` caption |
| P6 | Definition of "verified" account | NOT RECOVERED | audit §A2 |
| P7 | Tool-call log | NEVER RECORDED | `SECTION5_METHODS.md` §7; audit §A1 |
| P8 | Plan and tool sequence of the traced case | NEVER RECORDED | case-study `interaction_transcript.md` |
| P9 | Missing Years interaction trace | PARTIAL (external) | `05_real_world_settings/README.md` |

Nothing in this register changes a number. It changes what the documentation is allowed
to say about how the numbers came to exist.
