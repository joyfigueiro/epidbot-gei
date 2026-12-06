# Figuras 1 a 3 — arte final do manuscrito

Manuscrito: **Generalized Epidemic Intelligence: A Framework for AI-Assisted
Epidemiological Investigation**
Joyce Figueiró Braga, Flávio Codeço Coelho, Beatriz Laiate

Material complementar da **segunda versão do preprint (medRxiv)**. O manuscrito usa a
classe `article` do LaTeX, e as Figuras 1 e 2 são construídas com **183 mm** de largura
(coluna dupla). Versão em inglês: [README.md](README.md).

**Aqui convivem dois tipos de figura, e a diferença importa.** As Figuras 1 e 2 são
diagramas produzidos por um script arquivado, portanto podem ser reconstruídas e
conferidas. A Figura 3 é uma **captura de tela de uma investigação real**: não pode ser
regenerada, é evidência de um evento específico e não é produzida por
`src/gei_figures.py`. Tratar os dois tipos como intercambiáveis é o caminho mais rápido
para ler errado as três figuras.

---

## 1. O que há nesta pasta

| Arquivo | Conteúdo | Tipo |
| --- | --- | --- |
| `figure1_gei_framework.pdf/.svg/.png` | Figura 1 — arcabouço conceitual da Inteligência Epidemiológica Generalizada | diagrama, gerado por código |
| `figure2_epidbot_architecture.pdf/.svg/.png` | Figura 2 — arquitetura do EpidBot como implementação do GEI | diagrama, gerado por código |
| [`figure3/`](figure3/LEIAME.md) | Figura 3 — captura de tela do plano analítico de seis tarefas; **apenas o registro de proveniência, o arquivo da imagem ainda não foi depositado** | captura de tela, não reproduzível |
| [`alternatives/`](alternatives/LEIAME.md) | arte anterior, substituída, **não** usada no preprint | alternativa |
| `src/gei_figures.py` | fonte única das Figuras 1 e 2 |
| `src/requirements.txt` | o conjunto completo de dependências (matplotlib e numpy) |
| `verification/layout_report.txt` | relatório de verificação de layout dos arquivos publicados |
| `MANIFEST.csv` | inventário de cada arquivo acima, e se o manuscrito o utiliza |

Cada figura é publicada em três formatos e em nenhum outro: **PDF** (vetorial,
TrueType embutida, sem objetos raster), **SVG** (texto preservado como `<text>`,
editável em Illustrator ou Inkscape) e **PNG** (600 dpi, 4322 px de largura). Não há
versões adicionais nesta etapa — nem coluna simples, nem escala de cinza.

## 1b. Figura 3 — uma captura, não um diagrama

A Figura 3 mostra o plano analítico de tarefas gerado para o pedido *"What is the dengue
forecast for Rio de Janeiro in December 2026?"*: seis tarefas com o status de execução e
o indicador de progresso geral. É uma captura de tela da interface em operação, obtida
durante uma sessão real.

| Propriedade | Consequência |
| --- | --- |
| Não é gerada por código | não existe script que a reproduza, e nenhum é alegado |
| Não é reproduzível nem em princípio | o orquestrador é não determinístico (manuscrito, Seção 3.4); o mesmo pedido hoje gera um plano diferente |
| É evidência de um evento | sua afirmação é que planos assim ocorrem, não que este plano seja o fluxo projetado |
| Carrega contexto de interface | nome de conta, rótulo de grupo, carimbo de data ou avatar precisam ser cortados ou mascarados antes da publicação |

A pasta [`figure3/`](figure3/LEIAME.md) guarda o registro de proveniência e os requisitos
de depósito; o arquivo da imagem **ainda não foi depositado**, e essa lacuna está
registrada na auditoria como achado F6 em vez de preenchida com um desenho.

## 2. Reprodução

```bash
pip install -r figures/manuscript/src/requirements.txt
python figures/manuscript/src/gei_figures.py figures/manuscript
```

O script recebe um argumento opcional, o diretório de saída, e imprime um relatório
JSON com o tamanho da tela, os três caminhos de saída e a lista de problemas de
layout de cada figura. Uma execução limpa termina com `TOTAL ISSUES: 0`.

Fontes: a pilha é `Arial → Helvetica → Arimo → Liberation Sans → DejaVu Sans`. Não
distribuímos fontes com métrica Arial aqui; se você tiver uma, aponte o script para o
diretório dela e ela é registrada antes da figura ser construída:

```bash
GEI_FONT_DIR=/caminho/para/ttf python figures/manuscript/src/gei_figures.py out/
```

