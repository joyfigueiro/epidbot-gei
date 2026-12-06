# Auditoria do repositório contra o manuscrito final

**Manuscrito de referência:** *Generalized Epidemic Intelligence: A Framework for AI-Assisted
Epidemiological Investigation* — Figueiró Braga, Codeço Coelho, Laiate (`v2`, dezembro de 2026).
O manuscrito final é a única autoridade usada aqui. Versões anteriores são tratadas como
superadas, não como evidência.

Versão em inglês: [`../EN/AUDIT.md`](../EN/AUDIT.md).

Esta auditoria registra o que foi verificado, o que foi corrigido e o que permanece aberto.
Nada foi inventado para preencher lacuna: onde faltou evidência, a lacuna está declarada.

---

## 1. O que foi checado, e como

| Checagem | Método | Escopo |
| --- | --- | --- |
| Inventário | Varredura recursiva completa, censo de tamanho e tipo | 195 arquivos, 5,4 MB |
| Reconciliação numérica | Cada quantidade da Seção 4 confrontada com a tabela derivada que a produz | mais de 40 números |
| Deslocamento de versão | Cada referência de seção do repositório comparada com a estrutura real do PDF final | 131 referências, 134 arquivos de texto |
| Links internos | Destinos de link Markdown resolvidos contra o sistema de arquivos | 60 links, 44 documentos |
| Dados pessoais | 51 padrões de handle + regex de e-mail, mais leitura manual de todo arquivo com texto | todos os arquivos de texto |
| Consistência entre arquivos | Tabelas duplicadas comparadas célula a célula | 2 cópias paralelas de 12 linhas de grupo |
| Metadados | `CITATION.cff` e `.zenodo.json` comparados com o bloco de autoria do manuscrito | 3 autores |
| Inventário de figuras | Manifesto reconciliado com os arquivos presentes e com a lista de figuras do manuscrito | 7 figuras |

## 2. Verificado e correto — sem alteração

Toda a Seção 4 reconcilia com as tabelas derivadas do repositório. Cada linha cita o
arquivo que produz o número.

| Afirmação no manuscrito | Valor | Origem no repositório | ✓ |
| --- | --- | --- | --- |
| Contas registradas / ativas | 286 / 237 | `platform_totals.csv` | ✓ |
| Sessões, mensagens, perguntas | 667 / 6.967 / 995 | `platform_totals.csv` | ✓ |
| Janela de observação | 227 dias decorridos | `platform_totals.csv` (28 mar – 10 nov 2026) | ✓ |
| Mensagens por sessão | 10,45 | 6.967 / 667 = 10,445 | ✓ |
| Concentração no top-10 | 4,2% das contas, 39,9% das mensagens | `concentration.csv` (2.779 / 6.967) | ✓ |
| Corpus codificado | 186 → 36 (19,4%) só-plataforma, 9 (4,8%) fora de escopo, 141 (75,8%) elegíveis | `sample_funnel.csv` | ✓ |
| Distribuição de objetivos | 56 / 52 / 21 / 14 / 14 / 9 / 7 / 7 / 4 / 2 (soma 186) | `objectives.csv` | ✓ |
| Prevalência de capacidades | V 59 (41,8), I 57 (40,4), A 49 (34,8), K 38 (27,0), M 24 (17,0) | `capability_prevalence.csv` | ✓ |
| Profundidade de composição | 82 / 36 / 19 / 4 em uma / duas / três / quatro; média 1,61 | `composition_depth.csv` | ✓ |
| Co-ocorrência | A–V 26, I–A 21, I–V 14; tríplice I+A+V 12; M–K 11 de 24; M–A 10 | `cooccurrence.csv`, `top_combinations.csv` | ✓ |
| Contextos | 33 / 37 / 29 / 17 / 25 (soma 141); multi-área 35,3%–45,9% | `context_profile.csv` | ✓ |
| Verificação de Ipiranga | 52 semanas comparadas, máx &#124;ΔR<sub>t</sub>&#124; = 1,78 × 10<sup>-15</sup> | `diagnostics_comparison.txt` (1,776e-15) | ✓ |

**Dados pessoais: limpos.** Nenhum handle das contas dos relatórios administrativos aparece
em qualquer arquivo. O corpus de prompts (`data/audit/EXPORT_prompts_anonymised.csv`) tem 186
linhas e nove colunas de código — `pid, scope, caps, objective, deictic, nsources,
crossdomain, n_gei` — e nenhum texto de prompt. Os doze prompts verbatim publicados
(`discovery_questions.csv`) são todos perguntas de descoberta de catálogo, sem conteúdo
pessoal; as perguntas clinicamente sensíveis do corpus foram parafraseadas em
`question_taxonomy.csv`. Os workspaces aparecem apenas como `G01`–`G12`. Os únicos dados
pessoais no repositório são os dos próprios autores, que ali devem estar.

## 3. Achados

