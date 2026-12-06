# Section 4 — consistency audit

Every quantitative statement planned for Section 4 was traced back to a file. This
document records what was found: what reconciles, what conflicts, and what has no
support at all. It is the companion to
[`VERIFICATION_REPORT.md`](VERIFICATION_REPORT.md), which records the machine
checks, and it is deliberately blunt.

**Status key**

| Status | Meaning | Manuscript action |
| --- | --- | --- |
| `OK` | reproduces exactly from an archived file | quote freely |
| `DEFINE` | reproduces only once a definition is stated | quote with the definition |
| `FIX` | internally inconsistent, resolvable by the authors | resolve before submission |
| `UNSUPPORTED` | no evidence in the repository | remove or obtain evidence |
| `MISSING` | the quantity was never measured | state as a limitation |

---

## A1. `10,863` — UNSUPPORTED (blocking)

The draft reports 10,863 twice, as "consultations" and as "tool calls across 36
functional categories".

- No file in the repository contains 10,863.
- No file contains a tool-call table at all, so "36 functional categories" cannot
  be checked either.
- The same integer cannot be both a count of user consultations and a count of tool
  calls.

The nearest archived quantity is **10,937**, the sum of the workspace-group message
rows, which the data dictionary explicitly forbids using as a platform total
(groups overlap; the sum inflates the true total by 57 %). The gap of 74 between
10,863 and 10,937 matches no archived quantity.

**Action.** Delete 10,863. Replace with 6,967 messages (S4) for the platform total.
If a tool-call statement is wanted, it requires a new extraction, specified in §C1.

---

## A2. "Verified" accounts are fewer than active accounts — FIX

| Quantity | Value |
| --- | --- |
| Registered accounts | 286 |
| Verified accounts | 223 |
| Active accounts | 237 |
| Active / registered | 82.9 % |
| Active / verified | **106.3 %** |

If the three numbers were a funnel, active accounts (237) could not exceed verified
accounts (223). The 14-account excess means "verified" is *not* a property
satisfied by every active account: most plausibly the flag covers one
authentication route (e.g. institutional e-mail) while federated logins never set
it, or the two figures come from extracts taken at different moments.

**Action.** Either obtain the definition and report the two figures in separate
sentences, or drop the verified count. Do **not** present "286 registered → 223
verified → 237 active" as a conversion funnel — a referee will notice in one pass.

---

## A3. Two denominators under one label — FIX

"Requesting two or more capabilities" was computed twice:

- 59 / 141 = **41.8 %** (eligible base) — the headline figure.
- 17 / 45 = 37.8 %, 12 / 43 = 27.9 %, 13 / 41 = 31.7 %, 11 / 38 = 28.9 %,
  6 / 19 = 31.6 % (all-prompt base, per context).

Both appear in archived files. Quoting both as "the share of multi-capability
requests" is a contradiction. The same applies to the mean: 1.42 (all prompts) vs
1.68 (eligible) for external government.

**Action.** Use the eligible base throughout §4.3. Table 4.6 states its base in the
caption and shows per-context `n`. The `_of_all` columns stay in the CSV for
transparency and are not quoted.

---

## A4. Cross-domain integration is `nsources ≥ 2` — DEFINE

The set of prompts flagged `crossdomain == 1` is **exactly** the set with
`nsources ≥ 2` — all eight, same prompt ids. The two variables are one variable.

So the finding "8 requests (4.3 %) called for explicit cross-domain data
integration" is, operationally, "8 requests named two or more distinct data
sources". That is a weaker and more defensible statement, and it matters, because
cross-domain integration is one of the five GEI areas: at prompt level it is
**rarely requested explicitly**.

**Action.** Report it as "named two or more data sources (8/186, 4.3 %)", and do not
claim the integration capability is prominent in demand. Supporting evidence for
integration composition, if needed, comes from the Ipiranga case (which chains
InfoDengue/Mosqlimate with derived series), not from the prompt corpus.

---

## A5. Eligibility rule for the 141 — DEFINE

The denominator 141 is not the count of prompts with ≥1 capability code (that is
146). It is 186 minus 9 out-of-scope minus 36 platform-meta-only. Three prompts carry
capability codes *and* are out of scope; they are excluded by objective.

