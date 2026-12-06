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
| [`06_ethics_and_limitations.md`](06_ethics_and_limitations.md) | Sections 3.4 and 5 | Data protection, scope boundaries, known limitations |
| [`AUDIT.md`](AUDIT.md) | — | Audit of this repository against the final manuscript: what was verified, corrected, and left open |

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
| `README.md` (this index) | present | [`../PT/README.md`](../PT/README.md) |
| `01`–`06` narrative documents | present | present (`../PT/01_arquitetura.md` … `06_etica_e_limitacoes.md`) |
| Audit report | `AUDIT.md` | [`../PT/AUDITORIA.md`](../PT/AUDITORIA.md) |
| `section_04_deployment_and_use/**` (READMEs, methods, audits) | present | **English only — translation pending** |
| `SECTION_4_WRITING_GUIDE.md`, `SECTION_4_*.csv` | present | **English only — translation pending** |

The Section 4 package is English-only at the time of this audit. This is recorded rather
than papered over: the root `README.md` previously claimed that *every* document existed in
both languages, which was not true. See [`AUDIT.md`](AUDIT.md), finding **F4**.

## 4. What is deliberately not here

The EpidBot application source code is not distributed. What is distributed is the
documentation of the architecture, the aggregate evidence, and the code that turns that
evidence into every table reported in the manuscript, so that the arithmetic and the
aggregation choices can be verified without access to the deployed system.
