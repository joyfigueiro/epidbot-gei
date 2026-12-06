# EN — English documentation

English side of the supplementary repository for

> **Generalized Epidemic Intelligence: A Framework for AI-Assisted Epidemiological Investigation**
> Joyce Figueiró Braga, Flávio Codeço Coelho, Beatriz Laiate

Portuguese counterpart: [`../PT/README.md`](../PT/README.md). Both folders carry the same
file names, so any document can be reached by swapping `EN/` for `PT/`.

---

## 1. Documents indexed to the final manuscript

The section numbers below refer to the **final manuscript**, in which the standalone
related-work section no longer exists. An earlier draft of this repository was indexed to
a structure in which *Related work* was Section 2, which shifted every later section by
one. That drift was corrected; see [`AUDIT.md`](AUDIT.md), finding **F1**.

| Document | Expands | Content |
| --- | --- | --- |
| [`01_architecture.md`](01_architecture.md) | Section 3.1 | The four layers, the contract-based capability layer, descriptor-based integration of sources |
| [`02_request_to_plan.md`](02_request_to_plan.md) | Section 3.2 | How a free-text request becomes an ordered task plan; underspecification and ambiguity |
| [`03_orchestration.md`](03_orchestration.md) | Section 3.3 | The reasoning-and-action loop, tool dispatch, adaptive repair |
| [`04_traceability.md`](04_traceability.md) | Section 3.4 | What is recorded, what is not, and what "reproducible" does and does not mean here |
| [`05_data_sources.md`](05_data_sources.md) | Section 3.1 | The data families reachable by the system |
| [`06_ethics_and_limitations.md`](06_ethics_and_limitations.md) | Sections 3.4 and 6 | Data protection, scope boundaries, known limitations |

### Reading the results (07–12)

These six documents exist so that the empirical part of the repository can be read without
opening a single CSV or script. They are the didactic layer, and each one is written for a
reader who has the manuscript in front of them.

| Document | Expands | Content |
| --- | --- | --- |
| [`07_results_section4.md`](07_results_section4.md) | Section 4 | Every quantity in Section 4, with the file that produces it and what it does **not** mean |
| [`08_methods.md`](08_methods.md) | Sections 4.1–4.3 | Counting units, the eligibility rule, the single coding pass, and what the evidence cannot support |
| [`09_case_studies.md`](09_case_studies.md) | Section 4.4 | The two cases, the three evidence levels (E1/E2/E3), and why geography is not affiliation |
| [`10_figures_and_tables.md`](10_figures_and_tables.md) | Section 4 | Every figure and table: what it shows, whether it can be regenerated, and what is superseded |
| [`11_complementary_analyses.md`](11_complementary_analyses.md) | Section 4 | The eight analyses published here and not used in the manuscript, and what they must not be used to claim |
| [`12_reproducing.md`](12_reproducing.md) | Section 3.4 | The four commands, their exact expected output, and the three checks that fail on purpose |

### Audit and identifiers

| Document | Content |
| --- | --- |
| [`AUDIT.md`](AUDIT.md) | Audit of this repository against the final manuscript: what was verified, corrected, and left open |
| [`CLAIM_ID_NAMESPACE.md`](CLAIM_ID_NAMESPACE.md) | Why claim identifiers read `C3`/`C4`/`C5` when the sections are 2/3/4, and the rule for future reorganisations |

## 2. The Section 4 evidence package

The empirical material for Section 4 (*Generalized Epidemic Intelligence in Practice*)
lives outside this folder, because it is code and data rather than narrative:

| What | Where |
| --- | --- |
| Four subsection folders, methods, consistency audit, provenance register, disclosure policy | [`../section_04_deployment_and_use/`](../section_04_deployment_and_use/README.md) |
| Writing guide and claim-to-evidence map | [`../SECTION_4_WRITING_GUIDE.md`](../SECTION_4_WRITING_GUIDE.md), [`../SECTION_4_EVIDENCE_MATRIX.csv`](../SECTION_4_EVIDENCE_MATRIX.csv), [`../SECTION_4_MATERIAL_INVENTORY.csv`](../SECTION_4_MATERIAL_INVENTORY.csv) |
| Derived tables that every number in Section 4 comes from | `../section_04_deployment_and_use/*/derived/` |
| Figures and LaTeX tables | `../section_04_deployment_and_use/figures/`, `../section_04_deployment_and_use/tables/` |
| Scripts that rebuild every table and figure | `../section_04_deployment_and_use/scripts/` |
| The traced investigation (Ipiranga, dengue, R_t) | [`../case_studies/01_ipiranga_dengue_rt/`](../case_studies/01_ipiranga_dengue_rt/README.md) |

## 3. Translation status

Equivalent content means the same documents in both languages — not the same *volume*
translated on the same day. This table is the authoritative record.

| Document | EN | PT |
| --- | --- | --- |
| Index | `README.md` (this file) | [`../PT/README.md`](../PT/README.md) |
| `01`–`06` architecture and ethics | present | present (`../PT/01_arquitetura.md` … `06_etica_e_limitacoes.md`) |
| `07`–`12` results, methods, cases, figures, complementary analyses, reproduction | present | present (`../PT/07_resultados_secao4.md` … `12_reproducao.md`) |
| Audit report | `AUDIT.md` | [`../PT/AUDITORIA.md`](../PT/AUDITORIA.md) |
| Claim identifier namespace | `CLAIM_ID_NAMESPACE.md` | [`../PT/NAMESPACE_DE_CLAIMS.md`](../PT/NAMESPACE_DE_CLAIMS.md) |
| `section_04_deployment_and_use/**` working apparatus (per-folder READMEs, methods, consistency audit, provenance register, disclosure) | present | **English only — technical working apparatus** |
| `SECTION_4_WRITING_GUIDE.md`, `SECTION_4_*.csv` | present | **English only — technical working apparatus** |

**What "equivalent" means here, and what it does not.** The scientific content of the
repository — architecture, results, methodology, case studies, figures and tables,
complementary analyses, reproduction, ethics and limitations, audit — is now present in
both languages as fifteen mirrored documents. What remains English-only is the *working
apparatus*: the folder-level methods notes, the consistency audit, the provenance register,
the disclosure policy, the writing guide and the two claim matrices. Those documents record
how individual numbers were produced and are revised continuously while a section is being
written; translating them on every edit would produce two divergent copies, which is worse
than one authoritative copy. The distinction is stated here rather than blurred.

An earlier revision of this repository claimed that *every* document existed in both
languages, which was not true. See [`AUDIT.md`](AUDIT.md), finding **F4**.

## 4. What is deliberately not here

The EpidBot application source code is not distributed. What is distributed is the
documentation of the architecture, the aggregate evidence, and the code that turns that
evidence into every table reported in the manuscript, so that the arithmetic and the
aggregation choices can be verified without access to the deployed system.
