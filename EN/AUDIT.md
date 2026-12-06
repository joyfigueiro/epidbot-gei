# Repository audit against the final manuscript

**Reference manuscript:** *Generalized Epidemic Intelligence: A Framework for AI-Assisted
Epidemiological Investigation* — Figueiró Braga, Codeço Coelho, Laiate. **Second version
of the preprint (medRxiv)**, December 2026. The final manuscript is the only authority used
here; earlier drafts are treated as superseded, not as evidence.

Portuguese version: [`../PT/AUDITORIA.md`](../PT/AUDITORIA.md).

**This is revision 2 of the audit.** Revision 1 aligned the repository with the final
section numbering and reorganised the documentation into `EN/` and `PT/`. Revision 2
records five further corrections, one of which corrects revision 1 itself (**F14**), and
adds the items that were left open in revision 1: the figure inventory (**F6**), the venue
assertion (**F7**), the `G11` label (**F9**), the Ipiranga attribution (**F10**), the
data-protection wording (**F15**), the claim namespace (**F5**) and the bilingual content
(**F4**).

Nothing in the repository was invented to fill a gap: where evidence was missing, the gap
is stated.

---

## 1. What was checked, and how

| Check | Method | Scope |
| --- | --- | --- |
| Inventory | Full recursive walk, size and type census | 206 files, 5.5 MB, 56 Markdown documents |
| Numeric reconciliation | Every quantity in Section 4 matched against the derived table that produces it | 40+ figures |
| Version drift | Every section reference compared with the actual section structure of the final PDF | 131 references, in 36 text files (revision 1); re-checked at revision 2 |
| Internal links | Markdown link targets resolved against the filesystem | 126 links in 56 Markdown documents, 0 broken |
| Personal data | 51 account-handle patterns, an e-mail regex and a credential pattern scan, plus a manual read of every file carrying text | all text files |
| Cross-file consistency | Three copies of the twelve group rows compared cell by cell, and the comparison is now a script | `analysis/check_group_copies.py` |
| Metadata | `CITATION.cff` and `.zenodo.json` compared with the manuscript's author block | 3 authors |
| Figure inventory | Manifest reconciled with the files present and with the manuscript's figure list | 3 manuscript figures + 1 alternative |
| Reproduction | Both Section 4 scripts re-run, outputs compared byte for byte with the committed tables | 30 derived + LaTeX files |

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

**Re-running the pipes reproduces the committed files exactly.** Both Section 4 scripts were
executed again at this revision; the 18 derived tables and 12 LaTeX tables they write came
back byte-identical to the committed versions (`md5` compared before and after). Ten checks
pass; the three that fail do so by design, because no tool-call extract, no activity time
series and no geography exist in the repository.

**Personal data: clean.** No account handle from the administrative reports appears in any
file. The prompt corpus (`data/audit/EXPORT_prompts_anonymised.csv`) carries 186 rows and
nine code columns — `pid, scope, caps, objective, deictic, nsources, crossdomain, n_gei` —
and no prompt text. The twelve verbatim prompts that are published
(`discovery_questions.csv`) are all catalogue-discovery questions containing no personal
content; the clinically sensitive questions in the corpus were paraphrased in
`question_taxonomy.csv`. Workspaces appear only as `G01`–`G12`, and their labels were
replaced by segment descriptors (`external_government`, `internal_dev`, …) rather than the
institutional names used in the administrative reports. A credential pattern scan
(`api_key|token|secret|password|bearer|authorization` plus key formats and private-key
blocks) returns one hit, in the transcript's redaction marker, and no live value. The only
personal data in the repository is the authors' own, which belongs there.

## 3. Findings

### F1 — The whole repository was indexed to a superseded structure *(corrected in revision 1)*

The final manuscript has no standalone related-work section: it runs Introduction (1), GEI
(2), Implementation (3), GEI in Practice (4), Discussion (5), Limitations (6). The
repository was built against a draft in which *Related work* was Section 2, which pushed
every later section down by one. Consequences found:

| In the repository (before) | Actual position in the final manuscript |
| --- | --- |
| `docs/en/01_architecture.md` → "Section 4.1" | 3.1 |
| `02_request_to_plan` → "4.2" | 3.2 |
| `03_orchestration` → "4.3" | 3.3 |
| `04_traceability` → "4.4" | 3.4 |
| `06_ethics` → "Sections 4.4 **and 6**" | 3.4 and **6** — Section 6 is *Limitations*, see F14 |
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

