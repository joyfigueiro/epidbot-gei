# 11. Análises complementares: o que está aqui e o manuscrito não usa

O repositório publica mais do que o manuscrito cita. Este documento lista o que é extra, por
que vale ter e para que não pode ser usado.

Versão em inglês: [`../EN/11_complementary_analyses.md`](../EN/11_complementary_analyses.md).

---

## 1. Por que publicar material extra

Três razões, em ordem de importância:

1. **Reversibilidade.** Quem discorda de uma escolha do manuscrito consegue ver o que os dados
   diriam sob outra leitura. `G11` é o exemplo mais claro: o rótulo pode estar errado, e o
   custo do erro é quantificado em vez de discutido.
2. **Perguntas de parecerista.** A maior parte do que segue responde a uma pergunta que um
   revisor cuidadoso faz depois das afirmações do manuscrito: quão concentrada é a atividade,
   o ritmo de uso parece ferramenta de trabalho ou demonstração, o que exatamente dá errado
   para os usuários.
3. **Honestidade sobre escopo.** Alguns números tornam os limites da evidência mais nítidos do
   que o texto do manuscrito consegue, porque o texto precisa continuar legível.

## 2. Os oito itens complementares

### 2.1 Ritmo semanal (`derived/weekday_rhythm.csv`)

Ter 20,9%, Seg 17,8%, Qui 16,4%, Qua 16,3%, Sex 14,5%, Sáb 8,2%, Dom 5,9%. O fim de semana
soma 14,1% das mensagens.

**Leitura.** A ferramenta é usada durante a semana de trabalho, mas um sétimo do tráfego é de
fim de semana. Para um serviço de epidemiologia isso é um fato operacional relevante —
perguntas de surto não esperam segunda-feira — e ele não aparece em nenhuma legenda de figura
do manuscrito.

### 2.2 Concentração (`derived/concentration.csv`)

As dez contas mais ativas produziram 39,9% das mensagens sendo 4,2% das contas ativas (2.779 de
6.967). Na extração anterior, 39,8% e 4,3%.

**Leitura.** Cauda longa, e estável entre dois retratos com duas semanas de diferença. A
estabilidade é a parte que carrega informação; um retrato único não distinguiria cauda longa de
uma semana atarefada.

### 2.3 Reconciliação de snapshots (`derived/snapshot_reconciliation.csv`)

Quatro extrações: S1 e S2 idênticas na mesma janela, S3 acrescentando 273 mensagens e 26
perguntas com a janela estendida, S4 acrescentando 6 mensagens e 1 pergunta na mesma janela da
S3.

**Leitura.** A diferença S3 → S4 é a informativa: mesma janela, seis mensagens a mais. É assim
que registros retroalimentados se parecem, e é por isso que cada número publicado carrega uma
data de extração.

### 2.4 Profundidade de composição (`derived/composition_depth.csv`)

82 / 36 / 19 / 4 pedidos com uma / duas / três / quatro áreas; média 1,61.

**Leitura.** A distribuição, e não apenas a participação multiárea, é o argumento: 41,8%
combinam áreas, e a moda continua sendo uma área só. Um arcabouço que sempre combinasse
capacidades seria tão implausível quanto um que nunca combinasse.

### 2.5 Dimensões de evidência (`derived/evidence_dimensions.csv`)

37,6% dos pedidos nomeiam ao menos uma fonte de dados, 4,3% nomeiam duas ou mais, 4,3% pedem
integração interdomínios explícita, e **43,0% dependem de contexto conversacional prévio**.

**Leitura.** A cifra de déiticos é a que um benchmark perderia: quase metade dos pedidos só é
interpretável dentro de uma conversa. Qualquer avaliação construída sobre perguntas de turno
único está medindo outro sistema.

### 2.6 Prevalência de todos os códigos (`derived/all_code_prevalence.csv`)

Sobre os 186 completos: `S` 66 (35,5%), `V` 59 (31,7%), `I` 58 (31,2%), `A` 49 (26,3%), `K` 41
(22,0%), `M` 25 (13,4%), `X` 6 (3,2%).

**Leitura.** Os mesmos dados no outro denominador. Serve para verificar que a escolha de 141 não
fabrica o padrão: não fabrica, a ordenação muda apenas ligeiramente.

### 2.7 Interno versus externo (`derived/internal_external.csv`)

43 pedidos internos (23,1%) contra 143 externos (76,9%). `S` é maior no interno (41,9%) do que
no externo (33,6%); `M` é maior no interno (18,6% vs 11,9%).

**Leitura.** A equipe interna usa a plataforma como instrumento de desenvolvimento, e é
exatamente por isso que a atividade interna não pode ser apresentada como adoção — e por isso a
circularidade de escrever este manuscrito com esta plataforma é divulgada, não escondida.

### 2.8 Sensibilidade do `G11`

Se o menor grupo (`G11`, uma conta, dez mensagens, zero perguntas) fosse reclassificado de
interno para externo: o segmento `internal_test` cairia de 2 grupos / 186 sessões / 3.116
mensagens para 1 / 185 / 3.106, e sua participação nas mensagens da plataforma de 44,73% para
44,58%. **Nenhum número do manuscrito se move**, porque `G11` não contribuiu com nenhum prompt
codificado. Derivação completa em
[`../section_04_deployment_and_use/methodology/G11_CLASSIFICATION_INCERTEZA.md`](../section_04_deployment_and_use/methodology/G11_CLASSIFICATION_INCERTEZA.md).

## 3. As figuras legadas

`figures/audit/fig1`–`fig10` são dez figuras de um rascunho anterior, mantidas e declaradas
`not_used` em vez de apagadas. Não são alternativas às figuras correntes e não devem ser
citadas; estão ali para que se veja o que foi publicado antes.

## 4. O que nada disso sustenta

Nenhum dos itens acima é medida de desempenho. Eles caracterizam **demanda, volume e atrito** —
o que as pessoas pediram e o que atrapalhou. Não dizem nada sobre se as análises produzidas
estavam corretas, nem sobre se a plataforma mudou uma decisão de saúde pública. O próprio texto
do repositório é explícito que a análise não é uma avaliação controlada, e acrescentar material
não muda isso.
