# Figuras do manuscrito — inventário, variantes e propostas

Manuscrito: **Generalized Epidemic Intelligence: A Framework for AI-Assisted
Epidemiological Investigation**
Joyce Figueiró Braga, Flávio Codeço Coelho, Beatriz Laiate

Preprint (medRxiv), versão 2, DOI [10.64898/2026.06.18.26355985](https://doi.org/10.64898/2026.06.18.26355985). Esta pasta documenta todas as figuras do
manuscrito — não apenas as duas que são desenhadas aqui — e contém as variantes
reproduzíveis das Figuras 1 e 2, construídas com **183 mm** de largura (coluna dupla),
além das propostas compactas para as Figuras 1, 2 e 8. Versão em inglês:
[README.md](README.md).

---

## 1. O que há nesta pasta

Três classes de material convivem aqui, e a coluna `figure_class` do `MANIFEST.csv`
carrega a distinção para cada arquivo.

| Material | Onde | Classe |
| --- | --- | --- |
| Figura 1 como aparece no preprint | `../GEI_framework_white.png` | arte original — a fonte, não um produto |
| Figura 2 como aparece no preprint | `../EpidBot_architecture_white.png` | arte original |
| Figura 8 como aparece no preprint | `../GEI_interdisciplinary_complementarity.png` | arte original |
| Figura 3 como aparece no preprint | `../epidbot_task_plan.png` | captura de tela de uma sessão real |
| Figuras 4 a 7 | `../../section_05_deployment_and_use/figures/` | produto quantitativo reproduzível |
| Variantes reproduzíveis das Figuras 1 e 2 | `figure1_*.pdf/.svg/.png`, `figure2_*.pdf/.svg/.png` | variante — **não** é a arte usada no preprint |
| Propostas compactas para as Figuras 1 e 2 | `compact/*_compact.png/.pdf/.svg` | proposta — aguardando aprovação. A Figura 8 não foi desenhada: ver `FINAL_AUDIT.md` O4 |
| Geradores | `src/gei_figures.py`, `src/make_compact_figures.py` | código |
| Dependências | `src/requirements.txt` | código |
| Relatório de layout | `verification/layout_report.txt` | verificação |
| Inventário de cada arquivo acima | `MANIFEST.csv` | documentação |

**As variantes não são o manuscrito.** As figuras usadas no preprint para 1, 2 e 8 são a
arte original fornecida pelas autoras e pelo autor, guardada em `figures/`. Os arquivos
desta pasta são uma alternativa reproduzível a elas, desenhada a partir de código, e por
isso são rotulados `reproducible_variant`. Nada aqui deve ser lido como a arte que foi
composta no manuscrito.

Cada figura é publicada em três formatos e em nenhum outro: **PDF** (vetorial,
TrueType embutida, sem objetos raster), **SVG** (texto preservado como `<text>`,
editável em Illustrator ou Inkscape) e **PNG** (600 dpi, 4322 px de largura). Não há
versões adicionais nesta etapa — nem coluna simples, nem escala de cinza.

## 2. Reprodução

```bash
pip install -r figures/manuscript/src/requirements.txt
python figures/manuscript/src/gei_figures.py figures/manuscript

# propostas compactas para as Figuras 1 e 2 — gravadas com o sufixo _compact
# a Figura 8 é omitida de propósito: a legenda dela não está disponível, ver FINAL_AUDIT.md O4
python figures/manuscript/src/make_compact_figures.py figures/manuscript/compact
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
mesmo tamanho. Os arquivos publicados foram renderizados com Liberation Sans, e por
isso uma reexecução num ambiente sem ela reproduz o layout mas não os bytes: a
diferença é a fonte, não a geometria. Duas execuções com a mesma fonte são idênticas
byte a byte, porque o PDF e o SVG não carregam timestamp e os identificadores do SVG
têm sal fixo. O layout foi verificado nas duas faces: o caso de fallback é o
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
