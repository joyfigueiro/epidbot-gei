# 07. What Section 4 reports, number by number

Expands **Section 4** (*Generalized Epidemic Intelligence in Practice*). This document
reproduces every quantity that appears in the section, says which file produces it, and
says what the quantity does **not** mean. It is the document to read before quoting a
number from the manuscript.

Portuguese version: [`../PT/07_resultados_secao4.md`](../PT/07_resultados_secao4.md).

> Every value below comes from a CSV in this repository. If a value here disagrees with
> the manuscript, the manuscript is right and this page has a bug — run
> [`12_reproducing.md`](12_reproducing.md) and see which file disagrees.

---

## 1. The platform, as observed (Section 4.1)

| Quantity | Value | Source | What it is not |
| --- | --- | --- | --- |
| Registered accounts | 286 | `derived/platform_totals.csv` | not a count of people: one person can hold more than one account |
| Verified accounts | 223 | `derived/platform_totals.csv` | **not** a subset of active accounts (237 > 223); never present the three as a funnel |
| Active accounts | 237 | `derived/platform_totals.csv` | *active* = at least one conversational turn in the window |
| Sessions | 667 | `derived/platform_totals.csv` | a session is a conversation, not a task |
| Messages | 6,967 | `derived/platform_totals.csv` | user and assistant turns together |
| User questions | 995 | `derived/platform_totals.csv` | recorded by the platform, not re-counted by the authors |
| Observation window | 28 Mar – 10 Nov 2026 | `derived/platform_totals.csv` | 227 days elapsed, 228 calendar days inclusive; the manuscript states one, never both in a sentence |
| Messages per session | 10.45 | 6,967 / 667 = 10.445 | an average over a heavy-tailed distribution |
| Messages per active account | 29.4 | `derived/platform_totals.csv` | — |
| Questions per active account | 4.2 | `derived/platform_totals.csv` | — |
| Messages per question | 7.0 | `derived/platform_totals.csv` | — |

### Concentration

| Extraction | Top-10 messages | Share of messages | Share of accounts | Source |
| --- | --- | --- | --- | --- |
| 2026-10-27 | 2,665 of 6,688 | 39.8% | 4.3% | `derived/concentration.csv` |
| 2026-11-10 | 2,779 of 6,967 | 39.9% | 4.2% | `derived/concentration.csv` |

The manuscript reports the second extraction. The first is there to show that the
concentration is stable across two extractions two weeks apart — a single snapshot would
not establish that.

### Rhythm of use

| Day | Messages | Share | Source |
| --- | --- | --- | --- |
| Mon | 1,238 | 17.8% | `derived/weekday_rhythm.csv` |
| Tue | 1,454 | 20.9% | same |
| Wed | 1,136 | 16.3% | same |
| Thu | 1,146 | 16.4% | same |
| Fri | 1,010 | 14.5% | same |
| Sat | 573 | 8.2% | same |
| Sun | 410 | 5.9% | same |

Weekend use is 983 messages, 14.1% of the total. The manuscript does not report the
weekday rhythm; it is complementary evidence (see [`11_complementary_analyses.md`](11_complementary_analyses.md)).

### The twelve group rows

`data/usage_by_group.csv` — twelve rows, each a workspace group under a pseudonymous code.
**They do not sum to the platform totals and must not be added**: an account can belong to
more than one group, and the twelve rows total 906 sessions and 10,937 messages against
platform totals of 667 and 6,967. Active accounts are reported in bands, and per-account
rates are suppressed for groups with fewer than six accounts. One row (`G11`) carries an
unresolved label; see
[`../section_04_deployment_and_use/methodology/G11_CLASSIFICATION_UNCERTAINTY.md`](../section_04_deployment_and_use/methodology/G11_CLASSIFICATION_UNCERTAINTY.md).

## 2. The coded corpus (Section 4.2)

The numbers below come from 186 individually coded requests, not from the 995 questions
and not from the 6,967 messages. That distinction is the most common source of confusion in
this section.

| Stage | Requests | Share of coded | Source |
| --- | --- | --- | --- |
| Coded corpus | 186 | 100% | `03_epidemiological_requests/derived/sample_funnel.csv` |
| Platform-only (`S` capability, no GEI code) | 36 | 19.4% | same |
| Out of scope (`OOS`) | 9 | 4.8% | same |
| **GEI-eligible** | **141** | **75.8%** | same |

**How eligibility is computed.** A request is eligible when it is neither `objective ==
"OOS"` nor `caps == "S"`. Three requests carry both GEI codes and `OOS`; they leave by
objective, not by absence of capabilities. The rule reproduces the published marginals
exactly.

### Primary objective — all 186 requests

| Objective | Gloss | Requests | Share |
| --- | --- | --- | --- |
| `RES` | Research and writing support | 56 | 30.1% |
| `META` | Platform-related question | 52 | 28.0% |
| `DESC` | Descriptive epidemiology | 21 | 11.3% |
| `TRAN` | Data transformation / parameter rescaling | 14 | 7.5% |
| `SURV` | Surveillance monitoring | 14 | 7.5% |
| `OOS` | Out of scope | 9 | 4.8% |
| `RISK` | Risk assessment | 7 | 3.8% |
| `PLAN` | Analytical planning | 7 | 3.8% |
| `FORE` | Forecasting | 4 | 2.2% |
| `COMP` | Comparison across units | 2 | 1.1% |