### F2 — Wrong affiliation for one author *(corrected in revision 1)*

`CITATION.cff` and `.zenodo.json` placed Beatriz Laiate at the *Institute of Science and
Technology, Federal University of São Paulo (UNIFESP), São José dos Campos*. The manuscript
places her at the *Institute of Mathematics, Statistics and Scientific Computing, University
of Campinas (UNICAMP), Campinas*. Both metadata files corrected. The second affiliation of
Braga and Coelho (Kwar-AI Tecnologia em Saúde Pública Ltda.) was missing from both and has
been added.

### F3 — One rounding error, in one of three copies of the same table *(corrected in revision 1)*

`messages_per_user` for group G08 read `4.5` in `data/audit/S1_group_characteristics.csv`
and `4.4` in `section_04_…/derived/group_activity.csv`. 329 / 74 = 4.4459, so `4.4` is
correct; the audit copy was wrong and has been fixed. The root cause was structural: twelve
group rows are maintained in three files, and nothing compared them. See **O1**, now closed.

### F4 — The bilingual promise was not kept *(structure corrected in revision 1, content in revision 2)*

The root `README.md` stated that *every* document existed in both languages. In fact the
entire Section 4 package — five subsection READMEs, the coding guide, five methodology
documents and the writing guide — existed in English only.

**Revision 1** replaced the false claim with an explicit per-document translation-status
table and moved the documentation into `EN/` and `PT/`.

**Revision 2** closes the content gap for *scientific readership*: `EN/` and `PT/` now carry
the same twelve narrative documents in mirrored file names, including new documents that
make the results, the methodology, the case studies, the figure and table inventory and the
complementary analyses readable in both languages. What remains English-only is the
*technical working apparatus* — the writing guide, the claim matrices and the per-folder
method notes — and that is stated in the translation table rather than implied away.

### F5 — Claim identifiers keep the old numbering *(decided in revision 2)*

Claim IDs use the namespace `C3.*`, `C4.*` and `C5.*`, i.e. the *draft's* section numbers,
while the `subsection` column already carries the current numbering. Renumbering would
break the `previous_claim_id` chain that 35 of the 46 rows depend on.

**Decision: keep the identifiers, document the namespace.** The mapping (`C3 → §2`,
`C4 → §3`, `C5 → §4`) is now stated in [`CLAIM_ID_NAMESPACE.md`](CLAIM_ID_NAMESPACE.md),
together with the status vocabulary and an explicit rule that future reorganisations update
`subsection` and never the identifier. No identifier, and no `previous_claim_id`, was
changed.

### F6 — Figure 3 is not in the repository *(documented in revision 2; file still missing)*

The preprint has three figures. Figures 1 and 2 ship as PDF/SVG/PNG from a single
generator. **Figure 3 — the screenshot of the six-task analytical plan — is not in the
repository, in any form.** It is a capture of the running interface, so it cannot be
regenerated from code, and a redrawn "reconstruction" would be a fabricated figure.

**What revision 2 does:** it stops treating Figures 1–3 as one class. `figures/manuscript/`
now separates `diagram_generated_by_code` (Figures 1 and 2, with an archived generator) from
`screenshot_of_real_investigation` (Figure 3, not reproducible). `figures/manuscript/figure3/`
holds the provenance record, the deposit requirements (lossless PNG, native resolution, six
tasks fully visible, interface identifiers cropped) and an explicit caption constraint. The
`MANIFEST.csv` carries a `FIG-3-PNG` row whose `present` field reads **NO**.

**What it does not do:** it cannot deposit the file, because the PDF was supplied as text
and not as a file, and the image cannot be derived from it here. **Open — the authors must
deposit the capture.**

### F7 — Target venue is asserted in the repository but absent from the manuscript *(corrected in revision 2)*

`README.md`, `README.pt-BR.md`, `figures/manuscript/README.md` and
`figures/manuscript/LEIAME.md` all stated *Nature Machine Intelligence*. The manuscript PDF
does not name a venue.

**Corrected.** All four files now identify the material as the companion repository for the
**second version of the preprint (medRxiv)**, and state that no venue decision is recorded
and no identifier is asserted in advance: the medRxiv DOI will be added to the README and to
`CITATION.cff` when it is assigned. No DOI was invented.

### F8 — "Twelve workspace groups" *(minor wording)*

The group table does have twelve rows, but one of them is an ungrouped/open bucket rather
than a named workspace. "Across twelve groups, eleven of which are named workspaces" would
be exact. Not changed, because the manuscript sentence is not wrong, only imprecise.