### F1 — O repositório inteiro estava indexado a uma estrutura superada *(corrigido)*

O manuscrito final não tem seção autônoma de trabalhos relacionados: a estrutura é Introdução
(1), GEI (2), Implementação (3), GEI na Prática (4), Discussão (5). O repositório foi
construído contra um rascunho em que *Related work* era a Seção 2, o que empurrava cada seção
posterior em uma unidade. Consequências encontradas:

| No repositório (antes) | Posição real no manuscrito final |
| --- | --- |
| `docs/en/01_architecture.md` → "Section 4.1" | 3.1 |
| `02_request_to_plan` → "4.2" | 3.2 |
| `03_orchestration` → "4.3" | 3.3 |
| `04_traceability` → "4.4" | 3.4 |
| `06_ethics` → "Sections 4.4 **and 6**" | 3.4 e 5 — não existe Seção 6 |
| `section_05_deployment_and_use/` → "Section 5" | 4 |

**Corrigido.** 131 referências de seção em 36 arquivos de texto agora apontam para a
numeração final, e 31 arquivos e pastas foram renomeados: `section_05_deployment_and_use` →
`section_04_…`, `SECTION_5_*` → `SECTION_4_*`, `SECTION5_METHODS.md` →
`SECTION4_METHODS.md`, `t5_*` → `t4_*` (12 tabelas LaTeX), `fig5_*` → `fig4_*` (12 arquivos
de figura), `make_section5_figures.py` → `make_section4_figures.py`, `reproduce_section5.py`
→ `reproduce_section4.py`.

A reescrita foi feita em passada única, com callback que subtrai um de todo número ≥ 3, nunca
como cadeia de substituições, e excluiu de propósito os valores que **não** são números de
seção: células de percentual (`5.1` em `top_combinations.csv`), um valor de mensagens por
sessão (`5.1` em `supplementary/table_s1_usage_by_group.tex`), tamanhos de fonte (`5.6`–`5.9`
pt em `gei_figures.py`) e a média da prior de R<sub>t</sub> (`5.0`). Esses valores foram
reconferidos após a reescrita e estão inalterados.

### F2 — Afiliação errada de uma autora *(corrigido)*

`CITATION.cff` e `.zenodo.json` situavam Beatriz Laiate no *Institute of Science and
Technology, Federal University of São Paulo (UNIFESP), São José dos Campos*. O manuscrito a
situa no *Institute of Mathematics, Statistics and Scientific Computing, University of Campinas
(UNICAMP), Campinas*. Os dois arquivos de metadados foram corrigidos. A segunda afiliação de
Braga e Coelho (Kwar-AI Tecnologia em Saúde Pública Ltda.) faltava em ambos e foi acrescentada.

### F3 — Um erro de arredondamento, em uma de duas cópias da mesma tabela *(corrigido)*

`messages_per_user` do grupo G08 estava `4.5` em `data/audit/S1_group_characteristics.csv` e
`4.4` em `section_04_…/derived/group_activity.csv`. 329 / 74 = 4,4459, portanto `4.4` está
correto; a cópia da auditoria estava errada e foi corrigida. A causa é estrutural: doze linhas
de grupo são mantidas em duas cópias paralelas, e é daí que a divergência nasce. Ver **O1**.

### F4 — A promessa bilíngue não era cumprida *(corrigido na estrutura, aberto no conteúdo)*

O `README.md` da raiz afirmava que *todo* documento existia nos dois idiomas. Na prática, todo
o pacote da Seção 4 — os cinco READMEs de subseção, o guia de codificação, cinco documentos de
metodologia e o guia de redação, cerca de doze documentos — existia apenas em inglês.

**Corrigido na estrutura:** a documentação agora vive em duas pastas principais, [`EN/`](README.md)
e [`PT/`](README.md), com nomes de arquivo idênticos (`01_architecture.md` ↔
`01_arquitetura.md`, …). `docs/` passou a ser um redirecionamento. **Aberto no conteúdo:** o
pacote da Seção 4 continua apenas em inglês, e as duas páginas de índice agora dizem isso numa
tabela explícita de situação da tradução, em vez de afirmar o contrário.

### F5 — Identificadores de claim mantêm a numeração antiga *(documentado, decisão pendente)*

Os IDs de claim na matriz de evidências e no inventário de material usam o namespace `C5.*`
(142 ocorrências), e a figura 1 declara apoiar `C3.*`, isto é, o número de seção **antigo**.
Renumerar um namespace de claims não é operação mecânica — quebraria o histórico
`previous_claim_id` que a matriz já mantém — então ficou intocado. O mapeamento é um para um:
`C3 → §2`, `C4 → §3`, `C5 → §4`. **Decisão das autoras:** ou renumerar e aceitar o atrito, ou
acrescentar uma linha em `SECTION_4_EVIDENCE_MATRIX.csv` declarando o namespace legado.
Recomendo a segunda.

