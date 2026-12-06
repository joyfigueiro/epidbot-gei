# Documentation index / Índice da documentação

The six methodological documents below exist twice, once in English and once in
Portuguese, with the same content. The file names differ only in language.

Os seis documentos metodológicos abaixo existem duas vezes, um em inglês e um em
português, com o mesmo conteúdo. Os nomes de arquivo diferem apenas no idioma.

| Topic / Tema | English | Português | Manuscript section |
| --- | --- | --- | --- |
| Architecture and integration / Arquitetura e integração | [en/01_architecture.md](en/01_architecture.md) | [pt/01_arquitetura.md](pt/01_arquitetura.md) | 3.1 |
| From request to analytical plan / Do pedido ao plano analítico | [en/02_request_to_plan.md](en/02_request_to_plan.md) | [pt/02_do_pedido_ao_plano.md](pt/02_do_pedido_ao_plano.md) | 3.2 |
| Orchestration and adaptive execution / Orquestração e execução adaptativa | [en/03_orchestration.md](en/03_orchestration.md) | [pt/03_orquestracao.md](pt/03_orquestracao.md) | 3.3 |
| Traceability and reproducibility / Rastreabilidade e reprodutibilidade | [en/04_traceability.md](en/04_traceability.md) | [pt/04_rastreabilidade.md](pt/04_rastreabilidade.md) | 3.4 |
| Data sources / Fontes de dados | [en/05_data_sources.md](en/05_data_sources.md) | [pt/05_fontes_de_dados.md](pt/05_fontes_de_dados.md) | 3.1 |
| Ethics and limitations / Ética e limitações | [en/06_ethics_and_limitations.md](en/06_ethics_and_limitations.md) | [pt/06_etica_e_limitacoes.md](pt/06_etica_e_limitacoes.md) | 3.4, 6 (Limitations) |

## Figures / Figuras

`docs/figures/fig_architecture.png` is an **earlier rendering** of the four-layer
architecture diagram, produced with Graphviz before Figure 2 was drawn. It is superseded
by Figure 2 and is **not used in the manuscript**; it is kept as alternative material and
for the history of the artwork. The Graphviz source is in
`docs/figures/src/fig_architecture.dot` and can be rendered with:

```bash
dot -Tpng docs/figures/src/fig_architecture.dot -o docs/figures/fig_architecture.png
```

`docs/figures/fig_architecture.png` é uma **renderização anterior** do diagrama da
arquitetura em quatro camadas, produzida com Graphviz antes de a Figura 2 ser desenhada.
Foi substituída pela Figura 2 e **não é usada no manuscrito**; é mantida como material
alternativo e por histórico da arte. A fonte Graphviz está em
`docs/figures/src/fig_architecture.dot` e pode ser renderizada com o comando acima.

## What is bilingual today, and what is not / O que está bilíngue hoje, e o que não está

| Material | English | Português | Status |
| --- | --- | --- | --- |
| The six documents above | `docs/en/` | `docs/pt/` | Both languages, same content, verified by `analysis/check_references.py` and by `analysis/check_bilingual_parity.py` |
| Repository README | `README.md` | `README.pt-BR.md` | Both languages |
| Final audit report | `FINAL_AUDIT.md` | — | English only, with a Portuguese summary at the top (§ *Resumo em português*) |
| Figure 1 and 2 documentation | `figures/manuscript/README.md` | `figures/manuscript/LEIAME.md` | Both languages |
| Data dictionary | `data/DATA_DICTIONARY.md` | `data/DICIONARIO_DE_DADOS.md` | Both languages |
| Analysis code documentation | `analysis/README.md` | `analysis/LEIAME.md` | Both languages |
| Section 4 evidence package (`section_05_deployment_and_use/`), including methods, coding guide, audit, provenance register and this disclosure | — | — | **English only.** It feeds an English manuscript and is revised while the section is being written; Portuguese versions follow once it is frozen |
| `SECTION_5_WRITING_GUIDE.md`, `SECTION_5_EVIDENCE_MATRIX.csv`, `SECTION_5_MATERIAL_INVENTORY.csv` | — | — | **English only**, same reason |
| Ipiranga case study, verification and reproducibility documents | — | — | **English only**, same reason |

The claim is deliberately narrow. "Bilingual" applies to the material a reader needs in
order to understand the framework and the architecture; it does not yet apply to the
empirical-section package, and saying so is better than a blanket promise the repository
cannot keep.

A afirmação é deliberadamente estreita. "Bilíngue" vale para o material de que um leitor
precisa para entender o arcabouço e a arquitetura; ainda não vale para o pacote da seção
empírica, e dizer isso é melhor do que uma promessa genérica que o repositório não cumpre.

## Section 4 documentation / Documentação da Seção 4

The Section 4 evidence package is documented in
[`../section_05_deployment_and_use/`](../section_05_deployment_and_use/), starting from
its `README.md`, with methods in `methodology/SECTION5_METHODS.md`, the consistency audit
in `methodology/CONSISTENCY_AUDIT.md`, the register of what could not be recovered in
`methodology/PROVENANCE_REGISTER.md`, and the data-protection statement in
`methodology/DISCLOSURE.md`.

O pacote de evidências da Seção 4 está documentado em
[`../section_05_deployment_and_use/`](../section_05_deployment_and_use/), a partir do
`README.md`, com os métodos em `methodology/SECTION5_METHODS.md`, a auditoria de
consistência em `methodology/CONSISTENCY_AUDIT.md`, o registro do que não pôde ser
recuperado em `methodology/PROVENANCE_REGISTER.md` e a declaração de proteção de dados em
`methodology/DISCLOSURE.md`.

Note on numbering inside these documents: the Section 4 package keeps its historical file
and directory names (a `5` in `section_05_deployment_and_use/`, `SECTION5_METHODS.md`,
`t5_*.tex`, `fig5_*.png`), but the prose inside them refers to the current Section 4 of
the manuscript. Numbers such as "§4.2" **inside** a methodological document are internal
sections of that document, not manuscript subsections; where a manuscript subsection is
meant it is written as "manuscript Section 4.2".

Nota sobre a numeração dentro destes documentos: o pacote da Seção 4 mantém os nomes
históricos de arquivo e diretório (um `5` em `section_05_deployment_and_use/`,
`SECTION5_METHODS.md`, `t5_*.tex`, `fig5_*.png`), mas a prosa dentro deles se refere à
Seção 4 atual do manuscrito. Números como "§4.2" **dentro** de um documento metodológico
são seções internas daquele documento, não subseções do manuscrito; quando se quer a
subseção do manuscrito, escreve-se "manuscrito, Seção 4.2".
