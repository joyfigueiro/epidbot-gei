# Auditoria do repositório contra o manuscrito final

**Manuscrito de referência:** *Generalized Epidemic Intelligence: A Framework for
AI-Assisted Epidemiological Investigation* — Figueiró Braga, Codeço Coelho, Laiate.
**Segunda versão do preprint (medRxiv)**, dezembro de 2026. O manuscrito final é a única
autoridade usada aqui; versões anteriores são tratadas como superadas, não como evidência.

Versão em inglês: [`../EN/AUDIT.md`](../EN/AUDIT.md).

**Esta é a revisão 2 da auditoria.** A revisão 1 alinhou o repositório à numeração final de
seções e reorganizou a documentação em `EN/` e `PT/`. A revisão 2 registra cinco correções
adicionais — uma delas corrige a própria revisão 1 (**F14**) — e fecha os itens que ficaram
abertos: o inventário de figuras (**F6**), a afirmação de periódico (**F7**), o rótulo de
`G11` (**F9**), a atribuição de Ipiranga (**F10**), a redação sobre proteção de dados
(**F15**), o namespace de claims (**F5**) e o conteúdo bilíngue (**F4**).

Nada no repositório foi inventado para preencher lacuna: onde faltava evidência, a lacuna
está declarada.

---

## 1. O que foi verificado, e como

| Verificação | Método | Escopo |
| --- | --- | --- |
| Inventário | Varredura recursiva completa, censo de tipo e tamanho | 206 arquivos, 5,5 MB, 56 documentos Markdown |
| Reconciliação numérica | Cada quantidade da Seção 4 conferida contra a tabela derivada que a produz | mais de 40 números |
| Desvio de versão | Cada referência a seção comparada com a estrutura real de seções do PDF final | 131 referências em 36 arquivos de texto (revisão 1); reconferidas na revisão 2 |
| Links internos | Alvos de links Markdown resolvidos contra o sistema de arquivos | 126 links em 56 documentos Markdown, 0 quebrados |
| Dados pessoais | 51 padrões de identificador de conta, regex de e-mail e varredura de credenciais, além de leitura manual de todo arquivo com texto | todos os arquivos de texto |
| Consistência entre arquivos | Três cópias das doze linhas de grupo comparadas célula a célula, e a comparação agora é um script | `analysis/check_group_copies.py` |
| Metadados | `CITATION.cff` e `.zenodo.json` comparados com o bloco de autoria do manuscrito | 3 autoras |
| Inventário de figuras | Manifesto reconciliado com os arquivos presentes e com a lista de figuras do manuscrito | 3 figuras do manuscrito + 1 alternativa |
| Reprodução | Os dois scripts da Seção 4 rodados de novo, saídas comparadas byte a byte com as tabelas versionadas | 30 arquivos derivados + LaTeX |

## 2. Verificado correto — sem alteração

Toda a Seção 4 reconcilia com as tabelas derivadas do repositório. Cada linha cita o
arquivo que produz o número.

| Afirmação no manuscrito | Valor | Origem no repositório | ✓ |
| --- | --- | --- | --- |
| Contas registradas / ativas | 286 / 237 | `platform_totals.csv` | ✓ |
| Sessões, mensagens, perguntas | 667 / 6.967 / 995 | `platform_totals.csv` | ✓ |
| Janela de observação | 227 dias corridos | `platform_totals.csv` (28 mar – 10 nov 2026) | ✓ |
| Mensagens por sessão | 10,45 | 6.967 / 667 = 10,445 | ✓ |
| Concentração no topo | 4,2% das contas, 39,9% das mensagens | `concentration.csv` (2.779 / 6.967) | ✓ |
| Corpus codificado | 186 → 36 (19,4%) só plataforma, 9 (4,8%) fora de escopo, 141 (75,8%) elegíveis | `sample_funnel.csv` | ✓ |
| Distribuição de objetivos | 56 / 52 / 21 / 14 / 14 / 9 / 7 / 7 / 4 / 2 (soma 186) | `objectives.csv` | ✓ |
| Prevalência de capacidades | V 59 (41,8), I 57 (40,4), A 49 (34,8), K 38 (27,0), M 24 (17,0) | `capability_prevalence.csv` | ✓ |
| Profundidade de composição | 82 / 36 / 19 / 4 com uma / duas / três / quatro; média 1,61 | `composition_depth.csv` | ✓ |
| Coocorrência | A–V 26, I–A 21, I–V 14; tripla I+A+V 12; M–K 11 de 24; M–A 10 | `cooccurrence.csv`, `top_combinations.csv` | ✓ |
| Contextos | 33 / 37 / 29 / 17 / 25 (soma 141); multiárea 35,3%–45,9% | `context_profile.csv` | ✓ |
| Verificação de Ipiranga | 52 semanas comparadas, máx &#124;ΔR<sub>t</sub>&#124; = 1,78 × 10<sup>-15</sup> | `diagnostics_comparison.txt` (1,776e-15) | ✓ |

