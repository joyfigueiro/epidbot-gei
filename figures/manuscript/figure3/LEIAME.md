# Figura 3 — captura de tela de uma investigação real

**Situação: o arquivo da imagem ainda não foi depositado.** Esta pasta guarda o registro
de proveniência; ela ainda não contém a figura. Nada aqui é gerado por código, e nenhum
arquivo foi substituído pelo original.

Versão em inglês: [README.md](README.md).

---

## 1. O que é a Figura 3

A Figura 3 do manuscrito mostra o plano analítico de tarefas produzido pelo EpidBot para
o pedido

> *"What is the dengue forecast for Rio de Janeiro in December 2026?"*

O plano contém seis tarefas — recuperar os dados de vigilância do InfoDengue, inspecionar
a estrutura e a cobertura do conjunto, construir uma série mensal de casos, ajustar e
fazer backtesting de um modelo de previsão, produzir um gráfico de leque da previsão e
relatar a projeção com incerteza — junto com o status de execução de cada uma e o
indicador de progresso geral.

## 2. Por que não é gerada por código

As Figuras 1 e 2 são construídas por `../src/gei_figures.py`: são diagramas, e o script
que os desenha está arquivado. **A Figura 3 é uma captura da interface em operação** — uma
imagem raster dos pixels que um navegador renderizou em um determinado momento. Três
propriedades decorrem disso:

1. Ela **não pode ser regenerada** a partir deste repositório. Repetir o mesmo pedido hoje
   produziria um plano *diferente*, porque o orquestrador é não determinístico
   (manuscrito, Seção 3.4). Uma "reconstrução" redesenhada seria uma figura fabricada, não
   uma captura, e por isso não é produzida.
2. Ela é **evidência de um evento específico**, não ilustração de uma afirmação geral. Seu
   valor é mostrar um plano real de uma sessão real.
3. Ela carrega **mais contexto do que um diagrama**: a interface ao redor e, portanto,
   potencialmente o nome da conta, o grupo de trabalho, um carimbo de data ou um avatar. É
   por isso que a captura precisa ser conferida antes de ser publicada, e não depois.

## 3. O que precisa ser depositado

| Requisito | Razão |
| --- | --- |
| PNG sem perdas, na resolução nativa da captura (sem reamostragem, sem JPEG) | o texto da captura é o conteúdo; artefatos de JPEG o tornam ilegível em tamanho de impressão |
| Nome de arquivo `fig3_task_plan_screenshot.png` | o nome declara o que o objeto é, de modo que nunca seja confundido com um diagrama gerado |
| As seis tarefas e seus status totalmente visíveis, nada cortado | a afirmação da figura é a composição do plano |
| Nome de conta, e-mail, rótulo de grupo, avatar ou token cortados ou mascarados | política de pseudonimização que governa o resto do repositório |
| Registro de uma linha com a data da captura e a versão da plataforma | sem isso a captura não pode ser datada, e uma captura não datada de uma interface não determinística é inutilizável como evidência |

## 4. Restrição de legenda

A legenda precisa dizer que a figura é uma captura de tela de uma sessão real. Um leitor
que suponha que ela foi desenhada a partir da arquitetura lerá as seis tarefas como um
fluxo de trabalho projetado, que é exatamente a leitura que o manuscrito rejeita: o plano
é gerado por investigação e pode ser revisado durante a execução (Seção 3.3).

## 5. Item aberto

Enquanto o arquivo não for depositado, esta pasta documenta a lacuna em vez de escondê-la.
A auditoria registra isso como achado **F6** em [`../../../PT/AUDITORIA.md`](../../../PT/AUDITORIA.md).
