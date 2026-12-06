# 07. O que a Seção 4 relata, número por número

Expande a **Seção 4** (*Generalized Epidemic Intelligence in Practice*). Este documento
reproduz cada quantidade que aparece na seção, diz qual arquivo a produz e diz o que a
quantidade **não** significa. É o documento a ler antes de citar qualquer número do
manuscrito.

Versão em inglês: [`../EN/07_results_section4.md`](../EN/07_results_section4.md).

> Todo valor abaixo vem de um CSV deste repositório. Se algum valor aqui divergir do
> manuscrito, o manuscrito está certo e esta página tem um erro — rode
> [`12_reproducao.md`](12_reproducao.md) e veja qual arquivo discorda.

---

## 1. A plataforma, como observada (Seção 4.1)

| Quantidade | Valor | Origem | O que não é |
| --- | --- | --- | --- |
| Contas registradas | 286 | `derived/platform_totals.csv` | não é contagem de pessoas: uma pessoa pode ter mais de uma conta |
| Contas verificadas | 223 | `derived/platform_totals.csv` | **não** é subconjunto das ativas (237 > 223); nunca apresentar as três como funil |
| Contas ativas | 237 | `derived/platform_totals.csv` | *ativa* = ao menos uma interação na janela |
| Sessões | 667 | `derived/platform_totals.csv` | sessão é conversa, não tarefa |
| Mensagens | 6.967 | `derived/platform_totals.csv` | turnos de usuário e de assistente juntos |
| Perguntas de usuário | 995 | `derived/platform_totals.csv` | contadas pela plataforma, não recontadas pelas autoras |
| Janela de observação | 28 mar – 10 nov 2026 | `derived/platform_totals.csv` | 227 dias corridos, 228 dias de calendário incluindo os extremos; o manuscrito declara um, nunca os dois na mesma frase |
| Mensagens por sessão | 10,45 | 6.967 / 667 = 10,445 | média de uma distribuição de cauda longa |
| Mensagens por conta ativa | 29,4 | `derived/platform_totals.csv` | — |
| Perguntas por conta ativa | 4,2 | `derived/platform_totals.csv` | — |
| Mensagens por pergunta | 7,0 | `derived/platform_totals.csv` | — |

### Concentração

| Extração | Mensagens do top-10 | Participação nas mensagens | Participação nas contas | Origem |
| --- | --- | --- | --- | --- |
| 2026-10-27 | 2.665 de 6.688 | 39,8% | 4,3% | `derived/concentration.csv` |
| 2026-11-10 | 2.779 de 6.967 | 39,9% | 4,2% | `derived/concentration.csv` |

O manuscrito relata a segunda extração. A primeira está ali para mostrar que a concentração
é estável entre duas extrações com duas semanas de diferença — um único retrato não
estabeleceria isso.

### Ritmo de uso

| Dia | Mensagens | Participação | Origem |
| --- | --- | --- | --- |
| Seg | 1.238 | 17,8% | `derived/weekday_rhythm.csv` |
| Ter | 1.454 | 20,9% | idem |
| Qua | 1.136 | 16,3% | idem |
| Qui | 1.146 | 16,4% | idem |
| Sex | 1.010 | 14,5% | idem |
| Sáb | 573 | 8,2% | idem |
| Dom | 410 | 5,9% | idem |

O fim de semana soma 983 mensagens, 14,1% do total. O manuscrito não relata o ritmo semanal;
é evidência complementar (ver [`11_analises_complementares.md`](11_analises_complementares.md)).

### As doze linhas de grupo

`data/usage_by_group.csv` — doze linhas, cada uma um grupo de trabalho sob código
pseudônimo. **Elas não somam os totais da plataforma e não devem ser somadas**: uma conta pode
pertencer a mais de um grupo, e as doze linhas totalizam 906 sessões e 10.937 mensagens contra
totais de plataforma de 667 e 6.967. Contas ativas são apresentadas em faixas, e taxas por
conta são omitidas para grupos com menos de seis contas. Uma linha (`G11`) carrega rótulo não
resolvido; ver
[`../section_04_deployment_and_use/methodology/G11_CLASSIFICATION_INCERTEZA.md`](../section_04_deployment_and_use/methodology/G11_CLASSIFICATION_INCERTEZA.md).