**Rodar os scripts de novo reproduz os arquivos versionados exatamente.** Os dois scripts da
Seção 4 foram executados outra vez nesta revisão; as 18 tabelas derivadas e as 12 tabelas
LaTeX que eles escrevem voltaram byte a byte idênticas às versões versionadas (`md5`
comparado antes e depois). Dez verificações passam; as três que falham o fazem por desenho,
porque não existe no repositório extrato de chamadas de ferramenta, série temporal de
atividade nem geografia.

**Dados pessoais: limpo.** Nenhum identificador de conta dos relatórios administrativos
aparece em qualquer arquivo. O corpus de prompts (`data/audit/EXPORT_prompts_anonymised.csv`)
tem 186 linhas e nove colunas de código — `pid, scope, caps, objective, deictic, nsources,
crossdomain, n_gei` — e nenhum texto de prompt. Os doze prompts literais publicados
(`discovery_questions.csv`) são todos perguntas de descoberta de catálogo, sem conteúdo
pessoal; as perguntas clinicamente sensíveis do corpus foram parafraseadas em
`question_taxonomy.csv`. Os grupos aparecem apenas como `G01`–`G12`, e seus rótulos foram
substituídos por descritores de segmento (`external_government`, `internal_dev`, …) em vez
dos nomes institucionais usados nos relatórios administrativos. A varredura de credenciais
(`api_key|token|secret|password|bearer|authorization`, mais formatos de chave e blocos de
chave privada) retorna um acerto, no marcador de redação da transcrição, e nenhum valor
vivo. Os únicos dados pessoais no repositório são os das próprias autoras, que é onde devem
estar.

## 3. Achados

### F1 — O repositório inteiro estava indexado a uma estrutura superada *(corrigido na revisão 1)*

O manuscrito final não tem seção autônoma de trabalhos relacionados: ele vai Introdução (1),
GEI (2), Implementação (3), GEI em Prática (4), Discussão (5), Limitações (6). O repositório
foi construído contra um rascunho em que *Related work* era a Seção 2, o que empurrava todas
as seções seguintes em uma unidade. As consequências encontradas:

| No repositório (antes) | Posição real no manuscrito final |
| --- | --- |
| `docs/en/01_architecture.md` → "Section 4.1" | 3.1 |
| `02_request_to_plan` → "4.2" | 3.2 |
| `03_orchestration` → "4.3" | 3.3 |
| `04_traceability` → "4.4" | 3.4 |
| `06_ethics` → "Sections 4.4 **and 6**" | 3.4 e **6** — a Seção 6 é *Limitações*, ver F14 |
| `section_05_deployment_and_use/` → "Section 5" | 4 |

**Corrigido.** 131 referências a seções em 36 arquivos de texto agora apontam para a
numeração final, e 31 arquivos e pastas foram renomeados: `section_05_deployment_and_use` →
`section_04_…`, `SECTION_5_*` → `SECTION_4_*`, `SECTION5_METHODS.md` →
`SECTION4_METHODS.md`, `t5_*` → `t4_*` (12 tabelas LaTeX), `fig5_*` → `fig4_*` (12 arquivos
de figura), `make_section5_figures.py` → `make_section4_figures.py`,
`reproduce_section5.py` → `reproduce_section4.py`.