Sem essa variável o script cai para DejaVu Sans, que é *mais larga* que Arial no
mesmo tamanho. O layout foi verificado nas duas faces: o caso de fallback é o
conservador, então uma figura que caiba em DejaVu Sans também cabe em Arial. Os
arquivos publicados foram renderizados com Liberation Sans.

## 3. O que é conferido antes de escrever os arquivos

Layout conferido no olho não pega um rótulo que escapa 1 mm do painel. Por isso todo
bloco de texto é medido em tempo de renderização contra a caixa em que foi declarado,
e toda seta é amostrada ao longo do caminho contra todos os painéis:

| Verificação | O que ela rejeita |
| --- | --- |
| `OVERFLOW` | bloco de texto que escapa do seu contêiner |
| `TEXT-IN-PANEL` | texto solto que cai sobre um painel sólido |
| `TEXT-COLLISION` | dois blocos de texto que se sobrepõem |
| `ARROW-CROSS` | seta que atravessa um painel que ela não conecta |

`verify()` devolve a lista de problemas e a execução falha de forma explícita em vez
de publicar uma figura com texto sobre a borda. A última execução limpa está em
`verification/layout_report.txt`.

## 4. As restrições conceituais e onde elas moram

Figuras de arcabouço tendem a adquirir sentidos que não deveriam ter: uma fileira de
caixas é lida como pipeline, e uma pilha de caixas é lida como arquitetura de
software. As restrições abaixo estão, por isso, codificadas na geometria, e não só no
texto.

### Figura 1 — o GEI é arcabouço, não pipeline

| Restrição | Como a figura expressa |
| --- | --- |
| A questão epidemiológica é o ponto de partida | seta de entrada única, do painel da questão para a zona de orquestração |
| A orquestração é automatizada e adaptativa | a zona é um contêiner tracejado rotulado com a propriedade, não uma etapa; a adaptação aparece entre as atividades de orquestração e reaparece como seta de retorno (`re-evaluated during execution`) |
| Cinco áreas funcionais, não exaustivas | as áreas se ligam ao orquestrador e **nunca entre si**, de modo que não existe caminho de leitura sequencial |
| As áreas não são módulos de software | ficam dentro do contêiner tracejado como um conjunto, sem portas, chamadas ou ordenação |
| Os domínios são compostos conforme a investigação | a nota dentro da zona afirma que não toda área é usada em toda investigação |
| O resultado é integrado, não concatenado | o painel de resposta traz resultados, visualizações **e** interpretações |
| A consolidação de conhecimento é complementar e potencial | painel tracejado, ligação tracejada de duas pontas, e texto afirmando que não é resultado de toda investigação |
| A interface não faz parte do arcabouço | o painel da questão diz que o ponto de partida é *independente da interface pela qual é formulada*; linguagem natural aparece só na Figura 2 |

### Figura 2 — o EpidBot é uma implementação

| Restrição | Como a figura expressa |
| --- | --- |
| Quatro camadas funcionais | quatro faixas com tarja colorida, na ordem dada no manuscrito |
| O orquestrador é transversal, não hierárquico | uma coluna vertical que atravessa as quatro faixas, com ligação de duas pontas para cada uma — ele puxa recursos, não fica acima delas |
| As capacidades das camadas são documentadas, não inventadas | cada faixa lista seus exemplos representativos (sistemas de vigilância, repositórios de referência, clima, dados genômicos e geográficos; análise estatística, modelagem matemática, ferramentas registradas, execução dinâmica de Python e SQL; gráficos estatísticos, mapas, dashboards, relatórios; orientações de saúde pública, literatura, documentação metodológica, habilidades analíticas reutilizáveis) |
| A interação em linguagem natural é escolha de implementação | aparece aqui, do lado da interação, e em nenhum lugar da Figura 1 |
| Os artefatos não são necessariamente preservados | o painel de contexto diz que a retenção é seletiva, não automática |
| Dreaming consolida conhecimento procedural | painel tracejado alimentado pelos registros retidos de investigações anteriores, explicitamente condicional |
| Conhecimento reutilizável não é garantido | Dreaming alimenta a camada de conhecimento científico e o orquestrador; nada na figura afirma que toda investigação produz esse conhecimento |

## 5. Tipografia

Texto corrido entre 5,7 e 6,4 pt, títulos de painel entre 6,8 e 7,3 pt, no tamanho
final. Traços entre 0,65 e 0,8 pt. A paleta separa domínios funcionais (dados,
análise, saídas, conhecimento) sem depender só da cor: cada painel também é rotulado
em texto, então as figuras sobrevivem à reprodução em escala de cinza.