**Action.** State the rule in Methods (done in
[`SECTION5_METHODS.md`](SECTION5_METHODS.md) §4.5). Without it, a reader who
recounts from the CSV gets 146 and cannot reproduce 41.8 %.

---

## A6. Objective code glossary — DEFINE

The ten objective codes (`RES`, `META`, `DESC`, `TRAN`, `SURV`, `OOS`, `RISK`,
`PLAN`, `FORE`, `COMP`) have no documented key anywhere in the repository. Glosses
in this repository are **inferred** from the coded prompts and from the
cross-tabulation with capability codes, and are marked as such in every table.

**Action.** Supply the codelist from the original coding sheet, or accept the
glosses and say they are the authors' reconstruction. Either way, Table 4.5's
gloss column must not be presented as an archived definition.

---

## A7. Sampling of the 186 — MISSING

No selection rule is recorded. It is not known whether the corpus is a random
sample, a stratified sample, or a convenience sample of notable sessions, nor
whether it was drawn before or after the capabilities were defined.

**Action.** Supply the rule. Until then, no prompt-level percentage may be
generalised beyond the corpus, and no confidence interval may be attached. If the
sample was purposive, say "purposive" and drop inferential statistics.

---

## A8. Single-coder classification — MISSING

There is no record of a second independent coding and therefore no kappa. The
manuscript must not describe the procedure as manual human coding, and must not
imply coder agreement.

**Action.** State "single-coder, LLM-assisted classification; the coding guide and
the coded corpus are published, and no inter-rater reliability is reported". If time
allows, double-code 40 prompts and report Cohen's kappa — the single highest-value
addition available before submission.

**Compounding gap: no model provenance.** The model family, version, decoding
parameters and coding date were not recorded either, so the classification cannot be
re-run on the same model version. The manuscript must not name a model. See
[`PROVENANCE_REGISTER.md`](PROVENANCE_REGISTER.md) §P1 and §P4.

---

## A9. Growth over time — MISSING

Four cumulative snapshots of one database and one weekday profile. There is no
monthly or weekly activity series anywhere in the repository.

**Action.** No trend claim. The only defensible temporal statements are the
S1→S4 delta (+19 sessions, +279 messages, +4 accounts, +27 questions over 14 days)
and the weekday rhythm.

---

## A10. Artifacts produced — MISSING

Plots, reports, datasets and dashboards exist as user-facing objects, but no table
maps them to sessions, and none is archived. Requests therefore cannot be matched to
deliverables except in the one hand-traced case.

**Action.** §4.4 is written as two archived cases (one traced here, one in an external repository) plus a coded
distribution of requests, and says explicitly that completion is not measured. See
`docs/en/06_ethics_and_limitations.md`, which already makes this point.

---

## A11. Geographic and institutional distribution — MISSING by design

Group labels were pseudonymised before publication and no geography is stored.

**Action.** §4.1 reports *contexts* (internal, government, academic, international,
walk-in) and *pseudonymous group codes*, and states that geographic distribution is
not reported for data-protection reasons. Do not promise a map.

---

## A12. Figure provenance — FIXED

`figures/audit/fig1`–`fig10` had no generating script and were rendered at 150 dpi,
below the 300 dpi usually required for raster submission. Content language could not
be verified because the SVG text is stored as outlines.

**Action taken.** Section 4 figures are now generated by
`scripts/make_section5_figures.py` from the derived tables at 300 dpi PNG plus
vector PDF, in English. The ten legacy figures are left untouched in
`figures/audit/` as historical records; they are not referenced by Section 4.

---

## A13. Group rows are not additive — OK, already documented

The group rows sum to 10,937 against a total of 6,967 (inflation 57 %). Both
`data/DATA_DICTIONARY.md` and the verification script state that groups are
workspace labels rather than partitions. This is the one place where the earlier
documentation was already airtight.

**Action.** Keep the caveat wherever group activity appears.

---

## A14. `S` (capability) conflated with `META` (objective) — FIXED

The 36 prompts excluded from the capability analysis were being described as "36
platform-meta" prompts, which reads as 36 prompts with objective `META`. They are not.
`S` is a **capability** code; the exclusion is `caps == "S"`, and the objectives of
those 36 prompts are **28 `META` plus 8 `RES`**.