A reescrita foi feita em passada única com um callback que subtrai um de todo número ≥ 3,
nunca como cadeia de substituições, e excluiu de propósito os valores que *não* são números
de seção: células de percentual (`5.1` em `top_combinations.csv`), um valor de
mensagens-por-sessão (`5.1` em `supplementary/table_s1_usage_by_group.tex`), tamanhos de
fonte (`5.6`–`5.9` pt em `gei_figures.py`) e a média da prior de R<sub>t</sub> (`5.0`).
Esses foram reconferidos depois da reescrita e estão inalterados.

### F2 — Afiliação errada de uma autora *(corrigido na revisão 1)*

`CITATION.cff` e `.zenodo.json` situavam Beatriz Laiate no *Institute of Science and
Technology, Federal University of São Paulo (UNIFESP), São José dos Campos*. O manuscrito a
situa no *Institute of Mathematics, Statistics and Scientific Computing, University of
Campinas (UNICAMP), Campinas*. Os dois arquivos de metadados foram corrigidos. A segunda
afiliação de Braga e Coelho (Kwar-AI Tecnologia em Saúde Pública Ltda.) faltava nos dois e
foi acrescentada.

### F3 — Um erro de arredondamento, em uma de três cópias da mesma tabela *(corrigido na revisão 1)*

`messages_per_user` para o grupo G08 estava `4.5` em
`data/audit/S1_group_characteristics.csv` e `4.4` em
`section_04_…/derived/group_activity.csv`. 329 / 74 = 4,4459, logo `4.4` está certo; a cópia
de auditoria estava errada e foi corrigida. A causa raiz era estrutural: doze linhas de grupo
mantidas em três arquivos, sem nada que as comparasse. Ver **O1**, agora fechado.

### F4 — A promessa bilíngue não era cumprida *(estrutura corrigida na revisão 1, conteúdo na revisão 2)*

O `README.md` da raiz afirmava que *todo* documento existia nos dois idiomas. De fato, todo o
pacote da Seção 4 — cinco READMEs de subseção, o guia de codificação, cinco documentos de
métodos e o guia de redação — existia apenas em inglês.

**A revisão 1** substituiu a afirmação falsa por uma tabela explícita de situação da tradução
e moveu a documentação para `EN/` e `PT/`.

**A revisão 2** fecha a lacuna de conteúdo para o *leitor científico*: `EN/` e `PT/` passam a
ter os mesmos doze documentos narrativos, com nomes de arquivo espelhados, incluindo
documentos novos que tornam resultados, metodologia, estudos de caso, inventário de figuras e
tabelas e análises complementares legíveis nos dois idiomas. O que permanece apenas em inglês
é o *aparato técnico de trabalho* — o guia de redação, as matrizes de claims e as notas de
método por pasta — e isso está na tabela de tradução, não implícito.

### F5 — Os identificadores de claim mantêm a numeração antiga *(decidido na revisão 2)*

Os IDs usam o namespace `C3.*`, `C4.*` e `C5.*`, ou seja, os números de seção do *rascunho*,
enquanto a coluna `subsection` já traz a numeração atual. Renumerar quebraria a cadeia de
`previous_claim_id` da qual 35 das 46 linhas dependem.

**Decisão: manter os identificadores e documentar o namespace.** O mapeamento (`C3 → §2`,
`C4 → §3`, `C5 → §4`) está em [`NAMESPACE_DE_CLAIMS.md`](NAMESPACE_DE_CLAIMS.md), junto com o
vocabulário de status e a regra explícita de que reorganizações futuras atualizam
`subsection` e nunca o identificador. Nenhum identificador e nenhum `previous_claim_id` foi
alterado.

### F6 — A Figura 3 não está no repositório *(documentado na revisão 2; arquivo ainda ausente)*

O preprint tem três figuras. As Figuras 1 e 2 saem em PDF/SVG/PNG de um único gerador. **A
Figura 3 — a captura do plano analítico de seis tarefas — não está no repositório, em
nenhuma forma.** É uma captura da interface em operação, portanto não pode ser regenerada a
partir de código, e uma "reconstrução" redesenhada seria uma figura fabricada.

