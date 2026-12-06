# Repository audit against the final manuscript

**Reference manuscript:** *Generalized Epidemic Intelligence: A Framework for AI-Assisted
Epidemiological Investigation* — Figueiró Braga, Codeço Coelho, Laiate (`v2`, December 2026).
The final manuscript is the only authority used here. Earlier drafts are treated as
superseded, not as evidence.

Portuguese version: [`../PT/AUDITORIA.md`](../PT/AUDITORIA.md).

This audit records what was verified, what was corrected, and what remains open. Nothing
in the repository was invented to fill a gap: where evidence was missing, the gap is
stated.

---

## 1. What was checked, and how

| Check | Method | Scope |
| --- | --- | --- |
| Inventory | Full recursive walk, size and type census | 195 files, 5.4 MB |
| Numeric reconciliation | Every quantity in Section 4 matched against the derived table that produces it | 40+ figures |
| Version drift | Every section reference in the repository compared with the actual section structure of the final PDF | 131 references, 134 text files |
| Internal links | Markdown link targets resolved against the filesystem | 60 links, 44 documents |
| Personal data | 51 account-handle patterns + an email regex, plus a manual read of every file carrying text | all text files |
| Cross-file consistency | Duplicate tables compared cell by cell | 2 parallel copies of 12 group rows |
| Metadata | `CITATION.cff` and `.zenodo.json` compared with the manuscript's author block | 3 authors |
| Figure inventory | Manifest reconciled with the files present and with the manuscript's figure list | 7 manuscript figures |

## 2. Verified correct — no change made

All of Section 4 reconciles with the repository's derived tables. Each row cites the file
that produces the number.

| Claim in the manuscript | Value | Source in repository | ✓ |
| --- | --- | --- | --- |
| Registered / active accounts | 286 / 237 | `platform_totals.csv` | ✓ |
| Sessions, messages, user questions | 667 / 6,967 / 995 | `platform_totals.csv` | ✓ |
| Observation window | 227 days elapsed | `platform_totals.csv` (28 Mar – 10 Nov 2026) | ✓ |
| Messages per session | 10.45 | 6,967 / 667 = 10.445 | ✓ |
| Top-ten concentration | 4.2% of accounts, 39.9% of messages | `concentration.csv` (2,779 / 6,967) | ✓ |
| Coded corpus | 186 → 36 (19.4%) platform-only, 9 (4.8%) out of scope, 141 (75.8%) eligible | `sample_funnel.csv` | ✓ |
| Objective distribution | 56 / 52 / 21 / 14 / 14 / 9 / 7 / 7 / 4 / 2 (sums to 186) | `objectives.csv` | ✓ |
| Capability prevalence | V 59 (41.8), I 57 (40.4), A 49 (34.8), K 38 (27.0), M 24 (17.0) | `capability_prevalence.csv` | ✓ |
| Composition depth | 82 / 36 / 19 / 4 single / two / three / four; mean 1.61 | `composition_depth.csv` | ✓ |
| Co-occurrence | A–V 26, I–A 21, I–V 14; triple I+A+V 12; M–K 11 of 24; M–A 10 | `cooccurrence.csv`, `top_combinations.csv` | ✓ |
| Contexts | 33 / 37 / 29 / 17 / 25 (sums to 141); multi-area 35.3%–45.9% | `context_profile.csv` | ✓ |
| Ipiranga verification | 52 weeks compared, max &#124;ΔR<sub>t</sub>&#124; = 1.78 × 10<sup>-15</sup> | `diagnostics_comparison.txt` (1.776e-15) | ✓ |

**Personal data: clean.** No account handle from the administrative reports appears in any
file. The prompt corpus (`data/audit/EXPORT_prompts_anonymised.csv`) carries 186 rows and
nine code columns — `pid, scope, caps, objective, deictic, nsources, crossdomain, n_gei` —
and no prompt text. The twelve verbatim prompts that are published
(`discovery_questions.csv`) are all catalogue-discovery questions containing no personal
content; the clinically sensitive questions in the corpus were paraphrased in
`question_taxonomy.csv`. Workspaces appear only as `G01`–`G12`. The only personal data in
the repository is the authors' own, which belongs there.