## 2. O corpus codificado (Seção 4.2)

Os números abaixo vêm de 186 pedidos codificados individualmente, não das 995 perguntas e não
das 6.967 mensagens. Essa distinção é a fonte mais comum de confusão nesta seção.

| Etapa | Pedidos | Participação do codificado | Origem |
| --- | --- | --- | --- |
| Corpus codificado | 186 | 100% | `03_epidemiological_requests/derived/sample_funnel.csv` |
| Só plataforma (capacidade `S`, sem código GEI) | 36 | 19,4% | idem |
| Fora de escopo (`OOS`) | 9 | 4,8% | idem |
| **Elegíveis para GEI** | **141** | **75,8%** | idem |

**Como a elegibilidade é calculada.** Um pedido é elegível quando não é `objective == "OOS"`
nem `caps == "S"`. Três pedidos carregam códigos GEI **e** `OOS`; eles saem pelo objetivo,
não por ausência de capacidades. A regra reproduz exatamente as marginais publicadas.

### Objetivo primário — os 186 pedidos

| Objetivo | Glosa | Pedidos | Participação |
| --- | --- | --- | --- |
| `RES` | Apoio à pesquisa e à redação | 56 | 30,1% |
| `META` | Pergunta sobre a plataforma | 52 | 28,0% |
| `DESC` | Epidemiologia descritiva | 21 | 11,3% |
| `TRAN` | Transformação de dados / reescala de parâmetros | 14 | 7,5% |
| `SURV` | Monitoramento de vigilância | 14 | 7,5% |
| `OOS` | Fora de escopo | 9 | 4,8% |
| `RISK` | Avaliação de risco | 7 | 3,8% |
| `PLAN` | Planejamento analítico | 7 | 3,8% |
| `FORE` | Previsão | 4 | 2,2% |
| `COMP` | Comparação entre unidades | 2 | 1,1% |

Origem: `03_epidemiological_requests/derived/objectives.csv` (soma 186). Cada pedido recebe
**um** objetivo; as participações somam 100% e podem ser plotadas como pizza.

Atenção ao denominador: esta distribuição é sobre **186**, não 141, porque inclui os pedidos
só-plataforma e os fora de escopo. O manuscrito declara isso, e é por isso que a Figura 4 e as
figuras de capacidade têm denominadores diferentes.

## 3. Composição de capacidades (Seção 4.3)

As capacidades são as cinco áreas funcionais do GEI — `I` integração de fontes heterogêneas,
`K` acesso a conhecimento científico, `A` análise epidemiológica, `M` modelagem matemática,
`V` visualização e relato. Um pedido pode carregar **vários** códigos, então essas
participações não somam 100%.

### Prevalência entre os 141 pedidos elegíveis

| Capacidade | Pedidos | Participação | Origem |
| --- | --- | --- | --- |
| `V` Visualização e relato | 59 | 41,8% | `04_gei_capability_composition/derived/capability_prevalence.csv` |
| `I` Integração de fontes | 57 | 40,4% | idem |
| `A` Análise epidemiológica | 49 | 34,8% | idem |
| `K` Acesso a conhecimento científico | 38 | 27,0% | idem |
| `M` Modelagem matemática | 24 | 17,0% | idem |

### Quantas áreas por pedido

| Áreas | Pedidos | Participação | Acumulado |
| --- | --- | --- | --- |
| 1 | 82 | 58,2% | 58,2% |
| 2 | 36 | 25,5% | 83,7% |
| 3 | 19 | 13,5% | 97,2% |
| 4 | 4 | 2,8% | 100,0% |