**O que a revisão 2 faz:** para de tratar as Figuras 1–3 como uma classe só.
`figures/manuscript/` agora separa `diagram_generated_by_code` (Figuras 1 e 2, com gerador
arquivado) de `screenshot_of_real_investigation` (Figura 3, não reproduzível).
`figures/manuscript/figure3/` guarda o registro de proveniência, os requisitos de depósito
(PNG sem perdas, resolução nativa, seis tarefas totalmente visíveis, identificadores de
interface cortados) e uma restrição explícita de legenda. O `MANIFEST.csv` traz uma linha
`FIG-3-PNG` cujo campo `present` diz **NO**.

**O que ela não faz:** não pode depositar o arquivo, porque o PDF foi fornecido como texto e
não como arquivo, e a imagem não pode ser derivada dele aqui. **Aberto — as autoras precisam
depositar a captura.**

### F7 — O periódico de destino era afirmado no repositório e ausente do manuscrito *(corrigido na revisão 2)*

`README.md`, `README.pt-BR.md`, `figures/manuscript/README.md` e
`figures/manuscript/LEIAME.md` afirmavam *Nature Machine Intelligence*. O PDF do manuscrito
não nomeia periódico.

**Corrigido.** Os quatro arquivos agora identificam o material como repositório complementar
da **segunda versão do preprint (medRxiv)** e declaram que nenhuma decisão de periódico é
registrada e nenhum identificador é afirmado antecipadamente: o DOI do medRxiv será
acrescentado ao README e ao `CITATION.cff` quando for atribuído. Nenhum DOI foi inventado.

### F8 — "Doze grupos de trabalho" *(redação menor)*

A tabela de grupos tem doze linhas, mas uma delas é um balde de não agrupados/abertos, e não
um grupo de trabalho nomeado. "Em doze grupos, onze deles grupos nomeados" seria exato. Não
alterado, porque a frase do manuscrito não está errada, apenas imprecisa.

### F9 — Um grupo pequeno está rotulado `internal_test` *(quantificado na revisão 2; classificação inalterada)*

`G11` tem uma conta, dez mensagens, **zero perguntas**, e está rotulado `internal_test`. Nada
no repositório estabelece que seja interno. Conforme instruído, a classificação **não** foi
alterada.

**O que a revisão 2 acrescenta** é o custo de errar, calculado a partir do arquivo:
[`../section_04_deployment_and_use/methodology/G11_CLASSIFICATION_INCERTEZA.md`](../section_04_deployment_and_use/methodology/G11_CLASSIFICATION_INCERTEZA.md).
O resultado central: `G11` registra **zero perguntas**, e toda a análise da Seção 4 é
construída a partir de *prompts* codificados individualmente, não de contagens de sessão. Uma
reclassificação, portanto, não pode mover nenhum número do manuscrito — nem 186, nem 141, nem
os tamanhos de contexto 33 / 37 / 29 / 17 / 25. No máximo muda duas afirmações descritivas
sobre segmentos: o segmento `internal_test` cairia de 2 grupos / 186 sessões / 3.116
mensagens para 1 / 185 / 3.106, e sua participação nas mensagens da plataforma de 44,73% para
44,58%.

### F10 — O exemplo de Ipiranga era atribuído com mais especificidade do que o manuscrito *(corrigido na revisão 2)*

`EXAMPLE_INVENTORY.csv` descrevia EX-01 como *"Municipal health department (Ipiranga, PR)"*.
O manuscrito descreve a investigação de Ipiranga como um pedido rastreado, nunca declara
contexto de implantação, e afirma separadamente que estatísticas de uso não são atribuídas a
localizações geográficas.

**Corrigido.** EX-01 agora diz: *"Geography: municipality of Ipiranga (PR), IBGE 4110508.
Requesting user: context not documented in the archive"*, e a nota explicita que Ipiranga é o
**objeto geográfico** da investigação e que nenhuma afiliação institucional da conta
solicitante está registrada, logo nenhuma é afirmada. O mesmo tratamento foi aplicado a EX-15,
cujo "municipal health secretariat" passou a "public health professionals who reported the
use, as described in the manuscript", e à narrativa de `05_real_world_settings/README.md`, que
agora segue o manuscrito e não nomeia instituição.

