# Disclosure policy: pseudonymisation, verbatim text and administrative material

This document states what this repository publishes about users, what it deliberately
does not publish, and which files contain text that originated in a real interaction.
It exists because the Section 4 evidence comes from an operational system, and the
boundary between "aggregate evidence" and "somebody's conversation" has to be written
down rather than assumed.

---

## 1. The four rules

1. **No full conversations.** No file reproduces a complete session. The only
   interaction transcript in the repository is an abridged excerpt of one scientific
   investigation, with the credentials redacted and the truncation marked (see §3).
2. **No personal identifiers.** No account name, e-mail address, session identifier,
   message identifier, IP address or user profile is published, in any file, in any
   form. This includes the administrative usage reports, which name accounts and
   groups: **the reports are not in this repository**, and no excerpt from them is
   reproduced here.
3. **No institutional labels.** Workspace groups appear only as codes `G01`–`G12`,
   assigned in random order under a fixed seed. The mapping to real group names is
   held outside the repository by the corresponding author and is not distributed with
   it.
4. **No non-anonymised administrative material.** Where a number comes from an
   administrative report, the repository stores the aggregate and its provenance
   (`administrative usage report (aggregate only)`, with a date), never the report.

---

## 2. What is published, and in which form

| Unit of the platform record | Published form | File |
| --- | --- | --- |
| Registered / verified / active accounts | counts and bands only | `data/audit/S0_totals.csv`, `data/usage_by_group.csv` |
| Sessions, messages, questions | counts per snapshot | `data/usage_snapshots.csv` |
| Accounts, ranked by activity | top-ten share only; no labels | `02_patterns_of_platform_use/derived/concentration.csv` |
| Workspace groups | pseudonymous codes; rates per account withheld below six accounts | `data/usage_by_group.csv` |
| User requests | **codes only**, no text | `data/audit/EXPORT_prompts_anonymised.csv` |
| Request text | paraphrased examples, except the two exceptions in §3 | `data/question_taxonomy.csv` |
| Conversation content | one abridged excerpt of one scientific investigation | case study `documentation/` |
| Friction categories | counts per category and the prompt ids involved | `data/audit/failure_modes.csv` |

Prompt identifiers (`pid`) are renumbered 1–186 and carry no account, session or
timestamp information. They are stable within this repository and are the only
linkage key between the corpus and the derived tables.

---

## 3. Files that contain text from a real interaction

Two files do, and both are listed here so that no reader discovers them by accident.

### 3.1 `data/audit/discovery_questions.csv` — 12 verbatim requests

The discovery cluster, published with its text because the finding *is* that the same
discovery question was asked repeatedly by different contexts. Content assessment:

