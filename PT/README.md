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
| [`06_etica_e_limitacoes.md`](06_etica_e_limitacoes.md) | Seções 3.4 e 6 | Proteção de dados, limites de escopo, limitações conhecidas |

### Ler os resultados (07–12)

Estes seis documentos existem para que a parte empírica do repositório possa ser lida sem
abrir um único CSV ou script. São a camada didática, e cada um é escrito para quem tem o
manuscrito à frente.

| Documento | Expande | Conteúdo |
| --- | --- | --- |
| [`07_resultados_secao4.md`](07_resultados_secao4.md) | Seção 4 | Cada quantidade da Seção 4, com o arquivo que a produz e o que ela **não** significa |
| [`08_metodos.md`](08_metodos.md) | Seções 4.1–4.3 | Unidades de contagem, regra de elegibilidade, a passada única de codificação e o que a evidência não sustenta |
| [`09_estudos_de_caso.md`](09_estudos_de_caso.md) | Seção 4.4 | Os dois casos, os três níveis de evidência (E1/E2/E3) e por que geografia não é afiliação |
| [`10_figuras_e_tabelas.md`](10_figuras_e_tabelas.md) | Seção 4 | Cada figura e tabela: o que mostra, se pode ser regenerada e o que está superado |
| [`11_analises_complementares.md`](11_analises_complementares.md) | Seção 4 | As oito análises publicadas aqui e não usadas no manuscrito, e para que não podem ser usadas |
| [`12_reproducao.md`](12_reproducao.md) | Seção 3.4 | Os quatro comandos, a saída exata esperada e as três verificações que falham de propósito |

### Auditoria e identificadores

| Documento | Conteúdo |
| --- | --- |
| [`AUDITORIA.md`](AUDITORIA.md) | Auditoria deste repositório contra o manuscrito final: o que foi verificado, corrigido e o que permanece aberto |
| [`NAMESPACE_DE_CLAIMS.md`](NAMESPACE_DE_CLAIMS.md) | Por que os identificadores de claim dizem `C3`/`C4`/`C5` quando as seções são 2/3/4, e a regra para reorganizações futuras |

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
| Índice | [`../EN/README.md`](../EN/README.md) | `README.md` (este arquivo) |
| `01`–`06` arquitetura e ética | presentes | presentes |
| `07`–`12` resultados, métodos, casos, figuras, análises complementares, reprodução | presentes | presentes |
| Relatório de auditoria | [`../EN/AUDIT.md`](../EN/AUDIT.md) | `AUDITORIA.md` |
| Namespace dos identificadores de claim | [`../EN/CLAIM_ID_NAMESPACE.md`](../EN/CLAIM_ID_NAMESPACE.md) | `NAMESPACE_DE_CLAIMS.md` |
| `section_04_deployment_and_use/**` aparato de trabalho (READMEs por pasta, métodos, auditoria de consistência, registro de proveniência, divulgação) | presentes | **apenas em inglês — aparato técnico de trabalho** |
| `SECTION_4_WRITING_GUIDE.md`, `SECTION_4_*.csv` | presentes | **apenas em inglês — aparato técnico de trabalho** |

**O que "equivalente" significa aqui, e o que não significa.** O conteúdo científico do
repositório — arquitetura, resultados, metodologia, estudos de caso, figuras e tabelas,
análises complementares, reprodução, ética e limitações, auditoria — está agora presente nos
dois idiomas como quinze documentos espelhados. O que permanece apenas em inglês é o
*aparato de trabalho*: as notas de método por pasta, a auditoria de consistência, o registro de
proveniência, a política de divulgação, o guia de redação e as duas matrizes de claims. Esses
documentos registram como cada número individual foi produzido e são revisados continuamente
enquanto uma seção está sendo escrita; traduzi-los a cada edição produziria duas cópias
divergentes, o que é pior do que uma cópia autoritativa. A distinção está declarada aqui em vez
de borrada.

Uma revisão anterior deste repositório afirmava que *todo* documento existia nos dois idiomas,
o que não era verdade. Ver [`AUDITORIA.md`](AUDITORIA.md), achado **F4**.

## 4. O que deliberadamente não está aqui

O código-fonte da aplicação EpidBot não é distribuído. O que é distribuído é a documentação
da arquitetura, a evidência agregada e o código que transforma essa evidência em cada tabela
relatada no manuscrito, de modo que a aritmética e as escolhas de agregação possam ser
verificadas sem acesso ao sistema em operação.