A distinção que o repositório passa a manter: *sobre onde era a análise* está documentado;
*quem a pediu* não está, e não é adivinhado.

### F11 — Um arquivo de metadados superdimensiona o que a evidência é *(redação)*

`.zenodo.json` descreve o material como *"aggregate usage evidence for the evaluation reported
in the manuscript"*. O manuscrito é explícito que sua análise *"does not constitute a
controlled evaluation of analytical performance, effectiveness, or institutional impact"*.
Recomenda-se "for the observational analysis reported in the manuscript". Não alterado nesta
revisão, porque é uma edição de metadados que pertence ao depósito no medRxiv.

### F12 — A aparente redundância de figuras é intencional *(sem ação)*

`figures/audit/fig1`–`fig10` duplicam o conjunto de figuras da Seção 4 à primeira vista. Estão
declaradas `legacy_figure … from the earlier draft, not_used` no inventário de materiais. Sem
ação; o inventário já carrega a proveniência.

### F13 — Um documento estava sem seu mapeamento de seção *(corrigido na revisão 1)*

`05_data_sources.md` / `05_fontes_de_dados.md` era o único documento narrativo que não dizia
qual seção expande, embora o README da raiz o mapeasse. Acrescentado nos dois idiomas.

### F14 — A auditoria anterior estava errada sobre a Seção 6 *(corrigido na revisão 2 — correção da própria auditoria)*

A revisão 1 registrou, na tabela de F1, que o documento `06_ethics` apontava para *"Sections
4.4 and 6"* e que o mapeamento correto seria *"3.4 and 5 — there is no Section 6"*. **Isso
foi um erro da auditoria.** A Seção 6 existe no PDF final e é *Limitações*. A revisão 1,
portanto, trocou uma referência parcialmente correta por uma errada, e propagou o erro para
`EN/README.md`, `PT/README.md`, os dois READMEs da raiz e os dois documentos de ética.

**Corrigido em todos os lugares:** o documento de ética e limitações expande as **Seções 3.4
e 6**. As tabelas de mapeamento em `README.md`, `README.pt-BR.md`, `EN/README.md` e
`PT/README.md` dizem isso, e `EN/06_ethics_and_limitations.md` e
`PT/06_etica_e_limitacoes.md` agora abrem declarando quais duas seções expandem e o que cada
uma contribui.

A lição fica registrada em vez de corrigida em silêncio: uma referência a seção pode estar
errada no sentido de *estreitar* tanto quanto no de alargar, e uma auditoria que "conserta"
uma referência precisa reconferi-la contra o PDF como qualquer outra mudança.

### F15 — As declarações de proteção de dados afirmavam uma conclusão jurídica *(corrigido na revisão 2)*

Cinco arquivos afirmavam que o material *é compatível com* a LGPD (Lei 13.709/2018) *porque*
não contém dado pessoal na definição do Artigo 5º, I, e um arquivo do estudo de caso afirmava
que *nem a LGPD nem o GDPR são implicados*. Essas são determinações jurídicas, e o repositório
não está em posição de fazê-las.

**Corrigido.** `README.md`, `README.pt-BR.md`, `EN/06_ethics_and_limitations.md`,
`PT/06_etica_e_limitacoes.md`, `methodology/DISCLOSURE.md` §7 e o README do estudo de caso
agora declaram o que foi *feito* — agregação na fronteira de extração, rótulos de grupo
pseudonimizados, taxas por conta suprimidas abaixo de seis contas — e dizem que se isso basta
é uma determinação das instituições responsáveis pela operação. O §7 do `DISCLOSURE.md`
também registra que a frase anterior foi removida por essa razão.

**Nenhuma aprovação ética é afirmada em lugar algum**, e nenhuma foi encontrada como
documentada no material disponibilizado para esta auditoria. O repositório agora diz isso
explicitamente, na mesma frase, para que a ausência seja visível em vez de inferível.

### F16 — Três cópias das mesmas doze linhas *(fechado na revisão 2)*

`data/usage_by_group.csv`, `data/audit/S1_group_characteristics.csv` e
`…/01_deployment_and_user_base/derived/group_activity.csv` guardam as mesmas doze linhas de
grupo em três formatos, para três leitores. É um compromisso razoável; divergir em silêncio
não é, e F3 é a prova de que isso acontece.

