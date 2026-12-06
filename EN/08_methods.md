# 08. How the Section 4 evidence was built

Expands **Sections 4.1–4.3** as a methods account. The short version: this is an
observational, descriptive analysis of a live platform's own record, coded in a single
pass, with a non-probabilistic sample. Everything that follows explains what that costs.

Portuguese version: [`../PT/08_metodos.md`](../PT/08_metodos.md).

---

## 1. Counting units, defined once

| Unit | Definition | Consequence |
| --- | --- | --- |
| **Account** | a registration on the platform | one person may hold several; not a person count |
| **Active account** | an account with at least one conversational turn inside the window | excludes registered-but-silent accounts |
| **Session** | a conversation | not a task and not an investigation |
| **Message** | one user or assistant turn | both roles counted together |
| **User question** | the count reported by the platform's administrative record | not re-derived by the authors |
| **Coded request** | one entry in the 186-row corpus, individually read and coded | **not** a question, **not** a session: a request may span several turns |
| **Eligible request** | a coded request that is neither `OOS` nor `S` | the denominator 141 |

The 186 / 995 / 6,967 relationship is the first thing readers get wrong. 186 requests were
selected from 995 recorded questions across 6,967 messages; the other analyses use the 186
or its eligible subset of 141, never the 995.

## 2. The eligibility rule

```
eligible  =  not (objective == "OOS")  and  not (caps == "S")
```

Applied to the 186 rows this yields 141. Two details matter:

1. `S` is a **capability** code, not an objective. The 36 `S`-only requests carry objectives
   `META` (28) and `RES` (8). Writing "36 META requests" is wrong; the correct statement is
   "36 platform-only requests, of which 28 have objective META".
2. Three requests carry GEI codes **and** `OOS`. They leave the eligible set by objective.
   Excluding them by "no capabilities" would be a different, and wrong, rule.

The rule is implemented in
[`../section_04_deployment_and_use/scripts/reproduce_section4.py`](../section_04_deployment_and_use/scripts/reproduce_section4.py)
and reproduces every published marginal exactly — that is what the ten passing checks are.

## 3. Coding

| Property | What was done | What it costs |
| --- | --- | --- |
| Passes | **one** LLM-assisted coding pass | no inter-rater agreement, no kappa, no second coder |
| Codes per request | one primary objective + any number of capability codes | the objective distribution is a partition, the capability shares are not |
| Guide | reconstructed *after* coding from the coded corpus, and archived as `03_epidemiological_requests/CODING_GUIDE.md` | the guide describes the coding that happened, it did not govern it in advance |
| Sampling | the selection rule for the 186 requests **could not be recovered** | the sample is treated as convenience; no sampling weights, no confidence intervals |

Because of the last two rows the analysis is **descriptive and non-probabilistic**. Every
percentage in Section 4 describes the coded corpus, not the population of user requests, and
no inferential claim is made anywhere in the section. This is not a hedge added by the
repository: it is what the manuscript states.

## 4. What was measured indirectly

The corpus is coded on observable text features as well as on content:

| Dimension | Definition | Value |
| --- | --- | --- |
| Names at least one data source | the request mentions a source or dataset | 70 of 186 (37.6%) |
| Names two or more sources | — | 8 of 186 (4.3%) |
| Explicit cross-domain integration | asks to combine data from different domains | 8 of 186 (4.3%) |
| Artifact- or context-dependent | refers to something produced or said earlier (`deictic`) | 80 of 186 (43.0%) |
| Independent request | self-contained | 106 of 186 (57.0%) |

Source: `derived/evidence_dimensions.csv`. The deictic column matters more than it looks: in
a conversational system, 43% of requests depend on prior context, which is exactly the
property a stateless benchmark would fail to measure.

## 5. What the evidence cannot support

| Cannot support | Because |
| --- | --- |
| Accuracy, effectiveness, impact | nothing in the record measures outcomes |
| A rate of failure | friction was counted from what users *said*, not from what broke |
| Institutional adoption | contexts are coded labels; associations were access arrangements, not adoptions |
| Generalisation to all users | non-probabilistic sample of unknown selection |
| Reproducing the *investigations* | the log records turns, not tool calls, plans or outputs |
| Geographic distribution | withheld at pseudonymisation, by design |

## 6. Where the full methods text lives

The working methods document, with the per-folder detail, is
[`../section_04_deployment_and_use/methodology/SECTION4_METHODS.md`](../section_04_deployment_and_use/methodology/SECTION4_METHODS.md)
(English). Three companions:

- [`CONSISTENCY_AUDIT.md`](../section_04_deployment_and_use/methodology/CONSISTENCY_AUDIT.md) —
  eighteen itemised findings on what reconciles and what does not.
- [`PROVENANCE_REGISTER.md`](../section_04_deployment_and_use/methodology/PROVENANCE_REGISTER.md) —
  what could not be recovered about how the evidence was produced.
- [`DISCLOSURE.md`](../section_04_deployment_and_use/methodology/DISCLOSURE.md) — what is
  published about users, and what is withheld.