## 3. Findings

### F1 — The whole repository was indexed to a superseded structure *(corrected)*

The final manuscript has no standalone related-work section: it runs Introduction (1), GEI
(2), Implementation (3), GEI in Practice (4), Discussion (5). The repository was built
against a draft in which *Related work* was Section 2, which pushed every later section down
by one. Consequences found:

| In the repository (before) | Actual position in the final manuscript |
| --- | --- |
| `docs/en/01_architecture.md` → "Section 4.1" | 3.1 |
| `02_request_to_plan` → "4.2" | 3.2 |
| `03_orchestration` → "4.3" | 3.3 |
| `04_traceability` → "4.4" | 3.4 |
| `06_ethics` → "Sections 4.4 **and 6**" | 3.4 and 5 — there is no Section 6 |
| `section_05_deployment_and_use/` → "Section 5" | 4 |

**Corrected.** 131 section references in 36 text files now point at the final numbering, and
31 files and folders were renamed: `section_05_deployment_and_use` → `section_04_…`,
`SECTION_5_*` → `SECTION_4_*`, `SECTION5_METHODS.md` → `SECTION4_METHODS.md`, `t5_*` →
`t4_*` (12 LaTeX tables), `fig5_*` → `fig4_*` (12 figure files), `make_section5_figures.py`
→ `make_section4_figures.py`, `reproduce_section5.py` → `reproduce_section4.py`.

The rewrite was done in a single pass with a callback that subtracts one from every number
≥ 3, never as a chain of replacements, and deliberately excluded the values that are *not*
section numbers: percentage cells (`5.1` in `top_combinations.csv`), a
messages-per-session value (`5.1` in `supplementary/table_s1_usage_by_group.tex`), font
sizes (`5.6`–`5.9` pt in `gei_figures.py`), and the R<sub>t</sub> prior mean (`5.0`). Those
were re-checked after the rewrite and are unchanged.

### F2 — Wrong affiliation for one author *(corrected)*

`CITATION.cff` and `.zenodo.json` placed Beatriz Laiate at the *Institute of Science and
Technology, Federal University of São Paulo (UNIFESP), São José dos Campos*. The manuscript
places her at the *Institute of Mathematics, Statistics and Scientific Computing, University
of Campinas (UNICAMP), Campinas*. Both metadata files corrected. The second affiliation of
Braga and Coelho (Kwar-AI Tecnologia em Saúde Pública Ltda.) was missing from both and has
been added.

### F3 — One rounding error, in one of two copies of the same table *(corrected)*

`messages_per_user` for group G08 read `4.5` in `data/audit/S1_group_characteristics.csv`
and `4.4` in `section_04_…/derived/group_activity.csv`. 329 / 74 = 4.4459, so `4.4` is
correct; the audit copy was wrong and has been fixed. The root cause is structural: twelve
group rows are maintained in two parallel copies, which is where divergence appears. See
**O1**.

### F4 — The bilingual promise was not kept *(corrected in structure, open in content)*

The root `README.md` stated that *every* document existed in both languages. In fact the
entire Section 4 package — the five subsection READMEs, the coding guide, five methodology
documents and the writing guide, roughly twelve documents — existed in English only.

**Corrected in structure:** documentation now lives in two top-level folders, [`EN/`](README.md)
and [`PT/`](README.md), with identical file names (`01_architecture.md` ↔ `01_arquitetura.md`,
…). `docs/` is now a redirect. **Open in content:** the Section 4 package is still
English-only, and both index pages now say so in an explicit translation-status table
instead of claiming otherwise.

### F5 — Claim identifiers keep the old numbering *(documented, decision needed)*

Claim IDs in the evidence matrix and material inventory use the namespace `C5.*` (142
occurrences), and figure 1 is declared to support `C3.*`, i.e. the *old* section number.
Renumbering a claim namespace is not a mechanical operation — it would break the
`previous_claim_id` history the matrix already maintains — so it was left untouched. The
mapping is one-to-one: `C3 → §2`, `C4 → §3`, `C5 → §4`. **Decision for the authors:** either
renumber and accept the churn, or add a one-line note to `SECTION_4_EVIDENCE_MATRIX.csv`
declaring the namespace legacy. The second is what I recommend.

