# 12. Reproduzir tudo, e o que esperar

Expande a **Seção 3.4** (*Traceability and Reproducibility*) para o próprio material
suplementar. Este documento é o teste prático: rode estes comandos e você deve obter exatamente
estes resultados, incluindo os três que falham de propósito.

Versão em inglês: [`../EN/12_reproducing.md`](../EN/12_reproducing.md).

---

## 1. Preparação

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r analysis/requirements.txt
pip install -r figures/manuscript/src/requirements.txt   # só para as Figuras 1 e 2
```

`analysis/requirements.txt` é pequeno de propósito: as tabelas são construídas com pandas, as
figuras da Seção 4 com matplotlib e numpy, e nada mais.

## 2. Os quatro comandos

```bash
# 1. Tabelas da Seção 4: recalcular do corpus e comparar com as marginais arquivadas
python section_04_deployment_and_use/scripts/reproduce_section4.py --repo-root .

# 2. Figuras da Seção 4: redesenhar a partir dessas tabelas
python section_04_deployment_and_use/scripts/make_section4_figures.py --repo-root .

# 3. As doze linhas de grupo nos três arquivos ainda concordam
python analysis/check_group_copies.py --repo-root .

# 4. Tabelas LaTeX suplementares, com verificação de invariantes
python analysis/build_usage_tables.py --input data --output supplementary
```

## 3. Resultado esperado

### Comando 1 — dez aprovações, três falhas por desenho

| Resultado | Verificação |
| --- | --- |
| passa | prevalência de capacidades (n=141) confere com `data/audit/capability_prevalence_gei.csv` para os cinco códigos |
| passa | profundidade de composição confere com `data/audit/ncap_distribution.csv` |
| passa | matriz de coocorrência confere com `data/audit/cooccurrence.csv` célula a célula |
| passa | distribuição de objetivos (n=186) confere com `data/audit/objectives.csv` |
| passa | prevalência de todos os códigos (n=186) confere com `data/audit/capability_prevalence.csv` |
| passa | perfil de contextos reproduz `data/audit/scope_profile.csv` |
| passa | o funil fecha: 36 + 9 + 141 = 186 |
| passa | o estrato só-`S` não é código de objetivo: 36 = 28 `META` + 8 `RES` |
| passa | contagens semanais são aditivas: 6.967 = 6.967 |
| passa | linhas de grupo **não** são aditivas (esperado): 10.937 > 6.967 |
| **FALHA** | extrato de chamadas de ferramenta presente — não existe tabela de chamadas; a cifra "10.863 chamadas" é sem suporte |
| **FALHA** | série temporal de atividade presente — existem apenas quatro snapshots cumulativos e um ritmo semanal |
| **FALHA** | distribuição geográfica ou institucional presente — omitida por desenho |

As três falhas são **achados, não defeitos**. São o script se recusando a confirmar evidência
que não existe, que é o comportamento que o manuscrito afirma. Uma execução que as fizesse
passar seria o problema.

Saída: 18 tabelas derivadas e 12 tabelas LaTeX, mais `VERIFICATION_REPORT.md`.

### Comando 3 — três cópias, uma verdade

```
[pass] 12 groups x 7 shared columns agree across the three copies
[pass] active_users agrees wherever the canonical file reports it
```

Células suprimidas podem diferir de células reportadas (o arquivo canônico deixa em branco as
taxas por conta abaixo de seis contas; a cópia derivada carrega o ponto médio da faixa para
plotagem). Dois valores *reportados* não podem diferir — que é exatamente o erro que este
script existe para pegar.

### Comando 4 — tabelas suplementares

Valida que as contagens semanais somam o total de mensagens e que nenhuma linha de grupo excede
o total geral, e então escreve `table_s1`, `table_s2` e `table_s3`. A saída esperada está em
`supplementary/EXPECTED_OUTPUT.md`.

### Figuras 1 e 2

```bash
python figures/manuscript/src/gei_figures.py figures/manuscript
```

Imprime um relatório JSON por figura — tamanho da tela, os três caminhos de saída e qualquer
problema de layout encontrado — e termina com `TOTAL ISSUES: 0`. O script mede cada bloco de
texto contra seu contêiner e amostra cada seta contra cada painel, então uma execução limpa é
uma afirmação conferida por máquina, não uma opinião. A execução limpa arquivada está em
`verification/layout_report.txt`.

**A Figura 3 não está nesta lista** porque não pode ser produzida por comando algum. É uma
captura de tela de uma sessão real; ver [`10_figuras_e_tabelas.md`](10_figuras_e_tabelas.md) e
[`../figures/manuscript/figure3/LEIAME.md`](../figures/manuscript/figure3/LEIAME.md).

## 4. O que "reproduzir" significa aqui, e o que não significa

| Reproduzível | Não reproduzível |
| --- | --- |
| cada tabela e gráfico do suplemento, a partir dos dados arquivados | as investigações originais: repetir um pedido em linguagem natural tomaria outro caminho |
| a aritmética por trás de cada número da Seção 4 | a *orquestração* por trás desses números — não existe log de chamadas de ferramenta |
| o estimador de Ipiranga, a partir dos dados e do código arquivados | o plano e a sequência de execução originais daquele caso |
| as Figuras 1 e 2, a partir de seu script | a Figura 3, por construção |

É a distinção que o manuscrito faz entre *rastreabilidade*, *reexecução* e *reprodutibilidade
computacional*, aplicada ao próprio suplemento.

## 5. Se algo discordar

1. O manuscrito vence este repositório; o repositório vence esta página.
2. `reproduce_section4.py` escreve suas discordâncias em `VERIFICATION_REPORT.md` — leia isso
   antes de qualquer outra coisa.
3. As cópias canônicas são `data/usage_by_group.csv` (agregados de plataforma) e os arquivos
   `derived/*.csv` (números da Seção 4). Se uma cópia em outro lugar discordar, é a cópia que
   está errada.
