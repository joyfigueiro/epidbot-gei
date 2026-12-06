# 08. Como a evidência da Seção 4 foi construída

Expande as **Seções 4.1–4.3** como relato de métodos. A versão curta: esta é uma análise
observacional e descritiva do próprio registro de uma plataforma em operação, codificada em
uma única passada, com amostra não probabilística. O resto deste documento explica quanto
isso custa.

Versão em inglês: [`../EN/08_methods.md`](../EN/08_methods.md).

---

## 1. Unidades de contagem, definidas uma vez

| Unidade | Definição | Consequência |
| --- | --- | --- |
| **Conta** | um cadastro na plataforma | uma pessoa pode ter várias; não é contagem de pessoas |
| **Conta ativa** | conta com ao menos uma interação dentro da janela | exclui cadastros silenciosos |
| **Sessão** | uma conversa | não é tarefa nem investigação |
| **Mensagem** | um turno de usuário ou de assistente | os dois papéis contados juntos |
| **Pergunta de usuário** | a contagem reportada pelo registro administrativo | não é re-derivada pelas autoras |
| **Pedido codificado** | uma entrada do corpus de 186 linhas, lida e codificada individualmente | **não** é pergunta, **não** é sessão: um pedido pode ocupar vários turnos |
| **Pedido elegível** | pedido que não é `OOS` nem `S` | o denominador 141 |

A relação 186 / 995 / 6.967 é a primeira coisa que se erra na leitura. Foram selecionados 186
pedidos a partir de 995 perguntas registradas em 6.967 mensagens; as demais análises usam os
186 ou seu subconjunto elegível de 141, nunca as 995.

## 2. A regra de elegibilidade

```
elegível  =  não (objective == "OOS")  e  não (caps == "S")
```

Aplicada às 186 linhas, produz 141. Dois detalhes importam:

1. `S` é código de **capacidade**, não de objetivo. Os 36 pedidos só-`S` carregam objetivos
   `META` (28) e `RES` (8). Escrever "36 pedidos META" está errado; o correto é "36 pedidos
   só-plataforma, dos quais 28 têm objetivo META".
2. Três pedidos carregam códigos GEI **e** `OOS`. Eles saem do conjunto elegível pelo
   objetivo. Excluí-los por "não ter capacidades" seria uma regra diferente, e errada.

A regra está implementada em
[`../section_04_deployment_and_use/scripts/reproduce_section4.py`](../section_04_deployment_and_use/scripts/reproduce_section4.py)
e reproduz exatamente cada marginal publicada — é isso que as dez verificações que passam
atestam.

## 3. Codificação

| Propriedade | O que foi feito | O que custa |
| --- | --- | --- |
| Passadas | **uma** passada de codificação assistida por LLM | sem concordância entre codificadores, sem kappa, sem segundo codificador |
| Códigos por pedido | um objetivo primário + quantos códigos de capacidade couberem | a distribuição de objetivos é partição; as participações de capacidade não são |
| Guia | reconstruído *depois* da codificação a partir do corpus, e arquivado como `03_epidemiological_requests/CODING_GUIDE.md` | o guia descreve a codificação que aconteceu, não a governou previamente |
| Amostragem | a regra de seleção dos 186 pedidos **não pôde ser recuperada** | a amostra é tratada como de conveniência; sem pesos, sem intervalos de confiança |

Por causa das duas últimas linhas a análise é **descritiva e não probabilística**. Cada
percentual da Seção 4 descreve o corpus codificado, não a população de pedidos, e nenhuma
afirmação inferencial é feita em lugar algum da seção. Isso não é uma ressalva acrescentada
pelo repositório: é o que o manuscrito declara.

## 4. O que foi medido indiretamente

O corpus é codificado tanto por conteúdo quanto por traços observáveis do texto:

| Dimensão | Definição | Valor |
| --- | --- | --- |
| Nomeia ao menos uma fonte de dados | o pedido menciona fonte ou conjunto | 70 de 186 (37,6%) |
| Nomeia duas ou mais fontes | — | 8 de 186 (4,3%) |
| Integração interdomínios explícita | pede combinar dados de domínios diferentes | 8 de 186 (4,3%) |
| Pedido dependente de artefato ou contexto | refere-se a algo produzido ou dito antes (`deictic`) | 80 de 186 (43,0%) |
| Pedido independente | autossuficiente | 106 de 186 (57,0%) |

Origem: `derived/evidence_dimensions.csv`. A coluna de déiticos importa mais do que parece: em
um sistema conversacional, 43% dos pedidos dependem de contexto prévio, que é exatamente a
propriedade que um benchmark sem estado não mediria.

## 5. O que a evidência não sustenta

| Não sustenta | Porque |
| --- | --- |
| Acurácia, efetividade, impacto | nada no registro mede desfechos |
| Uma taxa de falha | o atrito foi contado do que os usuários *disseram*, não do que quebrou |
| Adoção institucional | contextos são rótulos codificados; as associações foram arranjos de acesso, não adoções |
| Generalização para todos os usuários | amostra não probabilística de seleção desconhecida |
| Reproduzir as *investigações* | o log registra turnos, não chamadas de ferramenta, planos ou saídas |
| Distribuição geográfica | omitida na pseudonimização, por desenho |

## 6. Onde está o texto completo de métodos

O documento de trabalho com o detalhe por pasta é
[`../section_04_deployment_and_use/methodology/SECTION4_METHODS.md`](../section_04_deployment_and_use/methodology/SECTION4_METHODS.md)
(inglês). Três companheiros:

- [`CONSISTENCY_AUDIT.md`](../section_04_deployment_and_use/methodology/CONSISTENCY_AUDIT.md) —
  dezoito achados itemizados sobre o que reconcilia e o que não.
- [`PROVENANCE_REGISTER.md`](../section_04_deployment_and_use/methodology/PROVENANCE_REGISTER.md) —
  o que não pôde ser recuperado sobre como a evidência foi produzida.
- [`DISCLOSURE.md`](../section_04_deployment_and_use/methodology/DISCLOSURE.md) — o que é
  publicado sobre os usuários e o que é retido.
