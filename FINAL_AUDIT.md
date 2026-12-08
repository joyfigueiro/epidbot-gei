# FINAL_AUDIT — repository consolidation, revision 3

**Repository:** `joyfigueiro/epidbot-gei` · **Branch:** `docs/section-renumbering` (PR #2)
**Scope:** close the revision, not extend it. No manuscript text was rewritten, no analysis was
redone, no Zenodo release was created.
**Reference document:** the updated PDF of *Generalized Epidemic Intelligence: A Framework for
AI-Assisted Epidemiological Investigation* (second version; posted as a medRxiv preprint,
doi:10.64898/2026.06.18.26355985).

## Resumo em português

Esta revisão encerra a consolidação do repositório. Foram corrigidos metadados e licenças,
removidas as afirmações de rastreabilidade completa do caso Ipiranga, retirada a declaração
categórica de conformidade com a LGPD, atualizado o inventário das oito figuras, geradas
propostas compactas para as Figuras 1 e 2 (a Figura 8 não foi desenhada — ver O4), trocados os
três `FAIL by design` por `NOT AVAILABLE`, e consolidadas as dependências num único
`requirements.txt`. As seis taxas padronizadas, os quatro contrastes de razão de taxas e os
totais de YPLL do repositório *missing-years-joinville* foram reconferidos e não mudaram. Os
testes correram em ambiente limpo: **211 ficheiros reproduzidos byte a byte**. Ficam sete itens
abertos, todos dependentes de decisão das autoras e do autor (secção 7).

---

## 1. Method

Every finding below was produced by reading the repository and comparing it with the manuscript,
not by trusting the previous revision. Where a claim could be computed, it was computed; where it
could not, it is reported as not available rather than estimated. Two mechanical guards were
written for this pass and are now part of the reproduction recipe:

| Guard | What it prevents | File |
| --- | --- | --- |
| `check_references.py` | a document still pointing at the previous numbering, a relative link that does not resolve, a backticked path that does not exist | `analysis/check_references.py` |
| `check_bilingual_parity.py` | an English/Portuguese pair drifting apart structurally or numerically | `analysis/check_bilingual_parity.py` |

---

## 2. Documentation and metadata

### F16 — The licence named the wrong manuscript and the wrong address

`LICENSE` carried the **revision-1 title** ("an agentic architecture for automated, LLM-driven and
adaptive epidemiological investigation") and credited **`github.com/joyfigueiro/gei-epidbot-supplementary`**,
an address that does not exist. Anyone reusing the material would have cited a paper that is not
this one and a URL that 404s.

*Fixed:* title and URL corrected to the manuscript and `github.com/joyfigueiro/epidbot-gei`, with
the version tag removed (there is no release).

### F17 — Beatriz Laiate's affiliation: UNIFESP in the metadata, UNICAMP in the manuscript

`CITATION.cff` and `.zenodo.json` recorded "Institute of Science and Technology, Federal University
of São Paulo, São José dos Campos". The manuscript gives affiliation 3 as "Institute of Mathematics,
Statistics and Scientific Computing, University of Campinas (UNICAMP)".

*Fixed:* both files now follow the manuscript, since the manuscript is the reference. **This is not
verified against her own record — it is a correction to match the paper, and it is open item O1.**
The second affiliation (Kwar-AI) of the first two authors, present in the manuscript, was missing
from both files and has been added.

### F18 — A version number and a release date that no release supports

`CITATION.cff` claimed `version: 1.0.0` and `date-released: 2026-11-25`, and `.zenodo.json`
announced a release. No Zenodo release exists, and no tag does either.

*Fixed:* both fields removed rather than kept as placeholders. `README` §8 now says to cite the
**commit hash**, which is checkable, instead of a version tag, which is not.

### F19 — The LaTeX class was asserted and could not be checked

The README and both figure READMEs stated that the manuscript is "typeset with the LaTeX `article`
class". A compiled PDF does not carry its class, and nothing in the repository records it. A
reproducible-looking statement that cannot be verified from the artefact is worse than no statement.

*Fixed:* omitted everywhere. The **width** of the figures (183 mm, double column) is kept, because
that one is in the geometry of the files and can be measured.

Also in this group: the licence scope was vague ("Code in `analysis/`: MIT"), which was wrong —
Python lives in four other places. Both READMEs now carry an explicit table mapping file types to
licences, and `LICENSE` and `LICENSE-CODE` each open with a scope paragraph.

---

## 3. Ipiranga: what the archive supports

This was the most serious defect left in the repository, and it was in three files that a reviewer
would read first.

### F20 — "Traced end to end" / "the full chain archived"

`EXAMPLE_INVENTORY.csv` (EX-01) said *"Only fully traced investigation in the repository: request to
plan to tools to data to code to figure to verification"*. `05_real_world_settings/README.md` said
*"the full chain archived: request, plan, tool calls, retrieved data, …"*. `SECTION_5_WRITING_GUIDE.md`
offered *"A full investigation can be traced end to end — one case, fully archived"*.

The manuscript says the opposite: *"The original task plan, its potential revisions, the complete
chronological sequence of tool calls, and the original numerical execution output could not be
recovered."* The repository was claiming more than the paper, which is the worst direction for the
error to run.

*Fixed in four places* — the CSV, the subsection README, the writing guide and
`SECTION_5_MATERIAL_INVENTORY.csv` (which had the same phrase in a `title` field). All now say
**partially reconstructed**, and enumerate what was *not* recovered.

### F21 — The verification pass was called independent

`05_real_world_settings/README.md` described "an independent verification pass" and used it as
"the behaviour the manuscript claims for the architecture, demonstrated on a real case". The
manuscript is explicit that the check was "conducted using EpidBot **at the authors' request**".
A self-check presented as independent validation is not a small wording problem.

*Fixed:* the pass is described as conducted by the authors, its value is stated as *a mistake found
and corrected in public*, and two sentences that converted it into a demonstration of a specific
adaptive decision were removed. The claim table in `SECTION_5_EVIDENCE_MATRIX.csv` (C5.4.1) was
rewritten to match.

### F22 — Institutional attribution without a document behind it

EX-01's context read "Municipal health department (Ipiranga, PR)" and EX-15's "Municipal health
secretariat (Joinville, SC)". Nothing in the archive records either affiliation: the manuscript
describes the Ipiranga case by *geography* and the Joinville case as work by "a public health
professional".

*Fixed:* both contexts now separate the geographic object of the investigation — which is
documented — from the institutional context of the requesting user, which is not. The Joinville
paragraph no longer says a "municipal health secretariat" prepared the proposal; it says the
analysis was prepared for a funding proposal, which is what the external repository records.

### InfoDengue / Mosqlimate redistribution rights — unresolved, and recorded as unresolved

`case_studies/01_ipiranga_dengue_rt/NOTICE.md` already did the right thing: the RO-Crates carry no
`license`, `creator` or `publisher` field, the upstream terms were not retrieved, and the file lists
three options with a recommendation (replace the two Parquets with a retrieval script plus
checksums). The repository does **not** assert a licence over those files, and the root `LICENSE`
now says so explicitly.

*Nothing was changed here and nothing could be:* confirming the terms requires contacting the
producers. **Open item O2.** Meanwhile the risk is contained by the fact that no licence is
asserted, and the mitigation costs nothing analytically.

---

## 4. Privacy, ethics and legal claims

### F15 — A categorical LGPD compliance statement

`methodology/DISCLOSURE.md` §7 read: *"The material is compatible with the Brazilian General Data
Protection Law (Lei 13.709/2018) **because** it contains no personal data as defined in Article 5,
I…"*. That is a legal conclusion, and it is not one a repository can reach about itself. Article 5
is not the test an institution applies, the anonymisation standard under the LGPD is not simply
"no identifiers in the published aggregate", and nothing in the archive records a determination by
anyone competent to make one.

*Fixed:* §7 now separates two things that were fused. **What was done** — aggregation at the
extraction boundary, discarded identifiers, pseudonymous group codes, suppression of exact counts
below six accounts — is a property of the pipeline and is verifiable here. **What was formally
decided** is stated as *not recorded*, and no approval, no waiver and no legal determination is
asserted. The same correction was applied to `case_studies/01_ipiranga_dengue_rt/README.md`, which
had a lighter version of the same sentence ("neither LGPD nor GDPR is implicated"). The DISCLOSURE
checklist gained item 8, and the two "author check" items now read "open" instead of "verified".

### F23 — Privacy scan

A pattern scan over every text file in the repository:

| Pattern | Hits | Assessment |
| --- | --- | --- |
| e-mail address | 5 | the three authors' correspondence addresses, in `CITATION.cff` and the README contact — intended |
| absolute personal path (`/home/…`, `/Users/…`) | 0 | — |
| API key, secret, password, bearer token | 0 | — |
| OpenAI / GitHub / AWS / Slack token formats | 0 | — |
| private key block, JWT | 0 | — |
| IPv4 address | 0 | — |
| `session_id` | 2 | both are prose, in sentences that *prohibit* publishing session identifiers |
| real account names or workspace group labels | 0 | groups appear only as `G01`–`G12` |
| out-of-scope clinical requests | 0 | described by category only, as `DISCLOSURE.md` §4 requires |

**Git history.** The clone used for this pass is shallow (`--depth 1`), so history **was not
scanned** and this document does not claim it was. A history scan needs a full clone and a tool
such as `gitleaks` or `git log -S`; it is **open item O5**, with the command in §8.

---

## 5. Figures

The manuscript typesets eight figures. The repository was documenting two.

### F24 — Figure 4 was described twice, wrongly both times

`README.md` mapped `docs/figures/fig_architecture.png` — a legacy Graphviz rendering — to
"Figure 4". `SECTION_5_MATERIAL_INVENTORY.csv` classified `fig5_4_analytical_objectives` as
"supplementary Figure S2". In the manuscript, **Figure 4 is the distribution of analytical
objectives** and the Graphviz diagram is not used at all.

*Fixed:* the legacy diagram is now "not a manuscript figure — an earlier rendering, kept as
alternative material", in both READMEs and in `docs/README.md` (which also had a wrong path:
`figures/fig_architecture.png` instead of `docs/figures/`). `fig5_4` is Figure 4, main text.
`fig5_3` was also promoted from "supplementary" to Figure 7, which is what the manuscript
calls it.

### F25 — The inventory had no rows for the figures that are actually typeset

Figures 1, 2, 3 and 8 had no entry anywhere; Figure 8 had no entry at all.

*Fixed:* `SECTION_5_MATERIAL_INVENTORY.csv` and `figures/manuscript/MANIFEST.csv` now list all
eight, with a new `figure_class` column and three classes:

| Class | Figures | Regenerable? |
| --- | --- | --- |
| original artwork, supplied by the authors, as it appears in the preprint | 1, 2, 8 | no — it is the source |
| screen capture of a real investigation | 3 | no — never redrawn |
| reproducible quantitative output drawn from verified tables | 4, 5, 6, 7 | yes, and no number in them is typed |

The four PNGs the authors added to `figures/` are recorded as `main`; the previously shipped
`figure1_*/figure2_*` are recorded as `reproducible_variant`, **not** as the manuscript artwork.
Figure 3 is explicitly marked as a capture and is not regenerated by anything.

### F26 — Compact proposals

`figures/manuscript/src/make_compact_figures.py` draws reduced-label versions of the conceptual
figures, with a numbered layout check: every text block is measured against its container and
every pair of labels is tested for overlap before the file is written. Current state: **0 layout
problems**, 4322 px wide PNG at 600 dpi plus PDF and SVG.

| Proposal | Size | Labels |
| --- | --- | --- |
| `figure1_gei_framework_compact.*` | 183 × 76 mm | 11 |
| `figure2_epidbot_architecture_compact.*` | 183 × 84 mm | 13 |

Every label comes from the manuscript caption of that figure; nothing was added to fill a gap. The
files carry the suffix `_compact`, a footer line saying they are proposals, and `not_used` in both
inventories. **They are not manuscript figures and are not marked as definitive.**

**Figure 8 was not drawn.** Its caption is not available in this repository and the only asset is a
flattened PNG; redrawing it would mean inventing content. **Open item O4** — needs the editable
source, or the caption plus a list of labels to keep.

### Quantitative figures — standardised, and the Ipiranga labels corrected

The six Section 4 figures already went through one `apply_style()`; that is now stated in the
README as a property rather than left implicit. The **complementary Ipiranga figure** was the
outlier: it used its own ad-hoc style and, worse, two labels that were wrong.

| Label | Before | Now |
| --- | --- | --- |
| left axis | "notified cases / week" | **"Notified dengue cases (n)"** |
| interval | "Rt 95% CI" | **"95% CrI"** |

The posterior of the Cori et al. estimator is Gamma and the bounds are its 2.5th and 97.5th
percentiles: a **credible** interval. `case_studies/01_ipiranga_dengue_rt/figures/make_rt_complementary.py`
draws the corrected figure in the house style, reading the archived verification CSV without
recomputing anything (52 weeks, 137 notified cases, 12 weeks whose CrI lies entirely above 1).

The same wrong wording is **kept** in `reproducibility/reproduce_rt.py`, on purpose: that figure
exists to be compared pixel by pixel with archived plot 2735, and rewriting its legend would
invalidate the archived comparison. A `TERMINOLOGY` note in that script explains the distinction.

---

## 6. Reproducibility

### F27 — Three "FAIL by design"

`reproduce_section5.py` reported three availability checks as `FAIL` and the README explained that
they "fail by design". A failed test and an absent piece of evidence are not the same thing, and
conflating them trains a reader to ignore `FAIL`.

*Fixed:* the report now has three statuses — `pass`, `FAIL`, `NOT AVAILABLE` — and the three
availability checks report **NOT AVAILABLE** with the reason. `FAIL` now means only "the
recomputation disagrees with a stored number", and the script exits non-zero on any `FAIL`.

### Clean-environment run

Dependencies consolidated into a single root `requirements.txt`. The two per-script files stay, and
the reason is written down: the case-study file pins the exact versions of the verification
environment, and a verification re-run against a different library version is not the same
verification.

The test: fresh copy of the repository, generated outputs deleted, every script run, then compared
against the committed files.

| Script | Exit | Effect |
| --- | --- | --- |
| `analysis/check_references.py` | 0 | 139 text files, no stale numbering, no broken link, no missing path |
| `analysis/check_bilingual_parity.py` | 0 | 10 bilingual pairs, same structure and same numbers |
| `analysis/build_usage_tables.py` | 0 | 5 invariants pass; Tables S1–S3 rewritten |
| `section_05…/reproduce_section5.py` | 0 | 18 derived tables, 12 LaTeX tables; **10 pass, 0 FAIL, 3 NOT AVAILABLE** |
| `section_05…/make_section5_figures.py` | 0 | 6 figures |
| `figures/manuscript/src/gei_figures.py` | 0 | 2 figures, `TOTAL ISSUES: 0` |
| `figures/manuscript/src/make_compact_figures.py` | 0 | 2 proposals |
| `case_studies/…/figures/make_rt_complementary.py` | 0 | 1 figure |

**212 files reproduced byte-for-byte identical** to the committed versions, with nothing
extra left behind. To make that possible,
three generators were made deterministic: the PDF and SVG outputs no longer carry a timestamp, and
the SVG identifiers are salted.

One caveat, measured rather than assumed: `gei_figures.py` produces byte-identical files across two
runs in the same environment, but **not** across environments that differ in font. The committed
variants were rendered with Liberation Sans; without it the script falls back to DejaVu Sans, which
is wider. Layout is preserved (the fallback is the conservative case, checked at build time), bytes
are not. This is documented in `figures/manuscript/README.md`.

### The quantitative results did not need recalculating, and were not touched

Recomputing the Section 4 corpus reproduces every archived marginal: capability prevalence, depth
distribution, the co-occurrence matrix cell by cell, the objective distribution, the context
profile, the funnel 36 + 9 + 141 = 186, the weekday totals, and the expected non-additivity of the
group rows (10,937 > 6,967).

---

## 7. Open items — only the authors can close these

| # | Item | Why the repository cannot decide it | What is needed |
| --- | --- | --- | --- |
| **O1** | Beatriz Laiate's affiliation | Corrected to match the manuscript (UNICAMP); her own record is the authority | One line confirming UNICAMP, or the correct affiliation |
| **O2** | Redistribution rights for the two InfoDengue/Mosqlimate Parquets | The RO-Crates carry no licence; the terms were never retrieved | Either confirm the upstream terms and record the attribution string, or replace the Parquets with a retrieval script plus checksums (recommended, costs nothing analytically) |
| **O3** | `fig5_5` (activity rhythm) and `fig5_6` (friction) reclassified from `main`/`supplementary` to `not_used` | Neither is among the eight figures typeset in the current version. If the manuscript does typeset them, this is wrong and should be flipped | Confirm the eight-figure list is the complete one |
| **O4** | Compact version of Figure 8 | Its caption is not in the repository and the only asset is a flattened PNG; redrawing it would mean inventing content | The editable source, or the caption plus which labels to keep |
| **O5** | Git history scan for credentials and identifiers | The clone available for this pass is shallow (`--depth 1`); history was not scanned and this audit does not claim it was | Run the commands in §8 on a full clone |
| **O6** | The `RES` circularity | Disclosed throughout (`DISCLOSURE.md` §6), not resolved: part of the corpus is the production of this manuscript | Nothing technical — a sentence in the manuscript that keeps saying so |
| **O7** | Seven item translations of the Section 4 package | The package is English-only and the bilingual rule is stated as narrow rather than broken | Portuguese versions when the section freezes |

Items the authors previously raised that are **closed**: the section renumbering (verified by
`check_references.py`), `Sections 3.4 and 6 (Limitations)` (kept as instructed), and the
manuscript-vs-internal numbering distinction (now written in `docs/README.md`).

---

## 8. How to re-run this audit

```bash
git clone https://github.com/joyfigueiro/epidbot-gei.git && cd epidbot-gei
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python analysis/check_references.py --repo-root .          # numbering, links, paths
python analysis/check_bilingual_parity.py --repo-root .    # EN/PT structural + numeric parity
python analysis/build_usage_tables.py --input data --output supplementary
python section_05_deployment_and_use/scripts/reproduce_section5.py
python section_05_deployment_and_use/scripts/make_section5_figures.py
python figures/manuscript/src/gei_figures.py figures/manuscript
python figures/manuscript/src/make_compact_figures.py figures/manuscript/compact
python case_studies/01_ipiranga_dengue_rt/figures/make_rt_complementary.py
```

History scan (O5), on a **full** clone:

```bash
git clone --no-single-branch https://github.com/joyfigueiro/epidbot-gei.git
cd epidbot-gei
git log --all --oneline | wc -l
git log --all -S 'api_key' -S 'Authorization' -S 'sk-' --oneline
pipx run gitleaks detect --source . --verbose
```

Companion repository (`missing-years-joinville`), the parts relevant to this audit:

```bash
git clone https://github.com/joyfigueiro/missing-years-joinville.git && cd missing-years-joinville
python scripts/11_rate_ratio_overlap.py    # guard: the six ASRs must reproduce
python scripts/12_small_cell_audit.py      # disclosure audit
```

---

## 9. Companion repository — `missing-years-joinville`

Five items, as requested. No headline number was modified; the six standardised rates were
re-derived from the committed tables and reproduce to within 0.01 per 100,000, which
`scripts/11_rate_ratio_overlap.py` enforces as a guard before it will run.

| Item | What was done |
| --- | --- |
| **PySUS vs the script interface** | `requirements.txt` declared `pysus>=1.0` while `01_fetch_sim.py` calls `pysus.online_data.SIM.download(uf, year)`, the 0.x entry point. The pin now matches the code (`pysus>=0.2,<1.0`), and the import is guarded so a missing interface raises an actionable message instead of `ImportError` inside a 135-iteration loop. Porting `find_parquet()` to the 1.x API remains a one-function task and touches no analytical step |
| **Licensing** | `LICENSE` (CC BY 4.0: documentation, aggregates, figures) and `LICENSE-CODE` (MIT: every `.py`). Neither covers the source data; SIM/DATASUS and IBGE attribution is spelled out. **Authors' confirmation needed** |
| **Small-count disclosure** | New `scripts/12_small_cell_audit.py`. The finding is not the two single-death cells in `inequality_descriptives_joinville.csv`; it is that the same rows publish `median_age` and `pct_lt70` **for a group of one**, and a median over one observation is that person's age at death. `--write-redacted` produces a proposed copy that blanks those statistics for groups below 3 and keeps every count. **Not applied** — it would change a table the manuscript quotes |
| **Rate-ratio tests over overlapping geographies** | New `scripts/11_rate_ratio_overlap.py`. States the direction of the error (positive covariance ⇒ the independence variance is conservative) and removes the overlap instead of modelling it, rebuilding each contrast against SC-minus-Joinville and Brazil-minus-Joinville. Largest shift in a point estimate **1.5 %** (breast vs SC, moving away from the null); no conclusion changes. `results/rate_ratio_tests.csv` untouched |
| **Exact commit as evidence** | New `EVIDENCE_COMMIT.md`: commit `fca6c929`, the six claims the GEI manuscript takes from that repository with their files, and a list of everything added since with the statement that every file in `results/` from that commit is byte-identical |

One thing the audit found on the way, worth recording because it looks like a defect and is not:
the Brazil totals in `rates_pooled_2020_2024.csv` (96,081 breast, 34,918 cervix) are 4 and 1 deaths
higher than the age-group table, because the age-group table contains only deaths with a known age.
That is the same exclusion `premature_mortality_ypll.csv` already reports as `deaths_with_known_age`,
and it moves no rate at the quoted precision. `scripts/11_rate_ratio_overlap.py` prints the
reconciliation instead of hiding it.

---

## 10. What this revision deliberately did not do

* It did not rewrite the manuscript, and it did not change a single reported result.
* It did not create a Zenodo release, a DOI, a version tag or a release date. The DOI now
  recorded in `CITATION.cff` and `.zenodo.json` (10.64898/2026.06.18.26355985) is the preprint's,
  assigned by medRxiv, not created by this revision (see §11).
* It did not delete anything. The ten legacy audit figures, the `10,863` tombstone and every
  superseded figure remain in place.
* It did not mark the compact proposals as approved, and it did not claim the four PNGs supplied by
  the authors are reproducible — they are the source.
* It did not scan the Git history (§4), and it does not claim the repository is free of third-party
  redistribution questions (O2).

---

## 11. Addendum (2026-12-08) — the preprint DOI

The second version of the preprint was posted on medRxiv, and its DOI entered the
metadata records. Nothing else in this audit changed: no reported number, no script, no
figure, no dataset, and no Zenodo release.

### What was recorded

| Item | Value | How it was verified |
| --- | --- | --- |
| DOI | `10.64898/2026.06.18.26355985` | Resolved through Crossref, 2026-12-08 |
| Title | *Generalized Epidemic Intelligence: A Framework for AI-Assisted Epidemiological Investigation* | Crossref record; matches the manuscript PDF |
| Type / institution | `posted-content` / medRxiv, publisher `openRxiv` | Crossref record |
| First posted | 2026-06-22 | Crossref `posted` field |
| Abstract | Identical to the manuscript abstract | Compared against the PDF |
| Version cited | 2 | Supplied by the authors (`…26355985v2`); **not** a Crossref field |

Files changed: `CITATION.cff`, `.zenodo.json`, `README.md`, `README.pt-BR.md`,
`figures/manuscript/README.md`, `figures/manuscript/LEIAME.md`, and the scope line of this
file. The previous wording — that the preprint was *in preparation* and that no DOI existed
— was true when written and is now false, so it was replaced everywhere it appeared rather
than left standing in one place.

### Two incidental defects found while editing those files

* **`CITATION.cff` did not validate against the CFF 1.2.0 schema.** For the first two
  authors, `affiliation` was a YAML list, which the schema does not allow — it requires a
  single string. The file was already invalid before this addendum; GitHub's "Cite this
  repository" widget reads the same schema. Both affiliations are now one semicolon-joined
  string. Validated with `jsonschema` against the published 1.2.0 schema: **valid**.
* **`.zenodo.json` declared the record a supplement to itself.** The first
  `related_identifiers` entry pointed `isSupplementTo` at
  `https://github.com/joyfigueiro/epidbot-gei`, the very record being described. It now
  points at the preprint DOI (`publication-preprint`), which is what the relation was for.

### What is deliberately not asserted

* **No date is given for version 2.** Crossref exposes one `posted` date for the DOI
  (2026-06-22) and no per-version dates; the DOI itself carries no version suffix. The
  version number comes from the URL supplied by the authors, not from the DOI record.
* **No Zenodo DOI, version tag or release date** is claimed for this repository. The DOI
  recorded here belongs to the preprint, and it sits in `references` in `CITATION.cff`, not
  in `identifiers`, so that no machine reading the file concludes the repository itself
  carries it.
* **The repository is still not a published record.** Whether to mint a Zenodo DOI, and with
  which version, remains a decision for the authors (open item O3).

### Resumo em português

A segunda versão do preprint foi depositada no medRxiv e o DOI entrou nos metadados.
Verificado no Crossref em 2026-12-08: tipo `posted-content`, instituição medRxiv, primeira
postagem em 2026-06-22. O DOI não tem sufixo de versão — a versão 2 vem da URL informada
pelas autoras e pelo autor, não do registro. Nenhum número, script, figura ou dado mudou, e
nenhum release foi criado no Zenodo. Ao editar os arquivos, dois defeitos anteriores
apareceram: o `CITATION.cff` não passava na validação do esquema CFF 1.2.0 porque
`affiliation` estava como lista, e o `.zenodo.json` declarava o registro como suplemento de
si mesmo. Ambos corrigidos e verificados.