Source: `03_epidemiological_requests/derived/objectives.csv` (sums to 186). Each request
gets **one** objective; the shares therefore add to 100% and can be plotted as a pie.

Note the denominator: this distribution is over **186**, not 141, because it includes the
platform-only and out-of-scope requests. The manuscript states this explicitly, and that is
why Figure 4 and the capability figures have different denominators.

## 3. Capability composition (Section 4.3)

Capabilities are the five GEI functional areas — `I` integration of heterogeneous data
sources, `K` access to scientific knowledge, `A` epidemiological analysis, `M` mathematical
modelling, `V` visualization and reporting. A request may carry **several** codes, so these
shares do not add to 100%.

### Prevalence among the 141 eligible requests

| Capability | Requests | Share | Source |
| --- | --- | --- | --- |
| `V` Visualization and reporting | 59 | 41.8% | `04_gei_capability_composition/derived/capability_prevalence.csv` |
| `I` Integration of data sources | 57 | 40.4% | same |
| `A` Epidemiological analysis | 49 | 34.8% | same |
| `K` Access to scientific knowledge | 38 | 27.0% | same |
| `M` Mathematical modelling | 24 | 17.0% | same |

### How many areas per request

| Areas | Requests | Share | Cumulative |
| --- | --- | --- | --- |
| 1 | 82 | 58.2% | 58.2% |
| 2 | 36 | 25.5% | 83.7% |
| 3 | 19 | 13.5% | 97.2% |
| 4 | 4 | 2.8% | 100.0% |

Source: `derived/composition_depth.csv`. Mean 1.61 areas per eligible request. **41.8% of
eligible requests combine two or more areas** (59 of 141) — the single number the Discussion
leans on.

### Co-occurrence

|  | `I` | `K` | `A` | `M` | `V` |
| --- | --- | --- | --- | --- | --- |
| `I` | **57** | 2 | 21 | 3 | 14 |
| `K` | 2 | **38** | 10 | 11 | 11 |
| `A` | 21 | 10 | **49** | 10 | 26 |
| `M` | 3 | 11 | 10 | **24** | 9 |
| `V` | 14 | 11 | 26 | 9 | **59** |

Source: `derived/cooccurrence.csv`. Diagonal = requests carrying that area. Off-diagonal =
requests carrying the pair, **including** requests that carry a third area as well, so the
off-diagonal is not "pairs only". The most frequent pair is `A`+`V` (26), then `I`+`A` (21),
then `I`+`V` (14); `M`+`K` occurs in 11 of the 24 modelling requests.

## 4. Across the five contexts (Section 4.3, Figure 7)

| Context | Coded requests | Eligible | Mean areas (eligible) | Multi-area share (eligible) |
| --- | --- | --- | --- | --- |
| Internal core team | 43 | 33 | 1.55 | 36.4% |
| External — government | 45 | 37 | 1.68 | 45.9% |
| External — academic | 41 | 29 | 1.59 | 44.8% |
| External — international | 19 | 17 | 1.47 | 35.3% |
| External — walk-in | 38 | 25 | 1.72 | 44.0% |

Source: `derived/context_profile.csv`. The five eligible counts sum to 141. **Contexts are
coded labels, not verified institutions** — the manuscript says so and this repository does
not name institutions.

Two patterns worth knowing: `I` dominates in international (58.8%) and walk-in (80.0%)
contexts, i.e. users outside the project ask first *what data exist*; `V` and `A` dominate
in government (54.1% and 45.9%).

## 5. Friction in the record (Section 4.4)

| Friction category | Requests | Share of 186 | Groups | Source |
| --- | --- | --- | --- | --- |
| Provenance / hallucination distrust | 9 | 4.8% | 4 | `05_real_world_settings/derived/failure_modes.csv` |
| Report / artifact persistence | 6 | 3.2% | 3 | same |
| Artifact not delivered or not found | 4 | 2.2% | 3 | same |
| Stalled / slow / bottleneck | 4 | 2.2% | 4 | same |
| Data coverage doubt | 4 | 2.2% | 4 | same |
| Input / format incompatibility | 3 | 1.6% | 3 | same |
| Retry after failed execution | 1 | 0.5% | 1 | same |

These are **perceptions recorded in requests**, not measured failure rates. A user who asks
"is this a hallucination?" has raised a doubt; the repository can count the doubt and
cannot count the hallucinations.

## 6. What Section 4 does not report

- No measure of accuracy, effectiveness or institutional impact.
- No per-user, per-institution or per-municipality breakdown (withheld by design).
- No session outcome: the log records turns, not whether an analysis was completed.
- No tool-call counts. An earlier draft quoted **10,863 tool calls across 36 categories**;
  no such record exists in this repository, and the figure is marked `UNSUPPORTED` in
  `SECTION_4_EVIDENCE_MATRIX.csv`. Do not reinstate it.
