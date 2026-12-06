# 10. Figuras e tabelas: o que cada uma mostra e como é feita

Expande a **Seção 4** e o pacote de figuras. É o inventário a consultar quando você precisa
saber se uma figura é diagrama, captura de tela ou gráfico — e se ela está no manuscrito.

Versão em inglês: [`../EN/10_figures_and_tables.md`](../EN/10_figures_and_tables.md).

---

## 1. Os três tipos de figura neste repositório

| Tipo | Reproduzível? | Quais figuras | Consequência |
| --- | --- | --- | --- |
| **Diagrama, gerado por código** | sim, a partir de script arquivado | Figuras 1 e 2 do manuscrito | pode ser reconstruído e conferido por máquina |
| **Captura de tela de uma investigação real** | **não**, nem em princípio | Figura 3 do manuscrito | evidência de um evento; uma versão redesenhada seria fabricada |
| **Gráfico, gerado a partir de tabela derivada** | sim, a partir dos CSVs | Figuras 4–7 do manuscrito, mais gráficos complementares | nenhum número em um gráfico é digitado à mão |

Tratar os três como intercambiáveis é o caminho mais rápido para ler errado o manuscrito: quem
supõe que a Figura 3 foi desenhada lerá um plano gerado como um fluxo projetado.

## 2. Figuras do manuscrito

| Manuscrito | Arquivo | Tipo | Origem dos dados | Regenerada por |
| --- | --- | --- | --- | --- |
| Figura 1 — arcabouço conceitual do GEI | `figures/manuscript/figure1_gei_framework.pdf/.svg/.png` | diagrama | não é orientada a dados | `figures/manuscript/src/gei_figures.py` |
| Figura 2 — arquitetura do EpidBot | `figures/manuscript/figure2_epidbot_architecture.pdf/.svg/.png` | diagrama | não é orientada a dados | mesmo script |
| Figura 3 — plano analítico de seis tarefas | `figures/manuscript/figure3/` — **imagem ainda não depositada** | captura de tela | uma sessão real | nada: não pode ser regenerada |
| Figura 4 — objetivos primários (186) | `section_04_deployment_and_use/figures/fig4_4_analytical_objectives.*` | gráfico | `03_epidemiological_requests/derived/objectives.csv` | `scripts/make_section4_figures.py` |
| Figura 5 — prevalência de capacidades e profundidade de composição (141), painéis (a) e (b) | `…/figures/fig4_1_capability_composition.*` | gráfico | `derived/capability_prevalence.csv`, `derived/composition_depth.csv` | idem |
| Figura 6 — coocorrência das cinco áreas | `…/figures/fig4_2_capability_cooccurrence.*` | gráfico | `derived/cooccurrence.csv` | idem |
| Figura 7 — capacidades nos cinco contextos | `…/figures/fig4_3_capability_by_context.*` | gráfico | `derived/context_profile.csv` | idem |

Cada gráfico é publicado como PNG 300 dpi e PDF vetorial com conteúdo idêntico.

## 3. Gráficos complementares (não estão no manuscrito)

| Arquivo | O que mostra | Por que é mantido |
| --- | --- | --- |
| `…/figures/fig4_5_activity_rhythm_and_groups.*` | ritmo semanal e atividade por grupo de trabalho | sustenta duas afirmações; nenhuma legenda do texto principal corresponde a ele |
| `…/figures/fig4_6_observed_friction.*` | categorias de atrito observadas no corpus | figura suplementar presumida; sustenta as afirmações sobre atrito |

## 4. Alternativas e arte legada

| Onde | O que é | Situação |
| --- | --- | --- |
| `figures/manuscript/alternatives/fig_architecture_legacy.png` | a arquitetura de quatro camadas desenhada com Graphviz | **substituída** pela Figura 2; mantida porque documenta um desenho anterior. Não é a figura do preprint |
| `figures/audit/fig1`–`fig10` | dez figuras de um rascunho anterior | `legacy_figure … not_used` no inventário de materiais; mantidas para que as decisões continuem auditáveis |

Renders anteriores das Figuras 1 e 2 não são depositados: são renders do mesmo script único, e
a versão do script que produziu cada um não foi arquivada, de modo que a proveniência não
poderia ser declarada.

## 5. Tabelas

| Grupo | Arquivos | O que são |
| --- | --- | --- |
| Tabelas LaTeX da Seção 4 | `section_04_deployment_and_use/tables/t4_1` … `t4_12` | prontas para colar no manuscrito; regeneradas por `reproduce_section4.py` |
| Tabelas LaTeX suplementares | `supplementary/table_s1_usage_by_group.tex`, `table_s2_snapshots.tex`, `table_s3_weekday.tex` | Tabelas S1–S3; regeneradas por `analysis/build_usage_tables.py` |
| CSVs derivados | `section_04_deployment_and_use/*/derived/*.csv` | as 18 tabelas de onde sai cada número; **a fonte de verdade dos números** |
| Agregados publicados | `data/*.csv` | os agregados em nível de plataforma |

## 6. A regra que mantém as figuras honestas

`make_section4_figures.py` lê apenas CSVs produzidos ou verificados por
`reproduce_section4.py`, de modo que uma figura não pode discordar da tabela que ilustra, e
nenhum número é digitado no código de desenho. `analysis/check_group_copies.py` fecha o buraco
restante: as doze linhas de grupo existem em três arquivos, e ele as compara célula a célula.

## 7. Como regenerar

```bash
python section_04_deployment_and_use/scripts/reproduce_section4.py --repo-root .
python section_04_deployment_and_use/scripts/make_section4_figures.py --repo-root .
pip install -r figures/manuscript/src/requirements.txt
python figures/manuscript/src/gei_figures.py figures/manuscript
```

O primeiro imprime dez verificações que passam e três que falham por desenho. O último imprime
um relatório JSON por figura e termina com `TOTAL ISSUES: 0`.