- All 12 are catalogue or capability questions ("Which datasets are available? Show the
  catalogue"). None contains personal data, health information, a name, or an
  institution.
- One names a Brazilian municipality as the object of a data question
  (*"Quais datasets estão disponíveis sobre dengue em Juiz de Fora, MG?"*). A place name
  in a question about a place is not personal data.
- The file retains the pseudonymous `group_id`, which is a code, not a label.

**Rule.** These may be quoted in the manuscript, because they are generic product
questions. Any *new* quote taken directly from the corpus must be checked individually
against this section before it is inserted.

### 3.2 `case_studies/01_ipiranga_dengue_rt/documentation/interaction_transcript.md` — one abridged excerpt

A partial transcript of one investigation: six turns, the assistant's first response
truncated with the cut marked `[CUT]`, and the user turns abridged where they contained
infrastructure details. Assessment:

- The subject is a scientific analysis of dengue in a Brazilian municipality; the user
  is not identified and no personal data appear.
- Credential material was explicitly redacted at transcription time
  (`[...]` in Turn 6), and the token itself is not in the file. Verify this before any
  future edit of that file.
- The file states at the top that it is derived from the conversation window, not from
  an execution log.

**Rule.** It may be cited as evidence that a request existed and what it asked. It may
not be presented as a tool-call trace, and the abridgements must not be removed.

### 3.3 Files that contain *no* interaction text

For completeness, because a reader may expect otherwise:
`data/audit/EXPORT_prompts_anonymised.csv`, `capability_prevalence*.csv`,
`cooccurrence.csv`, `ncap_distribution.csv`, `objectives.csv`, `scope_profile.csv`,
`internal_vs_external.csv`, `failure_modes.csv`, `S0_totals.csv`, `snapshots.csv`,
`S1_group_characteristics.csv`, `dashboard_payload_pseudonymised.json`, every file under
`*/derived/`, every file under `tables/`, and `EXAMPLE_INVENTORY.csv` (which references
prompts by `pid` and describes their category, never their content).

---

## 4. Out-of-scope requests: the one category that is never quoted

The corpus contains nine out-of-scope requests, and the manuscript uses them as
evidence that the scope boundary is tested in practice. They are **never quoted, in any
form, not even redacted**, because they concern individual health situations. They
appear only as a count (9, 4.8 % of 186) and as a category share within a context
(walk-in 7.9 %). `EXAMPLE_INVENTORY.csv` records this for EX-13 as
`citable_verbatim = NO — never quote, in any form`.

---

## 5. Residual re-identification risk

Two cells in Section 4 are more exposed than the rest, and the manuscript should treat
them carefully:

1. **The international context stratum** has 17 eligible prompts. In a platform with
   international pilot users, a stratum that small may correspond to one or two
   institutions. Percentages for that stratum are the most re-identification-prone
   numbers in the section; they are reported with their `n` and without geography.
2. **The internal context stratum** is, by construction, the project team. Reporting it
   separately (43 prompts, 34.9 % of them `RES`) is analytically necessary and does not
   expose anyone, but it does mean that part of the corpus documents the production of
   this manuscript — a circularity disclosed in §6 below and in
   `../03_epidemiological_requests/README.md`.

---

## 6. Internal participation is disclosed, not hidden

Of the 186 coded requests, 43 come from the internal core team (23.1 %). Within that
stratum, 15 requests (34.9 %) carry objective `RES`, which covers research and writing
support and therefore includes support for preparing this manuscript and its
repository. Two consequences are stated in the documentation rather than left implicit:

- Internal activity must **not** be presented as external adoption. The external share
  of the corpus (143 of 186, 76.9 %) is reported separately for exactly this reason.
- The `RES` category (56 requests, 30.1 % of the corpus) is partly the production of
  the paper that reports it. This is a circularity of the observation, not an error, and
  the manuscript says so.

See consistency audit §A18 and `EXAMPLE_INVENTORY.csv` EX-04.

---

## 7. Data-protection status: what is stated, and what is not

**What was done** is described above and is a property of the extraction, verifiable in
this repository: the pipeline aggregated the session log before anything left the
production environment, account and session identifiers were discarded, workspace groups
were replaced by codes assigned in random order under a fixed seed, and exact account
counts are suppressed for groups with fewer than six accounts.

**What was formally decided is not recorded here, and this document does not assert it.**

- No ethics approval is claimed. No ethics waiver is claimed. Neither is documented in
  the archive, so neither is stated.
- No determination of compliance with the Brazilian General Data Protection Law
  (Lei 13.709/2018) is claimed. Whether any part of this material constitutes personal
  data, and which legal basis applies if it does, is a determination of the institutions
  responsible for the deployment and for this publication. It is not a conclusion drawn
  in this repository.
- The minimisation described above is a design property of the extraction. It is not a
  legal opinion about the sufficiency of that minimisation.

**Correction.** An earlier revision of this file stated that the material "is compatible
with the LGPD because it contains no personal data as defined in Article 5, I". That
sentence asserted a legal conclusion the repository cannot support, and it has been
removed. The change is recorded as finding F15 in `FINAL_AUDIT.md`.

---

## 8. Checklist before submission

| # | Check | Status |
| --- | --- | --- |
| 1 | No account name, e-mail, session id or IP in any published file | verified by automated scan — `FINAL_AUDIT.md` §4 |
| 2 | Workspace groups appear only as `G01`–`G12` | verified by automated scan — `FINAL_AUDIT.md` §4 |
| 3 | Administrative usage reports not included, only dated aggregates | verified by automated scan — `FINAL_AUDIT.md` §4 |
| 4 | Every verbatim quote in the manuscript checked against §3 | author check (open) |
| 5 | No out-of-scope request quoted in any form | author check (open) |
| 6 | Internal `RES` share disclosed where `RES` is discussed | done |
| 7 | Credential redaction in the case-study transcript intact | verified by automated scan — `FINAL_AUDIT.md` §4 |
| 8 | No ethics approval, waiver or legal determination asserted anywhere | verified by automated scan — `FINAL_AUDIT.md` §4 |
