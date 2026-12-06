# Material suplementar: Inteligência Epidemiológica Generalizada e a arquitetura do EpidBot

Este repositório reúne o material suplementar do manuscrito

> **Generalized Epidemic Intelligence: A Framework for AI-Assisted
> Epidemiological Investigation**
> Joyce Figueiró Braga, Flávio Codeço Coelho, Beatriz Laiate
> Segunda versão do preprint, depositada no medRxiv; composta com a classe `article`
> do LaTeX. O DOI do medRxiv é acrescentado aqui quando for atribuído.

Versão em inglês: [README.md](README.md). Os documentos metodológicos em `docs/en/` e
`docs/pt/` existem nos dois idiomas, com o mesmo conteúdo e os mesmos nomes de arquivo.
Quais documentos estão bilíngues hoje, e quais ainda não estão, é dito explicitamente em
[`docs/README.md`](docs/README.md), em vez de ser presumido aqui.

---

## Numeração das seções

O repositório está alinhado com a versão atual do manuscrito:

| # | Seção |
| --- | --- |
| 1 | Introdução |
| 2 | Inteligência Epidemiológica Generalizada |
| 3 | Implementação: EpidBot (3.1 a 3.4) |
| 4 | Inteligência Epidemiológica Generalizada na Prática (4.1 a 4.4) |
| 5 | Discussão |
| 6 | Limitações |
| 7 | Conclusão |

Os Trabalhos Relacionados foram incorporados à Introdução nesta versão, de modo que
todas as seções a partir da antiga Seção 3 desceram uma posição. **Os nomes de arquivo
e de diretório que carregam um `5` foram mantidos de propósito** —
`section_05_deployment_and_use/`, `SECTION_5_*.csv`, `SECTION5_METHODS.md`, `t5_*.tex`,
`fig5_*.png`, `reproduce_section5.py` — porque renomeá-los quebraria todos os links e
todos os scripts do repositório. Esses nomes documentam a **Seção 4**. O texto dentro
deles foi renumerado; os nomes não. Os identificadores de afirmação em
`SECTION_5_EVIDENCE_MATRIX.csv` mantêm o prefixo histórico `C5.x.y` pelo mesmo motivo,
e a coluna `subsection` carrega o número atual.

## 1. O que há aqui