### F6 — Figure 3 does not exist in the repository *(open)*

The manuscript has seven figures. Figures 1 and 2 ship as PDF/SVG/PNG from a single
generator; Figures 4–7 correspond to the Section 4 figure set. **Figure 3 — the screenshot
of the six-task analytical plan — is not in the repository, in any form.** It is a captured
interface image, so it cannot be regenerated from code. It needs to be deposited, or the
manuscript needs a note that it is a screen capture not covered by the supplementary
material.

### F7 — Target venue is asserted in the repository but absent from the manuscript *(needs confirmation)*

`README.md`, `README.pt-BR.md`, `figures/manuscript/README.md` and `figures/manuscript/LEIAME.md`
all state *Nature Machine Intelligence*. The manuscript PDF does not name a venue. Confirm
before the preprint is posted, since four files would need editing.

### F8 — "Twelve workspace groups" *(minor wording)*

The group table does have twelve rows, but one of them is an ungrouped/open bucket rather
than a named workspace. "Across twelve groups, eleven of which are named workspaces" would
be exact.

### F9 — One small group is labelled `internal_test` *(needs confirmation)*

`G11` has one account, ten messages, zero questions, and is labelled `internal_test`. The
administrative report lists this group under its own name, and nothing in the repository
establishes that it is internal. If it is an external user, the group label and any context
aggregation that includes it are wrong.

### F10 — The Ipiranga example is attributed more specifically than the manuscript does *(needs confirmation)*

`EXAMPLE_INVENTORY.csv` describes EX-01 as *"Municipal health department (Ipiranga, PR)"*.
The manuscript describes the Ipiranga investigation as a traced request and never states a
deployment context, and it also states that usage statistics are not attributed to
geographic locations. Either the inventory should soften the label, or the manuscript should
state the context. The two cannot both stand.

### F11 — One metadata file overstates what the evidence is *(wording)*

`.zenodo.json` describes the material as *"aggregate usage evidence for the evaluation
reported in the manuscript"*. The manuscript is explicit that its analysis *"does not
constitute a controlled evaluation of analytical performance, effectiveness, or institutional
impact"*. Recommend "for the observational analysis reported in the manuscript".

### F12 — Apparent figure redundancy is intentional *(no action)*

`figures/audit/fig1`–`fig10` duplicate the Section 4 figure set at first glance. They are
declared `legacy_figure … from the earlier draft, not_used` in the material inventory. No
action; the inventory already carries the provenance.

### F13 — One document was missing its section mapping *(corrected)*

`05_data_sources.md` / `05_fontes_de_dados.md` was the only narrative document that did not
state which section it expands, although the root README mapped it. Added in both languages.

## 4. Open items, in priority order

| # | Item | Type | Blocking? |
| --- | --- | --- | --- |
| F6 | Figure 3 artifact missing | missing evidence | yes, for completeness of the supplement |
| F7 | Target venue asserted in four files | needs author decision | yes, before posting |
| F9 | `G11` labelled `internal_test` | needs author confirmation | may change a context aggregate |
| F10 | Ipiranga deployment context asserted in inventory | needs author decision | ethical consistency |
| F4 | Section 4 package still English-only | work, not ambiguity | no |
| F5 | Claim-ID namespace `C5.*` | needs author decision | no |
| O1 | Twelve group rows maintained in two copies | structural | no, but it produced F3 |
| F8 | "Twelve workspace groups" wording | minor | no |
| F11 | `.zenodo.json` "evaluation" wording | minor | no |

## 5. What this audit did not do

It did not re-execute the case study. The Ipiranga verification outputs already present in
the repository were read and cross-checked against the manuscript's stated result
(1.78 × 10⁻¹⁵ over 52 weeks); the estimators were not re-run. It did not verify the Joinville
numbers (434 deaths, 70.5%, 5,431 YPLL, rate ratio 1.25) against source data, because those
live in a separate repository (`missing-years-joinville`) and are outside this one. It did
not assess the accuracy of the manuscript's scientific claims, only the traceability of the
repository to them.