### F9 — One small group is labelled `internal_test` *(quantified in revision 2; classification unchanged)*

`G11` has one account, ten messages, **zero questions**, and is labelled `internal_test`.
Nothing in the repository establishes that it is internal. As instructed, the classification
was **not** changed.

**What revision 2 adds** is the cost of being wrong, computed from the file:
[`../section_04_deployment_and_use/methodology/G11_CLASSIFICATION_UNCERTAINTY.md`](../section_04_deployment_and_use/methodology/G11_CLASSIFICATION_UNCERTAINTY.md).
The key result: `G11` records **zero user questions**, and every Section 4 analysis is built
from individually coded *prompts*, not from session counts. A reclassification therefore
cannot move any number in the manuscript — not 186, not 141, not the context sizes
33 / 37 / 29 / 17 / 25. At most it changes two descriptive statements about segments: the
`internal_test` segment would fall from 2 groups / 186 sessions / 3,116 messages to
1 / 185 / 3,106, and its share of platform messages from 44.73% to 44.58%.

### F10 — The Ipiranga example was attributed more specifically than the manuscript does *(corrected in revision 2)*

`EXAMPLE_INVENTORY.csv` described EX-01 as *"Municipal health department (Ipiranga, PR)"*.
The manuscript describes the Ipiranga investigation as a traced request, never states a
deployment context, and separately states that usage statistics are not attributed to
geographic locations.

**Corrected.** EX-01 now reads: *"Geography: municipality of Ipiranga (PR), IBGE 4110508.
Requesting user: context not documented in the archive"*, and the note says explicitly that
Ipiranga is the **geographic object** of the investigation and that no institutional
affiliation of the requesting account is recorded, so none is asserted. The same treatment
was applied to EX-15, whose "municipal health secretariat" became "public health
professionals who reported the use, as described in the manuscript", and to the narrative in
`05_real_world_settings/README.md`, which now follows the manuscript and names no
institution.

The distinction the repository now keeps: *where the analysis was about* is documented;
*who asked for it* is not, and is not guessed.

### F11 — One metadata file overstates what the evidence is *(wording)*

`.zenodo.json` describes the material as *"aggregate usage evidence for the evaluation
reported in the manuscript"*. The manuscript is explicit that its analysis *"does not
constitute a controlled evaluation of analytical performance, effectiveness, or institutional
impact"*. Recommend "for the observational analysis reported in the manuscript". Not changed
at this revision, because it is a metadata edit that belongs with the medRxiv deposit.

### F12 — Apparent figure redundancy is intentional *(no action)*

`figures/audit/fig1`–`fig10` duplicate the Section 4 figure set at first glance. They are
declared `legacy_figure … from the earlier draft, not_used` in the material inventory. No
action; the inventory already carries the provenance.

### F13 — One document was missing its section mapping *(corrected in revision 1)*

`05_data_sources.md` / `05_fontes_de_dados.md` was the only narrative document that did not
state which section it expands, although the root README mapped it. Added in both languages.

### F14 — The previous audit was wrong about Section 6 *(corrected in revision 2 — correction of the audit itself)*

Revision 1 recorded, in the F1 table, that the `06_ethics` document pointed at *"Sections 4.4
and 6"* and that the correct mapping was *"3.4 and 5 — there is no Section 6"*. **That was
an error in the audit.** Section 6 exists in the final PDF and is *Limitations*. Revision 1
therefore replaced a partly-correct reference with a wrong one, and propagated it to
`EN/README.md`, `PT/README.md`, both root READMEs and both ethics documents.

**Corrected everywhere:** the ethics and limitations document expands **Sections 3.4 and 6**.
The mapping tables in `README.md`, `README.pt-BR.md`, `EN/README.md` and `PT/README.md` say
so, and `EN/06_ethics_and_limitations.md` and `PT/06_etica_e_limitacoes.md` now open by
stating which two sections they expand and what each one contributes.

The lesson recorded here rather than quietly fixed: a section reference can be wrong in the
*narrowing* direction as well as the widening one, and an audit that "fixes" a reference has
to re-check it against the PDF like any other change.

### F15 — Data-protection statements asserted a legal conclusion *(corrected in revision 2)*

Five files stated that the material *is compatible with* the LGPD (Lei 13.709/2018)
*because* it contains no personal data as defined in Article 5, I, and one case-study file
stated that *neither LGPD nor GDPR is implicated*. Those are legal determinations, and the
repository is not in a position to make them.

