# PT — Documentação em português

Lado em português do repositório suplementar de

> **Generalized Epidemic Intelligence: A Framework for AI-Assisted Epidemiological Investigation**
> Joyce Figueiró Braga, Flávio Codeço Coelho, Beatriz Laiate

Contraparte em inglês: [`../EN/README.md`](../EN/README.md). As duas pastas usam os mesmos
nomes de arquivo na mesma ordem, de modo que qualquer documento é alcançado trocando `PT/`
por `EN/`.

---

## 1. Documentos indexados ao manuscrito final

Os números de seção abaixo se referem ao **manuscrito final**, no qual a seção autônoma de
trabalhos relacionados não existe mais. Uma versão anterior deste repositório estava
indexada a uma estrutura em que *Related work* era a Seção 2, o que deslocava todas as
seções seguintes em uma unidade. Esse deslocamento foi corrigido; ver
[`AUDITORIA.md`](AUDITORIA.md), achado **F1**.

| Documento | Expande | Conteúdo |
| --- | --- | --- |
| [`01_arquitetura.md`](01_arquitetura.md) | Seção 3.1 | As quatro camadas, a camada de capacidades baseada em contrato, a integração de fontes por descritor |
| [`02_do_pedido_ao_plano.md`](02_do_pedido_ao_plano.md) | Seção 3.2 | Como um pedido em linguagem natural vira um plano ordenado de tarefas; subespecificação e ambiguidade |
| [`03_orquestracao.md`](03_orquestracao.md) | Seção 3.3 | O laço de raciocínio e ação, o despacho de ferramentas, o reparo adaptativo |
| [`04_rastreabilidade.md`](04_rastreabilidade.md) | Seção 3.4 | O que é registrado, o que não é, e o que "reproduzível" significa aqui |
| [`05_fontes_de_dados.md`](05_fontes_de_dados.md) | Seção 3.1 | As famílias de dados alcançáveis pelo sistema |
| [`06_etica_e_limitacoes.md`](06_etica_e_limitacoes.md) | Seções 3.4 e 5 | Proteção de dados, limites de escopo, limitações conhecidas |
| [`AUDITORIA.md`](AUDITORIA.md) | — | Auditoria deste repositório contra o manuscrito final: o que foi verificado, corrigido e o que permanece aberto |

## 2. O pacote de evidências da Seção 4

O material empírico da Seção 4 (*Generalized Epidemic Intelligence in Practice*) fica fora
desta pasta, porque é código e dado, não texto:

| O quê | Onde |
| --- | --- |
| Quatro pastas de subseção, métodos, auditoria de consistência, registro de proveniência, política de divulgação | [`../section_04_deployment_and_use/`](../section_04_deployment_and_use/README.md) |
| Guia de redação e mapa de afirmação para evidência | [`../SECTION_4_WRITING_GUIDE.md`](../SECTION_4_WRITING_GUIDE.md), [`../SECTION_4_EVIDENCE_MATRIX.csv`](../SECTION_4_EVIDENCE_MATRIX.csv) |
| Tabelas derivadas de onde sai cada número da Seção 4 | `../section_04_deployment_and_use/*/derived/` |
| Figuras e tabelas LaTeX | `../section_04_deployment_and_use/figures/`, `../section_04_deployment_and_use/tables/` |
| Scripts que reconstroem cada tabela e figura | `../section_04_deployment_and_use/scripts/` |
| A investigação rastreada (Ipiranga, dengue, R_t) | [`../case_studies/01_ipiranga_dengue_rt/`](../case_studies/01_ipiranga_dengue_rt/README.md) |

## 3. Situação da tradução

Conteúdo equivalente significa os mesmos documentos nos dois idiomas, e não o mesmo
*volume* traduzido no mesmo dia. Esta tabela é o registro autoritativo.

| Documento | EN | PT |
| --- | --- | --- |
| `README.md` (este índice) | [`../EN/README.md`](../EN/README.md) | presente |
| Documentos narrativos `01`–`06` | presentes | presentes |
| Relatório de auditoria | [`../EN/AUDIT.md`](../EN/AUDIT.md) | `AUDITORIA.md` |
| `section_04_deployment_and_use/**` (READMEs, métodos, auditorias) | presentes | **apenas em inglês — tradução pendente** |
| `SECTION_4_WRITING_GUIDE.md`, `SECTION_4_*.csv` | presentes | **apenas em inglês — tradução pendente** |

O pacote da Seção 4 está apenas em inglês nesta data. Isso fica registrado em vez de
disfarçado: o `README.md` da raiz afirmava que *todo* documento existia nos dois idiomas,
o que não era verdade. Ver [`AUDITORIA.md`](AUDITORIA.md), achado **F4**.

## 4. O que deliberadamente não está aqui

O código-fonte da aplicação EpidBot não é distribuído. O que é distribuído é a documentação
da arquitetura, a evidência agregada e o código que transforma essa evidência em cada tabela
relatada no manuscrito, de modo que a aritmética e as escolhas de agregação possam ser
verificadas sem acesso ao sistema em operação.