**Corrigido.** `data/usage_by_group.csv` é declarado a fonte canônica, e
`analysis/check_group_copies.py` compara as sete colunas de quantidade compartilhadas entre os
três arquivos para os doze grupos, saindo com código não zero em qualquer discordância. Passa
nesta revisão: *12 grupos × 7 colunas concordam*. Células suprimidas podem diferir de células
reportadas; dois valores reportados não podem.

### F17 — Links internos e a figura que se moveu *(verificado na revisão 2)*

A figura legada da arquitetura, em Graphviz, foi movida de `docs/figures/` para
`figures/manuscript/alternatives/fig_architecture_legacy.png`, onde está rotulada como
substituída e não usada no preprint. `docs/` agora é um redirecionamento sem nada mais. Os
dois documentos que embutem a imagem (`EN/01_architecture.md`, `PT/01_arquitetura.md`) foram
atualizados, e o texto alternativo agora diz que esta não é a figura do preprint — de modo que
quem vê apenas a legenda não a confunde com a Figura 2.

Todos os links internos do repositório resolvem. Ver §6 para como isso foi verificado.

### F18 — Quatro arquivos diziam "Figura 4" sobre uma figura que não é mais a Figura 4 *(corrigido na revisão 2)*

Os dois READMEs da raiz mapeavam a figura legada em Graphviz para *"Figure 4"*. No manuscrito
final, a Figura 4 é a distribuição dos objetivos primários, e o diagrama legado não é figura
do manuscrito. Corrigido: agora é descrito como alternativa à Figura 2.

## 4. Itens abertos, em ordem de prioridade

| # | Item | Tipo | Bloqueante? |
| --- | --- | --- | --- |
| F6 | Captura da Figura 3 não depositada | evidência ausente | **sim** — o suplemento fica incompleto sem ela, e ela não pode ser produzida deste lado |
| F9 | `G11` rotulado `internal_test` | confirmação das autoras | não — quantificado; não pode mover nenhum número do manuscrito |
| F11 | Redação "evaluation" no `.zenodo.json` | redação de metadados | não — fazer junto com o depósito no medRxiv |
| F8 | Redação "doze grupos de trabalho" | menor | não |
| F4 | Aparato de trabalho da Seção 4 ainda só em inglês | trabalho, não ambiguidade | não — o conteúdo científico agora é bilíngue |
| — | DOI do preprint no medRxiv | identificador | ainda não atribuído; nenhum marcador inventado |

## 5. O que esta auditoria não fez

Não reexecutou o estudo de caso. As saídas de verificação de Ipiranga já presentes no
repositório foram lidas e conferidas contra o resultado declarado no manuscrito
(1,78 × 10⁻¹⁵ em 52 semanas); os estimadores **não** foram rodados de novo na revisão 2, e os
números citados vêm de `verification/outputs/`. Não verificou os números de Joinville
(434 óbitos, 70,5%, 5.431 YPLL, razão de taxas 1,25) contra os dados de origem, porque eles
vivem em um repositório separado (`missing-years-joinville`) e estão fora deste. Não avaliou a
correção das afirmações científicas do manuscrito, apenas a rastreabilidade do repositório a
elas. Não tentou reconstruir a Figura 3. E não julgou conformidade com a LGPD — que é
exatamente a afirmação que ela removeu.

## 6. Como repetir as verificações desta auditoria

```bash
# tabelas e figuras da Seção 4 (10 passam, 3 falham por desenho)
python section_04_deployment_and_use/scripts/reproduce_section4.py --repo-root .
python section_04_deployment_and_use/scripts/make_section4_figures.py --repo-root .

# as doze linhas de grupo nos três arquivos ainda concordam
python analysis/check_group_copies.py --repo-root .

# tabelas LaTeX suplementares, com verificação de invariantes
python analysis/build_usage_tables.py --input data --output supplementary
```

A resolução de links e a varredura de dados pessoais estão descritas no §1; ambas foram
executadas contra a árvore de trabalho nesta revisão, e nenhuma delas é um script do
repositório. É uma lacuna que vale fechar, e não é fechada aqui.