**Corrected.** `README.md`, `README.pt-BR.md`, `EN/06_ethics_and_limitations.md`,
`PT/06_etica_e_limitacoes.md`, `methodology/DISCLOSURE.md` §7 and the case-study README now
state what was *done* — aggregation at the extraction boundary, pseudonymised group labels,
suppressed per-account rates below six accounts — and say that whether that suffices is a
determination for the institutions responsible for the deployment. `DISCLOSURE.md` §7 also
records that the earlier sentence was removed for this reason.

**No ethics approval is asserted anywhere**, and none was found to be documented in the
material made available for this audit. The repository now says that explicitly, in the same
sentence, so that the absence is visible rather than inferable.

### F16 — Three copies of the same twelve rows *(closed in revision 2)*

`data/usage_by_group.csv`, `data/audit/S1_group_characteristics.csv` and
`…/01_deployment_and_user_base/derived/group_activity.csv` hold the same twelve group rows
in three shapes, for three readers. That is a reasonable trade-off; drifting silently is not,
and F3 is proof that it happens.

**Corrected.** `data/usage_by_group.csv` is declared the canonical source, and
`analysis/check_group_copies.py` compares the seven shared quantity columns across the three
files for all twelve groups, exiting non-zero on any disagreement. It passes at this
revision: *12 groups × 7 columns agree*. Suppressed cells are allowed to differ from reported
ones; two reported values are not.

### F17 — Internal links and the figure that moved *(checked in revision 2)*

The legacy Graphviz architecture figure was moved from `docs/figures/` to
`figures/manuscript/alternatives/fig_architecture_legacy.png`, where it is labelled as
superseded and not used in the preprint. `docs/` is now a redirect with nothing else in it.
The two documents that embed the image (`EN/01_architecture.md`, `PT/01_arquitetura.md`) were
updated, and their alt text now says that this is not the preprint figure — so a reader who
sees only the caption cannot confuse it with Figure 2.

All internal links in the repository resolve. See §6 for how that was checked.

### F18 — Four files said "Figure 4" about a figure that is no longer Figure 4 *(corrected in revision 2)*

Both root READMEs mapped the legacy Graphviz figure to *"Figure 4"*. In the final manuscript
Figure 4 is the distribution of primary objectives, and the legacy diagram is not a manuscript
figure at all. Corrected: it is now described as an alternative to Figure 2.

## 4. Open items, in priority order

| # | Item | Type | Blocking? |
| --- | --- | --- | --- |
| F6 | Figure 3 capture not deposited | missing evidence | **yes** — the supplement is incomplete without it, and it cannot be produced from this side |
| F9 | `G11` labelled `internal_test` | needs author confirmation | no — quantified; cannot move any manuscript number |
| F11 | `.zenodo.json` "evaluation" wording | metadata wording | no — do together with the medRxiv deposit |
| F8 | "Twelve workspace groups" wording | minor | no |
| F4 | Section 4 working apparatus still English-only | work, not ambiguity | no — scientific content is now bilingual |
| — | medRxiv DOI for the preprint | identifier | not yet assigned; no placeholder invented |

## 5. What this audit did not do

It did not re-execute the case study. The Ipiranga verification outputs already present in
the repository were read and cross-checked against the manuscript's stated result
(1.78 × 10⁻¹⁵ over 52 weeks); the estimators were **not** re-run at revision 2, and the
figures quoted come from `verification/outputs/`. It did not verify the Joinville numbers
(434 deaths, 70.5%, 5,431 YPLL, rate ratio 1.25) against source data, because those live in
a separate repository (`missing-years-joinville`) and are outside this one. It did not
assess the accuracy of the manuscript's scientific claims, only the traceability of the
repository to them. It did not attempt to reconstruct Figure 3. And it did not adjudicate
LGPD compliance — that is precisely the claim it removed.

## 6. Re-running the checks in this audit

```bash
# Section 4 tables and figures (10 pass, 3 fail by design)
python section_04_deployment_and_use/scripts/reproduce_section4.py --repo-root .
python section_04_deployment_and_use/scripts/make_section4_figures.py --repo-root .

# the twelve group rows in three files still agree
python analysis/check_group_copies.py --repo-root .

# supplementary LaTeX tables, with invariant checks
python analysis/build_usage_tables.py --input data --output supplementary
```

Link resolution and the personal-data scan are described in §1; both were run against the
working tree at this revision, and neither is a script in the repository. That is a gap
worth closing, and it is not closed here.