| Item | Onde | Corresponde a |
| --- | --- | --- |
| Documentação das quatro camadas arquiteturais | `docs/pt/01_arquitetura.md` | Seção 3.1 |
| Como um pedido em linguagem natural vira um plano analítico | `docs/pt/02_do_pedido_ao_plano.md` | Seção 3.2 |
| Orquestração, despacho de ferramentas e reparo adaptativo | `docs/pt/03_orquestracao.md` | Seção 3.3 |
| Proveniência, rastreabilidade e reprodutibilidade | `docs/pt/04_rastreabilidade.md` | Seção 3.4 |
| Famílias de dados alcançáveis pelo sistema | `docs/pt/05_fontes_de_dados.md` | Seção 3.1 |
| Ética, proteção de dados e limitações conhecidas | `docs/pt/06_etica_e_limitacoes.md` | Seções 3.4 e 6 (Limitações) |
| Figura 1 — arcabouço conceitual do GEI, em PDF, SVG e PNG 600 dpi | `figures/manuscript/figure1_gei_framework.*` | Figura 1 |
| Figura 2 — arquitetura do EpidBot, em PDF, SVG e PNG 600 dpi | `figures/manuscript/figure2_epidbot_architecture.*` | Figura 2 |
| Gerador das Figuras 1 e 2 e o relatório de layout que ele produz | `figures/manuscript/src/gei_figures.py`, `figures/manuscript/verification/layout_report.txt` | Figuras 1 e 2 |
| Figura da arquitetura renderizada com Graphviz (legada, substituída pela Figura 2, mantida por histórico) | `docs/figures/fig_architecture.png` | Figura 4 |
| Evidência agregada de uso | `data/*.csv` | Seção 4 |
| Corpus codificado de prompts, marginais de capacidade e figuras de auditoria | `data/audit/`, `figures/audit/` | Seções 3.4 e 4 |
| Código que reconstrói cada tabela a partir dos agregados | `analysis/` | Seção 4 |
| Tabelas em LaTeX prontas para colar no manuscrito | `supplementary/*.tex` | Tabelas suplementares S1 a S3 |
| Implementação de referência da pseudonimização | `analysis/pseudonymise_groups.py` | Seções 3.1 e 4.1 |
| Pacote de evidências da Seção 4: quatro subseções, métodos, auditoria de consistência, registro de proveniência e política de divulgação | `section_05_deployment_and_use/` | Seção 4 |
| Figuras da Seção 4 (PNG 300 dpi + PDF vetorial) e tabelas LaTeX | `section_05_deployment_and_use/figures/`, `tables/` | Seção 4 |
| Scripts que reconstroem cada tabela e figura da Seção 4 | `section_05_deployment_and_use/scripts/` | Seção 4 |
| Guia de redação da Seção 4 e matriz de afirmação-evidência | `SECTION_5_WRITING_GUIDE.md`, `SECTION_5_EVIDENCE_MATRIX.csv` | Seção 4 |
| Inventário de materiais: cada figura, tabela e arquivo derivado, e se o manuscrito o utiliza | `SECTION_5_MATERIAL_INVENTORY.csv` | Seção 4 |
| Segundo caso real (mortalidade por câncer de mama e colo do útero, Joinville) | [joyfigueiro/missing-years-joinville](https://github.com/joyfigueiro/missing-years-joinville) | Seção 4.4 |

**Pipeline das figuras.** As Figuras 1 e 2 saem de um único script, com 183 mm de
largura (coluna dupla), e são publicadas como PDF vetorial, SVG editável e PNG 600 dpi —
nada além disso. O script mede cada bloco de texto contra o seu contêiner e amostra cada
seta contra cada painel antes de salvar, de modo que estouro de caixa e colisão são
relatados, não publicados. As restrições fáceis de perder quando se desenha um
arcabouço — as cinco áreas funcionais não podem ser lidas como pipeline, o orquestrador
não pode ser lido como uma camada acima das outras, conhecimento consolidado não pode ser
lido como produto garantido — estão codificadas na geometria e documentadas em
[`figures/manuscript/LEIAME.md`](figures/manuscript/LEIAME.md).

## 2. O que não há aqui

O código-fonte da aplicação EpidBot não é distribuído neste repositório. O que se
distribui é (i) a documentação que descreve a arquitetura, (ii) a evidência agregada
que sustenta a análise de uso e (iii) o código que transforma essa evidência nas
tabelas relatadas no manuscrito. Qualquer leitor pode, portanto, verificar a
aritmética e as escolhas de agregação por trás de cada número da Seção 4 sem acesso
ao sistema em produção.

## 3. Seção 4 — pacote de evidências

A Seção 4 pergunta o que o registro operacional mostra quando a arquitetura é usada.
A evidência não é um conjunto de estudos de caso construídos: é o registro operacional de
uma plataforma em operação (237 contas ativas, 667 sessões, 6.967 mensagens) ao longo da
janela que vai de 28 de março a 10 de novembro de 2026, junto com 186 pedidos de usuário
codificados individualmente, mais uma cadeia analítica externa reprodutível.

**Qual é a duração da janela.** De 28 de março de 2026 a 10 de novembro de 2026 são
**227 dias decorridos** entre os dois extremos (o `window_days` arquivado) e **228 dias
de calendário incluindo os dois extremos**. As duas contagens descrevem uma única janela;
o manuscrito usa uma delas e nunca as duas na mesma frase.

A Seção 4 tem quatro subseções — Padrões de Implantação e Uso (4.1), Pedidos
Epidemiológicos e Objetivos Analíticos (4.2), Composição das Capacidades do GEI (4.3) e
GEI em Cenários Reais (4.4). O pacote de evidências mantém cinco pastas numeradas; o
mapeamento entre pastas e subseções está em
[`section_05_deployment_and_use/README.md`](section_05_deployment_and_use/README.md).

```
section_05_deployment_and_use/
├── 01_deployment_and_user_base/      quem usou, em quais contextos
├── 02_patterns_of_platform_use/      como foi usado, quão concentrado
├── 03_epidemiological_requests/      o que os usuários tentavam fazer (+ CODING_GUIDE.md)
├── 04_gei_capability_composition/    como as cinco áreas do GEI foram combinadas
├── 05_real_world_settings/           dois casos arquivados + 15 arquétipos
├── methodology/                      SECTION5_METHODS.md, CONSISTENCY_AUDIT.md,
│                                     VERIFICATION_REPORT.md, PROVENANCE_REGISTER.md,
│                                     DISCLOSURE.md
├── figures/                          fig5_1 … fig5_6
├── tables/                           t5_1 … t5_12
└── scripts/                          reproduce_section5.py, make_section5_figures.py
```

Três documentos importam mais:

- `SECTION_5_WRITING_GUIDE.md` — o plano de redação, os números canônicos, as legendas
  das figuras, as afirmações que precisam sair e as decisões em aberto.
- `section_05_deployment_and_use/methodology/SECTION5_METHODS.md` — o texto completo de
  métodos, incluindo a definição de cada unidade de contagem e a regra de elegibilidade
  que produz o denominador 141.
- `section_05_deployment_and_use/methodology/CONSISTENCY_AUDIT.md` — dezoito achados
  itemizados: o que reconcilia, o que está internamente inconsistente e o que não tem
  evidência de suporte alguma.
- `section_05_deployment_and_use/methodology/PROVENANCE_REGISTER.md` — o que não pôde ser
  recuperado sobre como a evidência foi produzida: a versão do modelo usada na
  classificação, a regra de seleção dos 186 pedidos, a lista de códigos original, a
  definição de conta "verificada" e a ambiguidade da contagem de dias da janela, agora
  resolvida.
- `section_05_deployment_and_use/methodology/DISCLOSURE.md` — o que é publicado sobre os
  usuários, o que é retido e quais dois arquivos contêm texto originado de uma interação
  real.

### Dois conjuntos de material, ambos publicados

O repositório publica mais do que o manuscrito usa, e a diferença é registrada:

| Conjunto | Significado | Em `SECTION_5_MATERIAL_INVENTORY.csv` |
| --- | --- | --- |
| Texto principal | números, tabelas e figuras citados no manuscrito | `used_in_manuscript = main` |
| Suplementar | material composto como Tabelas S1–S3 e Figuras S1–S3 | `used_in_manuscript = supplementary` |
| Evidência complementar | publicado, reprodutível, **não** usado no manuscrito | `used_in_manuscript = not_used` |
| Repositório externo | artefatos do Missing Years / Joinville, hospedados em repositório próprio | `path` iniciando por `https://github.com/joyfigueiro/` |

Nada foi excluído. Tabelas derivadas, as dez figuras legadas em `figures/audit/` que
precedem o pipeline atual e a lápide do valor 10.863 em `SECTION_5_EVIDENCE_MATRIX.csv`
permanecem, para que as decisões continuem auditáveis.

### O segundo caso real: Missing Years / Joinville (repositório externo)

A Seção 4.4 se apoia em dois casos arquivados. O primeiro é a investigação de $R_t$ de
dengue em Ipiranga, em `case_studies/01_ipiranga_dengue_rt/` (nível de evidência E1). O
segundo é a análise Missing Years da mortalidade prematura por câncer de mama e de colo
do útero em mulheres de Joinville (SC), 2020–2024, que fica em repositório próprio:

**https://github.com/joyfigueiro/missing-years-joinville**

| Afirmação citada no manuscrito | Arquivo naquele repositório |
| --- | --- |
| 434 óbitos (342 de mama + 92 de colo); 70,5 % antes dos 70 anos; 5.431 YPLL antes dos 70 | `results/premature_mortality_ypll.csv` |
| Taxas padronizadas por idade 17,29 e 4,75 por 100 mil mulheres (OMS 2000) | `results/rates_pooled_2020_2024.csv` |
| RR 1,25 (1,13–1,39) em relação ao Brasil; RR 0,90 (0,73–1,11) para colo, não significativo | `results/rate_ratio_tests.csv` |
| SMR 1,26 (1,13–1,40), cerca de 71 óbitos de mama em excesso | `results/smr_indirect_standardisation.csv` |
| Sem tendência detectável de mama em Joinville; SC e Brasil sobem | `results/trend_tests.csv` |
| Reconciliação entre YPLL exato e por faixas etárias | `results/ypll_exact_vs_approximate.csv` |
| Nota de revisão e trilha de auditoria das cinco correções interpretativas | `results/key_findings.md`, `REVIEW_2026-11.md` |

É citado no **nível de evidência E2**: dados, código, figuras e logs de verificação estão
arquivados e são reexecutáveis, mas não existe registro de pedido, plano ou chamada de
ferramenta, de modo que sustenta afirmações sobre resultados e reprodutibilidade, nunca
sobre caminhos de execução. O inventário completo dos arquivos externos, com os que o
manuscrito efetivamente cita, está em
[`SECTION_5_MATERIAL_INVENTORY.csv`](SECTION_5_MATERIAL_INVENTORY.csv).

### Verificação, não afirmação

`reproduce_section5.py` recalcula cada estatística de prompt a partir do corpus
granular e compara com as marginais arquivadas. Qualquer divergência é reportada como
falha, e não resolvida em silêncio. Uma versão anterior da Seção 4 citava o valor de
10.863, que não aparece em nenhum arquivo deste repositório; a auditoria registra por
quê e o que usar no lugar.

Uma convenção é deliberadamente relaxada aqui: o pacote da Seção 4 está por ora apenas em
inglês, porque é revisado diariamente enquanto a seção é escrita. A regra bilíngue
continua valendo para `docs/en/` e `docs/pt/`.

## 4. Dados

`data/usage_snapshots.csv` registra quatro extrações sucessivas do log de sessões,
permitindo checar o crescimento entre as datas de extração.
`data/usage_by_group.csv` registra os mesmos indicadores por grupo de usuários.
`data/messages_by_weekday.csv` registra o ritmo semanal do volume de mensagens.
`data/question_taxonomy.csv` registra as oito categorias analíticas usadas para
descrever o que os usuários perguntam, com exemplos parafraseados representativos.

Todos os arquivos são agregados. Nenhum identificador de usuário, endereço de
e-mail, identificador de sessão, texto de mensagem ou endereço IP está incluído.
Ver `data/DICIONARIO_DE_DADOS.md` e `docs/pt/06_etica_e_limitacoes.md`.

### 4.1 Pseudonimização dos grupos de usuários

As contas de usuário no EpidBot podem estar vinculadas a grupos de trabalho. Os
rótulos dos grupos foram atribuídos pelas equipes que implantaram a plataforma e
carregam significado institucional, portanto não fazem parte da afirmação científica
e não são publicados. Cada grupo aparece sob um código de `G01` a `G12`. Os códigos
foram atribuídos em ordem aleatória sob semente fixa, de modo que nem o código nem a
ordem das linhas carregam informação sobre tamanho, escopo ou cronologia. O mapeamento
entre códigos e rótulos fica em uma chave interna que não integra este repositório;
revisores podem solicitá-la ao autor correspondente.

Três precauções valem para `data/usage_by_group.csv`. O número de contas ativas é
apresentado em faixas de uma a duas, três a cinco, seis a dez, onze a vinte, e mais de
vinte, e a contagem exata aparece apenas para grupos com seis ou mais contas. Taxas
por conta são omitidas abaixo desse limiar, porque uma taxa calculada sobre uma ou
duas contas descreve essas contas individualmente. Taxas por sessão são reportadas
para todos os grupos, já que agregam contas distintas e não descrevem uma pessoa.

> **Sobre a aditividade.** Os grupos de usuários não são mutuamente exclusivos: uma
> mesma conta pode pertencer a mais de um grupo, e os dois grupos internos (`G05` e
> `G09`) compartilham contas. As linhas de `usage_by_group.csv` não somam os totais
> gerais de `usage_snapshots.csv` e não devem ser somadas.

## 5. Reprodução

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r analysis/requirements.txt
python analysis/build_usage_tables.py --input data --output supplementary

# Confere a própria documentação: numeração de seções, links relativos e caminhos
python analysis/check_references.py --repo-root .

# Seção 4: reconstruir todas as tabelas e depois todas as figuras
python section_05_deployment_and_use/scripts/reproduce_section5.py
python section_05_deployment_and_use/scripts/make_section5_figures.py

# Figuras 1 e 2: reconstruir a arte do manuscrito (PDF, SVG, PNG) e suas verificações
pip install -r figures/manuscript/src/requirements.txt
python figures/manuscript/src/gei_figures.py figures/manuscript
```

`build_usage_tables.py` verifica as duas invariantes que a extração precisa satisfazer
(as contagens por dia da semana somam o total de mensagens; nenhuma linha de grupo
excede o total geral) e grava as três tabelas LaTeX em `supplementary/`. A saída
esperada para os dados atuais está em `supplementary/EXPECTED_OUTPUT.md`.

`reproduce_section5.py` faz o mesmo para a Seção 4: recalcula as estatísticas de prompt
a partir de `data/audit/EXPORT_prompts_anonymised.csv`, compara cada resultado com a
marginal arquivada, grava 18 tabelas derivadas e 12 tabelas LaTeX, e termina com erro se
algo divergir. Dez verificações passam; três verificações de disponibilidade falham por
desenho, porque não existe extrato de chamadas de ferramenta, série temporal de atividade
nem geografia. `make_section5_figures.py` redesenha então as figuras a partir dessas
tabelas, de modo que nenhum número de figura é digitado à mão.

## 6. Ética e proteção de dados

A evidência de uso foi produzida para análise administrativa de uma ferramenta de
saúde pública em operação. Ela foi minimizada antes da publicação: o pipeline de
extração agregou o log de sessões e descartou identificadores, e apenas agregados
saíram do ambiente de produção. Os rótulos dos grupos foram substituídos por códigos
atribuídos em ordem aleatória antes da publicação, e taxas por conta são omitidas para
grupos com menos de seis contas, de modo que nenhuma célula descreve uma ou duas contas
identificáveis. Nenhuma aprovação ética, dispensa de apreciação ética ou determinação jurídica formal é
afirmada neste repositório. O material é publicado como agregado administrativo, e saber
se alguma parte dele constitui dado pessoal na Lei Geral de Proteção de Dados
(Lei 13.709/2018) é uma determinação das instituições responsáveis pela operação e por
esta publicação, não uma conclusão declarada aqui. O que foi feito com os dados está
descrito acima e em `methodology/DISCLOSURE.md`; o que foi formalmente decidido sobre
ele não está registrado neste repositório.

A declaração completa — incluindo o inventário dos dois arquivos que contêm texto
originado de uma interação real, a regra de que pedidos fora de escopo nunca são citados
em nenhuma forma e a divulgação de que parte da categoria `RES` é a produção deste
próprio manuscrito — está em
[`section_05_deployment_and_use/methodology/DISCLOSURE.md`](section_05_deployment_and_use/methodology/DISCLOSURE.md).

## 7. Licença

Texto, figuras e tabelas de dados: Creative Commons Atribuição 4.0 Internacional
(CC BY 4.0), ver `LICENSE`.
Código em `analysis/`: MIT, ver `LICENSE-CODE`.

## 8. Como citar

Ver `CITATION.cff`. Se usar os dados agregados, cite o manuscrito e este repositório,
com a tag de versão.

## 9. Contato

Joyce Figueiró Braga, Escola de Matemática Aplicada, Fundação Getúlio Vargas,
Rio de Janeiro, Brasil. joyce.braga@fgv.br