Origem: `derived/composition_depth.csv`. Média de 1,61 áreas por pedido elegível. **41,8% dos
pedidos elegíveis combinam duas ou mais áreas** (59 de 141) — o número único em que a
Discussão se apoia.

### Coocorrência

|  | `I` | `K` | `A` | `M` | `V` |
| --- | --- | --- | --- | --- | --- |
| `I` | **57** | 2 | 21 | 3 | 14 |
| `K` | 2 | **38** | 10 | 11 | 11 |
| `A` | 21 | 10 | **49** | 10 | 26 |
| `M` | 3 | 11 | 10 | **24** | 9 |
| `V` | 14 | 11 | 26 | 9 | **59** |

Origem: `derived/cooccurrence.csv`. A diagonal é o número de pedidos que carregam aquela área.
Fora da diagonal, o número é o de pedidos que carregam o par, **incluindo** pedidos que
carregam também uma terceira área — portanto não é "apenas pares". O par mais frequente é
`A`+`V` (26), depois `I`+`A` (21) e `I`+`V` (14); `M`+`K` ocorre em 11 dos 24 pedidos de
modelagem.

## 4. Nos cinco contextos (Seção 4.3, Figura 7)

| Contexto | Pedidos codificados | Elegíveis | Média de áreas (elegíveis) | Participação multiárea (elegíveis) |
| --- | --- | --- | --- | --- |
| Equipe interna | 43 | 33 | 1,55 | 36,4% |
| Externo — governo | 45 | 37 | 1,68 | 45,9% |
| Externo — academia | 41 | 29 | 1,59 | 44,8% |
| Externo — internacional | 19 | 17 | 1,47 | 35,3% |
| Externo — espontâneo | 38 | 25 | 1,72 | 44,0% |

Origem: `derived/context_profile.csv`. Os cinco elegíveis somam 141. **Contextos são rótulos
codificados, não instituições verificadas** — o manuscrito diz isso e este repositório não
nomeia instituições.

Dois padrões que vale conhecer: `I` domina nos contextos internacional (58,8%) e espontâneo
(80,0%), ou seja, quem está fora do projeto pergunta primeiro *quais dados existem*; `V` e `A`
dominam no contexto de governo (54,1% e 45,9%).

## 5. Atrito no registro (Seção 4.4)

| Categoria de atrito | Pedidos | Participação em 186 | Grupos | Origem |
| --- | --- | --- | --- | --- |
| Desconfiança de proveniência / alucinação | 9 | 4,8% | 4 | `05_real_world_settings/derived/failure_modes.csv` |
| Persistência de relatório / artefato | 6 | 3,2% | 3 | idem |
| Artefato não entregue ou não encontrado | 4 | 2,2% | 3 | idem |
| Travado / lento / gargalo | 4 | 2,2% | 4 | idem |
| Dúvida de cobertura de dados | 4 | 2,2% | 4 | idem |
| Incompatibilidade de entrada / formato | 3 | 1,6% | 3 | idem |
| Nova tentativa após execução falha | 1 | 0,5% | 1 | idem |

Estas são **percepções registradas nos pedidos**, não taxas de falha medidas. Quem pergunta
"isso é uma alucinação?" levantou uma dúvida; o repositório consegue contar a dúvida e não
consegue contar alucinações.

## 6. O que a Seção 4 não relata

- Nenhuma medida de acurácia, efetividade ou impacto institucional.
- Nenhuma decomposição por usuário, instituição ou município (omitida por desenho).
- Nenhum desfecho de sessão: o log registra turnos, não se a análise foi concluída.
- Nenhuma contagem de chamadas de ferramenta. Um rascunho anterior citou **10.863 chamadas de
  ferramenta em 36 categorias**; esse registro não existe neste repositório, e o número está
  marcado como `UNSUPPORTED` em `SECTION_4_EVIDENCE_MATRIX.csv`. Não reinstalar.
