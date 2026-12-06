# Namespace dos IDs de claims: por que os prefixos são `C3`, `C4` e `C5`

**Decisão: os identificadores são mantidos, não renumerados.** Este documento explica o
que eles significam, para que ninguém precise adivinhar se `C5.1.1` se refere à Seção 5.

Versão em inglês: [`../EN/CLAIM_ID_NAMESPACE.md`](../EN/CLAIM_ID_NAMESPACE.md).

---

## 1. A regra

Um identificador de claim é um **crachá permanente**, não uma coordenada. Ele diz *esta é
a mesma afirmação que vimos acompanhando*, e precisa sobreviver à reorganização do
manuscrito. A coluna `subsection` ao lado é a coordenada, e essa *é* atualizada.

| Namespace | Referia-se a, no rascunho em que a matriz foi criada | Refere-se a, no manuscrito final |
| --- | --- | --- |
| `C3.*` | Seção 3 — GEI | **Seção 2** — Generalized Epidemic Intelligence |
| `C4.*` | Seção 4 — implementação | **Seção 3** — Implementation: EpidBot |
| `C5.*` | Seção 5 — em prática | **Seção 4** — Generalized Epidemic Intelligence in Practice |

O prefixo é, portanto, uma unidade maior do que o número atual da seção. Isso confunde
exatamente uma vez, e esta tabela é a solução.

## 2. Evidência de que a matriz é internamente consistente

- 46 linhas, todas no namespace `C5.*`.
- O valor de `subsection` de cada linha já está na numeração **atual**:
  `4.1` (12 linhas), `4.2` (12), `4.3` (12), `4.4` (10).
- 35 linhas trazem `previous_claim_id`, que é a trilha de auditoria dos identificadores
  anteriores. Renumerar o namespace quebraria essa cadeia: o `previous_claim_id` de uma
  claim renumerada apontaria para um identificador que não existe mais em lugar algum.

É por isso que a renumeração foi rejeitada. O custo é uma tabela explicativa; o benefício
é que a história de cada claim continua legível.

## 3. Como ler uma linha de claim

| Coluna | Significado |
| --- | --- |
| `claim_id` | crachá permanente. `C5.1.1` = região 4.1, claim 1, no namespace original |
| `subsection` | número de seção **atual** — confie nesta coluna para localização |
| `claim` | a afirmação como aparece (ou deveria aparecer) no manuscrito |
| `n` / `denominator` | a quantidade e do que ela é fração |
| `evidence_file` | o arquivo que produz o número |
| `script_or_function` | o código que o calcula a partir desse arquivo |
| `figure_or_table` | onde ele aparece |
| `material_set` | `article_main`, `article_supplementary`, `external_repository`, `complementary_evidence` |
| `status` | ver abaixo |
| `notes` | ressalvas, ambiguidades resolvidas e a razão de o número ser o que é |
| `previous_claim_id` | identificador anterior, quando a claim foi dividida, fundida ou renumerada |

### Vocabulário de status

| Status | Linhas | Significado |
| --- | --- | --- |
| `VERIFIED` | 32 | o repositório reproduz o número |
| `DEFINED` | 6 | o número está definido e é reportado, mas há ressalva de relato (por exemplo, "contas verificadas" não é subconjunto de contas ativas) |
| `MISSING` | 5 | o manuscrito deve dizer que a evidência não existe, e não pode sugerir que existe |
| `UNSUPPORTED` | 2 | uma cifra foi citada em rascunho anterior sem nada por trás (notadamente as `10.863` chamadas de ferramenta); não reinstalar |
| `RESOLVED` | 1 | ambiguidade agora resolvida; a nota registra a resolução |

## 4. O que mudou e o que não mudou

- **Não mudou:** nenhum identificador, nenhum `previous_claim_id`, nenhuma quantidade.
- **Mudou:** os documentos narrativos agora citam os números de seção atuais, e o
  namespace legado está documentado aqui em vez de ser carregado em silêncio.

## 5. Se a estrutura de seções mudar de novo

Não renumeire. Acrescente uma linha à tabela do §1 e siga. A única coisa que precisa ser
atualizada sempre é a coluna `subsection`, porque é a coordenada que o leitor usa para
achar a frase no PDF.
