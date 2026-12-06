# 11. Complementary analyses: what is here that the manuscript does not use

The repository publishes more than the manuscript cites. This document lists what is extra,
why it is worth having, and what it must not be used to claim.

Portuguese version: [`../PT/11_analises_complementares.md`](../PT/11_analises_complementares.md).

---

## 1. Why extra material is published at all

Three reasons, in order of importance:

1. **Reversibility.** A reader who disagrees with a choice in the manuscript can see what the
   data would say under a different reading. `G11` is the clearest example: the label may be
   wrong, and the cost of the error is quantified instead of argued about.
2. **Referee questions.** Most of what follows answers a question that a careful reviewer asks
   after the manuscript's claims: how concentrated is activity, does the rhythm of use look
   like a working tool or a demo, what exactly goes wrong for users.
3. **Honesty about scope.** Some numbers make the limits of the evidence sharper than the
   manuscript text can, because the text has to stay readable.

## 2. The eight complementary items

### 2.1 Weekday rhythm (`derived/weekday_rhythm.csv`)

Tue 20.9%, Mon 17.8%, Thu 16.4%, Wed 16.3%, Fri 14.5%, Sat 8.2%, Sun 5.9%. Weekends are 14.1%
of messages.

**Reading.** The tool is used during the working week, but a seventh of traffic is weekend.
For an epidemiological service that is a relevant operational fact — outbreak questions do
not wait for Monday — and it appears in no figure caption of the manuscript.

### 2.2 Concentration (`derived/concentration.csv`)

The ten most active accounts produced 39.9% of messages while being 4.2% of active accounts
(2,779 of 6,967). At the earlier extraction, 39.8% and 4.3%.

**Reading.** Heavy-tailed, and stable across two snapshots two weeks apart. The stability is
the part that carries information; a single snapshot would not distinguish a heavy tail from
one busy week.

### 2.3 Snapshot reconciliation (`derived/snapshot_reconciliation.csv`)

Four extractions: S1 and S2 identical on the same window, S3 adding 273 messages and 26
questions as the window extended, S4 adding 6 messages and 1 question to the same window as
S3.

**Reading.** The S3 → S4 difference is the informative one: same window, six more messages.
That is what backfilled records look like, and it is why every published number carries a
snapshot date.

### 2.4 Composition depth (`derived/composition_depth.csv`)

82 / 36 / 19 / 4 requests with one / two / three / four areas; mean 1.61.

**Reading.** The distribution, not just the multi-area share, is the argument: 41.8% combine
areas, and the mode is still a single area. A framework that only ever combined capabilities
would be as implausible as one that never did.

### 2.5 Evidence dimensions (`derived/evidence_dimensions.csv`)

37.6% of requests name at least one data source, 4.3% name two or more, 4.3% ask explicitly
for cross-domain integration, and **43.0% depend on prior conversational context**.

**Reading.** The deictic figure is the one a benchmark would miss: nearly half of requests
are only interpretable inside a conversation. Any evaluation built on single-turn questions
is measuring a different system.

### 2.6 All-code prevalence (`derived/all_code_prevalence.csv`)

Over the full 186: `S` 66 (35.5%), `V` 59 (31.7%), `I` 58 (31.2%), `A` 49 (26.3%), `K` 41
(22.0%), `M` 25 (13.4%), `X` 6 (3.2%).

**Reading.** The same data at the other denominator. Useful to check that the choice of 141
does not manufacture the pattern: it does not, the ordering changes only slightly.

### 2.7 Internal versus external (`derived/internal_external.csv`)

43 internal requests (23.1%) against 143 external (76.9%). `S` is higher internally (41.9%)
than externally (33.6%); `M` is higher internally (18.6% vs 11.9%).

**Reading.** The internal team uses the platform as a development instrument, which is exactly
why internal activity must not be presented as adoption — and why the circularity of writing
this manuscript with this platform is disclosed rather than hidden.

### 2.8 `G11` sensitivity

If the smallest group (`G11`, one account, ten messages, zero questions) were reclassified
from internal to external: the `internal_test` segment would fall from 2 groups / 186 sessions
/ 3,116 messages to 1 / 185 / 3,106, and its share of platform messages from 44.73% to 44.58%.
**No manuscript number moves**, because `G11` contributed no coded prompt. Full derivation in
[`../section_04_deployment_and_use/methodology/G11_CLASSIFICATION_UNCERTAINTY.md`](../section_04_deployment_and_use/methodology/G11_CLASSIFICATION_UNCERTAINTY.md).

## 3. The legacy figures

`figures/audit/fig1`–`fig10` are ten figures from an earlier draft, kept and declared
`not_used` rather than deleted. They are not alternatives to the current figures and should
not be cited; they are there so that a reader can see what was published before.

## 4. What none of this supports

None of the items above is a performance measure. They characterise **demand, volume and
friction** — what people asked for and what got in the way. They say nothing about whether
the analyses produced were correct, and nothing about whether the platform changed a public
health decision. The repository's own text is explicit that the analysis is not a controlled
evaluation, and adding material does not change that.