### F6 — A Figura 3 não existe no repositório *(aberto)*

O manuscrito tem sete figuras. As Figuras 1 e 2 saem em PDF/SVG/PNG de um único gerador; as
Figuras 4–7 correspondem ao conjunto da Seção 4. **A Figura 3 — a captura de tela do plano de
seis tarefas — não está no repositório, em nenhum formato.** É uma imagem capturada da
interface, portanto não pode ser regenerada a partir de código. Precisa ser depositada, ou o
manuscrito precisa de uma nota de que é captura de tela não coberta pelo material suplementar.

### F7 — O periódico alvo é afirmado no repositório e ausente no manuscrito *(precisa confirmação)*

`README.md`, `README.pt-BR.md`, `figures/manuscript/README.md` e `figures/manuscript/LEIAME.md`
afirmam *Nature Machine Intelligence*. O PDF do manuscrito não nomeia periódico. Confirme
antes de publicar o preprint, já que quatro arquivos precisariam de edição.

### F8 — "Doze grupos de workspace" *(redação menor)*

A tabela de grupos tem de fato doze linhas, mas uma delas é um balde de não agrupados, não um
workspace nomeado. "Em doze grupos, onze dos quais são workspaces nomeados" seria exato.

### F9 — Um grupo pequeno está rotulado como `internal_test` *(precisa confirmação)*

`G11` tem uma conta, dez mensagens, zero perguntas, e está rotulado `internal_test`. O
relatório administrativo lista esse grupo com nome próprio, e nada no repositório estabelece
que seja interno. Se for usuário externo, o rótulo do grupo e qualquer agregação de contexto
que o inclua estão errados.

### F10 — O exemplo de Ipiranga é atribuído de forma mais específica do que o manuscrito faz *(precisa confirmação)*

`EXAMPLE_INVENTORY.csv` descreve EX-01 como *"Municipal health department (Ipiranga, PR)"*. O
manuscrito descreve a investigação de Ipiranga como um pedido rastreado e nunca declara
contexto de implantação; afirma também que estatísticas de uso não são atribuídas a locais
geográficos. Ou o inventário suaviza o rótulo, ou o manuscrito declara o contexto. As duas
coisas não podem valer juntas.

### F11 — Um arquivo de metadados exagera o que a evidência é *(redação)*

O `.zenodo.json` descreve o material como *"aggregate usage evidence for the evaluation
reported in the manuscript"*. O manuscrito é explícito que sua análise *"does not constitute a
controlled evaluation of analytical performance, effectiveness, or institutional impact"*.
Recomendo "for the observational analysis reported in the manuscript".

### F12 — A redundância aparente de figuras é intencional *(sem ação)*

`figures/audit/fig1`–`fig10` parecem duplicar o conjunto da Seção 4 à primeira vista. Estão
declaradas `legacy_figure … from the earlier draft, not_used` no inventário de material. Sem
ação; o inventário já carrega a proveniência.

### F13 — Um documento estava sem seu mapeamento de seção *(corrigido)*

`05_data_sources.md` / `05_fontes_de_dados.md` era o único documento narrativo que não dizia
qual seção ele expande, embora o README da raiz o mapeasse. Acrescentado nos dois idiomas.

## 4. Itens abertos, em ordem de prioridade

| # | Item | Tipo | Bloqueia? |
| --- | --- | --- | --- |
| F6 | Artefato da Figura 3 ausente | evidência faltante | sim, para a completude do suplemento |
| F7 | Periódico alvo afirmado em quatro arquivos | decisão das autoras | sim, antes de publicar |
| F9 | `G11` rotulado `internal_test` | confirmação das autoras | pode alterar uma agregação de contexto |
| F10 | Contexto de implantação de Ipiranga afirmado no inventário | decisão das autoras | consistência ética |
| F4 | Pacote da Seção 4 ainda só em inglês | trabalho, não ambiguidade | não |
| F5 | Namespace de claim `C5.*` | decisão das autoras | não |
| O1 | Doze linhas de grupo mantidas em duas cópias | estrutural | não, mas produziu F3 |
| F8 | Redação "doze grupos de workspace" | menor | não |
| F11 | Redação "evaluation" no `.zenodo.json` | menor | não |

## 5. O que esta auditoria não fez

Não reexecutou o estudo de caso. As saídas de verificação de Ipiranga já presentes no
repositório foram lidas e confrontadas com o resultado declarado no manuscrito (1,78 × 10⁻¹⁵
em 52 semanas); os estimadores não foram rodados de novo. Não verificou os números de Joinville
(434 óbitos, 70,5%, 5.431 YPLL, razão de taxas 1,25) contra os dados de origem, porque eles
vivem em um repositório separado (`missing-years-joinville`) e estão fora deste. Não avaliou a
correção científica das afirmações do manuscrito, apenas a rastreabilidade do repositório até
elas.
