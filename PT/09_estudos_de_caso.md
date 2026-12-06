# 09. Os dois estudos de caso e os três níveis de evidência

Expande a **Seção 4.4** (*GEI in Real-World Settings*). A Seção 4.4 se apoia em dois casos
arquivados e em um inventário codificado. Este documento explica para que cada caso pode ser
citado, e para que não pode.

Versão em inglês: [`../EN/09_case_studies.md`](../EN/09_case_studies.md).

---

## 1. Os níveis de evidência

| Nível | Significado | Em que uma afirmação pode se apoiar |
| --- | --- | --- |
| **E1** | a cadeia completa está arquivada neste repositório: pedido, plano, dados recuperados, série derivada, código gerador, figura e uma passada de verificação independente | resultados **e** caminhos de execução |
| **E2** | a cadeia de artefatos está completa e é reexecutável, em repositório externo, mas não existe rastro da interação | resultados e reprodutibilidade, **nunca** caminhos de execução |
| **E3** | um arquétipo de pedido codificado do corpus, com proveniência e identificadores | demanda: que pedidos daquele tipo ocorreram |

Existe exatamente um caso E1, um caso E2 e treze arquétipos E3 em
[`../section_04_deployment_and_use/05_real_world_settings/EXAMPLE_INVENTORY.csv`](../section_04_deployment_and_use/05_real_world_settings/EXAMPLE_INVENTORY.csv).
A assimetria é deliberada e declarada: uma cadeia está completa aqui, uma está completa
alhures, e o resto é evidência de demanda.

## 2. Caso 1 — Ipiranga (PR), R<sub>t</sub> de dengue, 2025 (E1)

**O pedido.** *"Estimate the weekly effective reproduction number (Rt) for dengue in Ipiranga,
Paraná, Brazil, during 2025, and identify periods of sustained epidemic growth."*

**O que está arquivado**, em [`../case_studies/01_ipiranga_dengue_rt/`](../case_studies/01_ipiranga_dengue_rt/README.md):

| Elemento | Onde |
| --- | --- |
| A transcrição da interação (com redações) | `documentation/interaction_transcript.md` |
| Dois conjuntos InfoDengue com coberturas diferentes, com seus metadados RO-Crate | `artifacts/data/` |
| Séries semanais e quinzenais intermediárias | `artifacts/derived/` |
| O código Python recuperado do registro da figura final | `artifacts/code/` |
| A figura e o registro do gráfico | `artifacts/figures/` |
| Uma reimplementação portátil do estimador | `reproducibility/reproduce_rt.py` |
| A passada de verificação | `verification/` |

**O que a verificação encontrou.** Reexecutar o estimador arquivado sobre os dados arquivados
reproduziu os números relatados nas 52 semanas comparadas, com diferença absoluta máxima em
R<sub>t</sub> de 1,78 × 10⁻¹⁵ — arredondamento de ponto flutuante. Ela também **corrigiu uma
cifra narrativa** do rascunho anterior: "30/50 semanas" passou a **30/52**. Os artefatos
originais ficaram byte a byte idênticos; as correções vivem em uma árvore `verification/`
separada. Essa separação é o ponto: um arquivo que se edita em silêncio não é um arquivo.

**O que a verificação não fez.** Não recuperou o plano de tarefas, a sequência cronológica de
chamadas de ferramenta nem a saída numérica original da execução. Esses elementos não puderam
ser recuperados, e o repositório diz isso em vez de reconstruí-los. Também não estabeleceu que
a análise de sensibilidade da verificação tenha sido feita durante a investigação original —
ela foi feita depois, e o manuscrito também diz isso.

**Uma ressalva que vale repetir.** Sob observações esparsas, as estimativas de R<sub>t</sub>
são sensíveis à prior, e em janelas de zero casos se aproximam da média da prior conforme a
infectividade residual declina. Reprodutibilidade computacional não é validade
epidemiológica; as saídas de sensibilidade estão em
`verification/outputs/sensitivity_*.csv`.

**Não generalize a partir de n = 1.** O caso demonstra como é uma investigação GEI concluída e
o que seus artefatos sustentam. Não é evidência de que investigações em geral se concluam
assim.

