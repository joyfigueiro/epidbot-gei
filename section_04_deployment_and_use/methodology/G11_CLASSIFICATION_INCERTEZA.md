# G11 — incerteza de classificação e o que uma reclassificação mudaria

**Situação: não resolvida, deliberadamente mantida.** Esta nota não reclassifica nada.
Ela registra por que a classificação não pode ser decidida com o material disponível e
quantifica as consequências de cada desfecho possível, para que o custo de errar seja
conhecido de antemão.

---

## 1. A observação

`data/usage_by_group.csv` tem doze linhas. Uma delas é:

| group_id | segment | users_band | active_users | sessions | messages | user_questions | período |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `G11` | `internal_test` | `1-2` | omitido | 1 | 10 | 0 | 2026-09-09 → 2026-09-21 |

Três fatos estão estabelecidos pelo arquivo: uma a duas contas, uma única sessão, dez
mensagens e **zero perguntas registradas**. O quarto fato — o de que o grupo é *interno* —
é um rótulo, não uma observação. Nada neste repositório estabelece que a conta pertence à
equipe do projeto e não a um usuário externo que abriu uma sessão durante a janela do
piloto.

Os relatórios administrativos de uso listam esse grupo pelo próprio nome naquela janela,
mas os nomes de grupo foram pseudonimizados antes da publicação e o mapeamento não está,
de propósito, no repositório. O rótulo, portanto, não pode ser conferido aqui. Ele poderia
ser conferido na chave interna pela autora correspondente, e é isso que esta nota pede.

## 2. Três desfechos possíveis e seu custo

Todas as alternativas são calculadas a partir de `data/usage_by_group.csv`, de modo que
cada uma pode ser re-derivada.

| Desfecho | O que muda | O que não muda |
| --- | --- | --- |
| **A. Manter `internal_test`** (situação atual) | nada | — |
| **B. Reclassificar como contexto externo** | o segmento `internal_test` cai de 2 grupos / 186 sessões / 3.116 mensagens / 507 perguntas para **1 grupo / 185 sessões / 3.106 mensagens / 507 perguntas**; a participação desse segmento nas mensagens da plataforma cai de **44,73% para 44,58%**; o número de segmentos internos nomeados cai de dois para um | todo resultado em nível de prompt (abaixo) |
| **C. Tratar como não agrupado / remover a linha** | os totais da plataforma não mudam, porque as linhas de grupo **não são aditivas**: as doze linhas somam 906 sessões e 10.937 mensagens contra totais de plataforma de 667 e 6.967, e a diferença é a dupla contagem de contas que pertencem a mais de um grupo | todo resultado em nível de prompt |

## 3. O que uma reclassificação não pode afetar

`G11` registra **zero perguntas**. O corpus codificado de 186 pedidos, o conjunto elegível
de 141, a distribuição de objetivos, a prevalência e a coocorrência de capacidades e o
perfil dos cinco contextos são todos construídos a partir de *prompts* codificados
individualmente, e não a partir de contagens de sessão. Um grupo que não contribuiu com
nenhum prompt não entra em nenhum deles.

Consequentemente, nenhum dos números usados na Seção 4 do manuscrito — 186, 141, 36, 9,
56, 52, 21, 14, 59, 57, 49, 38, 24, 82, 36, 19, 4, 1,61, nem os tamanhos de contexto
33 / 37 / 29 / 17 / 25 — depende de como `G11` está rotulado. O pior caso de um rótulo
errado fica restrito a duas afirmações descritivas: a frase sobre doze grupos e sua
decomposição por segmento, e a divisão interno versus externo no nível de *sessão* (que o
manuscrito não relata).

## 4. A limitação mais ampla que isso expõe

Os rótulos de contexto no corpus codificado são *rótulos codificados, não instituições
verificadas* — o manuscrito diz isso explicitamente (Seção 4.1). `G11` é a menor
instância de um ponto geral: a pertença a grupo é atribuída pelas equipes que operam a
plataforma, e o repositório a herda sem poder verificá-la. A mitigação já em vigor é que
nenhuma atribuição institucional ou geográfica é publicada em lugar algum, e é por isso
que o rótulo pode estar errado sem que o manuscrito esteja.

## 5. O que resolveria

Uma destas: (i) a autora correspondente confirma a titularidade da conta na chave interna;
(ii) o registro bruto da sessão de 2026-09-09 a 2026-09-21 é inspecionado para verificar se
o conteúdo é um roteiro de teste; (iii) a linha passa a ser reportada com um valor
explícito `segment = unverified`, em vez de `internal_test`. Até que uma delas aconteça, o
rótulo permanece como está, e esta nota registra a incerteza em vez de resolvê-la por
suposição.