The error matters twice over: it overstates `META` by eight, and it hides eight `RES`
requests, i.e. part of the internal participation in the corpus.

**Action taken.** The stratum is renamed `S-only (capability S, no GEI code)` in the
funnel table, the derived CSVs and the LaTeX table; the split is published as
`../03_epidemiological_requests/derived/s_only_breakdown.csv`; and
`reproduce_section5.py` asserts `META == 28 and RES == 8 and total == 36`, so the error
cannot return silently.

One archived artefact keeps the old wording: the chart payload in
`data/audit/dashboard_payload_pseudonymised.json` still carries the label
`"Platform-meta only"`. It is an archived extract and is **not** edited, because
rewriting an archived artefact would destroy its value as a verification target. The
label survives only there; every generated table and every sentence of documentation uses
the precise version.

---

## A15. `S` and `META` remain adjacent in the vocabulary — DEFINE

Even after A14, two labels still invite the same slip: capability `S` ("platform-meta
request") and objective `META` ("platform-meta question"). They overlap in meaning and
are different variables with different cardinality.

**Action.** When either appears in the manuscript, name the variable: "capability `S`"
or "objective `META`". `CODING_GUIDE.md` §5bis carries the one-line check.

---

## A16. Observation window: elapsed versus inclusive days — FIXED

The window "2026-03-28 to 2026-11-10" was reported as "227 days" with no definition,
and one note in `SECTION_5_EVIDENCE_MATRIX.csv` called it a "245-day window", which is
wrong by 18 days.

**Action taken.** 227 is defined as **days elapsed** (the archived `window_days`) and
228 as **calendar days inclusive**. The `245` note is removed, `t5_11` now labels the row
"Observation window (days elapsed)", and its caption carries both counts. See
[`PROVENANCE_REGISTER.md`](PROVENANCE_REGISTER.md) §P5.

---

## A17. Internal participation in `RES` — DEFINE

Of 43 internal prompts, 15 are `RES` (34.9 %), and those 15 are 26.8 % of all 56 `RES`
requests. Part of the corpus therefore documents the production of this manuscript.

**Action.** Disclose it: never present internal activity as external adoption, and name
the circularity once where `RES` is discussed. See
[`DISCLOSURE.md`](DISCLOSURE.md) §6 and `SECTION5_METHODS.md` §4.7.

---

## A18. Evidence level of the external Joinville chain — DEFINE

The Missing Years analysis is archived in its own repository, complete as an artifact
chain (data, scripts, results, figures, verification logs) but with no interaction trace.

**Action.** It is cited at level **E2**, defined in
[`../README.md`](../README.md) as "data, code, figure and verification archived;
interaction trace not archived". It supports claims about results and reproducibility,
never about execution paths. See `PROVENANCE_REGISTER.md` §P9.

---

## Summary

| # | Item | Status |
| --- | --- | --- |
| A1 | `10,863` | UNSUPPORTED — remove |
| A2 | Active exceeds verified | FIX |
| A3 | Two denominators for multi-capability share | FIX |
| A4 | `crossdomain` ≡ `nsources ≥ 2` | DEFINE |
| A5 | Eligibility rule for 141 | DEFINE (now documented) |
| A6 | Objective code glossary | DEFINE |
| A7 | Sampling of the 186 | MISSING |
| A8 | Inter-rater reliability | MISSING |
| A9 | Activity over time | MISSING |
| A10 | Artifacts produced | MISSING |
| A11 | Geography | MISSING by design |
| A12 | Figure provenance | FIXED |
| A13 | Group non-additivity | OK |
| A14 | `S` capability conflated with `META` objective | FIXED |
| A15 | `S` and `META` adjacent in the vocabulary | DEFINE |
| A16 | Window duration: elapsed vs inclusive | FIXED |
| A17 | Internal participation in `RES` | DEFINE (now disclosed) |
| A18 | Evidence level of the external Joinville chain | DEFINE (E2) |

Eighteen items are now recorded. Four have been closed by documentation alone — A12
earlier, and A14, A16 and A17 in this revision — and A1 is closed by deletion. Two (A2,
A4) need one file each from the platform. Two (A7, A8) need a decision from the authors
and, for A8, about two hours of double coding. Three (A15, A17, A18) are now stated in
the text where they belong, so a referee reading the section will meet them there rather
than discover them here.
