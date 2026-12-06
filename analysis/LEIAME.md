# Código de análise

Um script, um trabalho: transformar as tabelas agregadas de `data/` nas tabelas LaTeX de
`supplementary/` e verificar se os agregados são internamente consistentes.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r ../requirements.txt        # o conjunto consolidado na raiz do repositório
python build_usage_tables.py --input ../data --output ../supplementary

# Guardas sobre a própria documentação
python check_references.py --repo-root ..
python check_bilingual_parity.py --repo-root ..
```

## O que ele faz

| Função | Saída |
| --- | --- |
| `load_tables` | Lê os quatro CSVs e falha de forma explícita se faltar coluna obrigatória |
| `check_invariants` | Executa as verificações listadas abaixo |
| `table_s1_groups` | `supplementary/table_s1_usage_by_group.tex` |
| `table_s2_snapshots` | `supplementary/table_s2_snapshots.tex` |
| `table_s3_weekday` | `supplementary/table_s3_weekday.tex` |
| `expected_output_markdown` | `supplementary/EXPECTED_OUTPUT.md` |

Mais dois scripts nesta pasta verificam a documentação, não os números:

| Script | Trabalho |
| --- | --- |
| `check_references.py` | falha se um documento ainda apontar para a numeração de seções anterior à renumeração, se um link relativo não resolver, ou se um caminho de repositório entre crases não existir |
| `check_bilingual_parity.py` | compara cada par inglês/português estruturalmente (títulos, tabelas, blocos de código, itens de lista) e numericamente (o multiconjunto de números, após normalizar vírgula decimal e separador de milhar). Ele não lê português; ele impede que as duas versões se afastem |

## Verificações

1. As contagens por dia da semana somam o total geral de mensagens. Esta é a tabela que
   precisa ser aditiva.
2. Nenhum grupo excede o total geral de mensagens.
3. A soma das linhas de grupo excede o total geral, que é a consequência esperada de os
   grupos não serem partições.
4. Os totais de mensagens não diminuem entre extrações.
5. Extrações que compartilham a mesma janela diferem apenas marginalmente.

O script termina com status 1 se alguma verificação falhar, então pode ser usado como
teste de regressão sobre os arquivos de dados.

## Por que não há contagem por categoria

`data/question_taxonomy.csv` é uma classificação qualitativa. A amostra de perguntas a
partir da qual ela foi construída não é uma amostra aleatória de todos os turnos, então
uma contagem por categoria sugeriria uma precisão que os dados não sustentam. A tabela
relata presença, não frequência.

## Estilo do código

O script usa anotações de tipo explícitas, docstring em toda função e nenhum estado
global. Ele lê apenas da pasta passada em `--input` e escreve apenas na pasta passada em
`--output`, de modo que pode ser executado contra uma cópia dos dados sem tocar no
repositório.

## Scripts da Seção 4

A análise da Seção 4 tem scripts próprios, guardados ao lado da evidência que produzem:

| Script | Trabalho |
| --- | --- |
| `section_05_deployment_and_use/scripts/reproduce_section5.py` | recalcula cada estatística de prompt a partir de `data/audit/EXPORT_prompts_anonymised.csv`, verifica contra as marginais arquivadas e grava 18 tabelas derivadas mais 12 tabelas LaTeX |
| `section_05_deployment_and_use/scripts/make_section5_figures.py` | desenha as seis figuras da Seção 4 a partir dessas tabelas, em PNG 300 dpi e PDF vetorial |

Seguem as mesmas convenções de `build_usage_tables.py`: anotações de tipo, docstring em
toda função, nenhum estado global e `--input`/`--out` explícitos, para poderem rodar contra
uma cópia sem tocar no repositório. `reproduce_section5.py` termina com código diferente de
zero se um recálculo divergir de uma marginal arquivada, o que o torna utilizável como
teste de regressão. O relatório separa três estados — `pass`, `FAIL` e `NOT AVAILABLE` — e
só os dois primeiros dizem respeito a contas: `NOT AVAILABLE` descreve evidência que não
existe no repositório.

```bash
python section_05_deployment_and_use/scripts/reproduce_section5.py
python section_05_deployment_and_use/scripts/make_section5_figures.py
```