## 3. Caso 2 — Missing Years / Joinville (E2)

**O que é.** Mortalidade prematura por câncer de mama (C50) e de colo do útero (C53) entre
mulheres de Joinville (SC), 2020–2024, analisada com registros do Sistema de Informação sobre
Mortalidade (SIM) e população do IBGE, arquivada em repositório próprio:
**https://github.com/joyfigueiro/missing-years-joinville**

| Afirmação como usada no manuscrito | Arquivo naquele repositório |
| --- | --- |
| 434 óbitos (342 mama + 92 colo); 70,5% antes dos 70 anos | `results/premature_mortality_ypll.csv` |
| 5.431 anos potenciais de vida perdidos antes dos 70 anos | idem |
| Taxas padronizadas por idade 17,29 (Joinville) e 4,75 por 100 mil mulheres, padrão OMS 2000 | `results/rates_pooled_2020_2024.csv` |
| Razão de taxas 1,25 (1,13–1,39) contra o Brasil; RR de colo 0,90 (0,73–1,11) | `results/rate_ratio_tests.csv` |
| SMR 1,26 (1,13–1,40) | `results/smr_indirect_standardisation.csv` |
| Nenhuma tendência detectável de mama em Joinville; SC e Brasil sobem | `results/trend_tests.csv` |

**Por que E2.** Dados, código, resultados, figuras e registros de verificação estão arquivados
e são reexecutáveis; o rastro da interação não está. Por isso é citado para resultados e
reprodutibilidade, nunca para como a investigação foi executada.

**Três ressalvas que já estão naquele repositório.** 5.431 é o YPLL-70 exato por registro, e
os 5.453 do adendo de idade de referência são uma re-derivação por faixa etária (+0,41%), uma
validação e não uma substituição. O déficit de colo não alcança significância e não é evidência
de bom rastreamento. Taxas por raça não foram calculadas, porque nenhum denominador foi
recuperado.

## 4. Geografia não é afiliação

A distinção que este repositório agora mantém, nos dois estudos de caso:

| Documentado | Não documentado |
| --- | --- |
| **Onde** a análise se dava: o município de Ipiranga (IBGE 4110508); o município de Joinville (SC) | **quem** pediu: nenhuma afiliação institucional da conta solicitante está registrada em nenhum dos dois arquivos |
| Os profissionais de saúde pública que relataram o uso em Joinville, como o manuscrito os descreve | a instituição em que trabalham — o manuscrito não a nomeia, e este repositório também não |

Uma revisão anterior de `EXAMPLE_INVENTORY.csv` descrevia o caso de Ipiranga como *"Municipal
health department (Ipiranga, PR)"*. Isso atribuía um contexto institucional que o arquivo não
contém. Foi corrigido, e o mesmo tratamento foi aplicado à entrada de Joinville. Ver achado
**F10** em [`AUDITORIA.md`](AUDITORIA.md).

A razão de isso importar além da escrituração: o manuscrito também declara que estatísticas de
uso não são atribuídas a instituições nem a localizações geográficas. Um inventário que nomeia
instituição para um caso contradiz essa declaração, por menor que o caso seja.

## 5. Os quinze arquétipos (E3)

`EXAMPLE_INVENTORY.csv` lista quinze arquétipos de pedido com, para cada um: o contexto
codificado, o objetivo analítico, os códigos de capacidade, o nível de evidência, os
identificadores de origem (`pid`), se o texto pode ser citado literalmente e uma classificação
de risco de divulgação. Leia como mapa da evidência de demanda, não como conjunto de estudos de
caso. Duas entradas exigem cuidado:

- **EX-13** (pergunta clínica individual, fora de escopo) tem risco *alto* e está marcada
  **nunca citar, em nenhuma forma**. Existe apenas como evidência de que a fronteira de escopo
  é testada.
- **EX-04** (apoio ao manuscrito e ao pipeline) é a circularidade que a Seção 4.2 divulga:
  parte da categoria `RES` é a produção do próprio manuscrito que a relata.
