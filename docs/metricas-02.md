# Métricas DORA e de Fluxo — Sprint 2

**Projeto:** SubMinder · **Período:** 01/11/2026 a 30/11/2026 (Sprint 2)
**Referência anterior:** até 19/10/2026 (Sprint 1) · **Fonte:** GitHub (PRs, revisões e execuções do CI) + histórico do `git`
**Fuso horário:** UTC (horário local = UTC−3) · durações em horas/dias corridos.

## Escopo e Definições

Como o SubMinder é executado localmente via Docker e não possui ambiente de produção externo, consideramos como entrega concluída a integração na branch principal:

> **Implantação = merge de um Pull Request na `main`.**

Pushes diretos em branches de trabalho, commits intermediários e execuções isoladas de CI não entram nessa contagem.

### Indicadores analisados

| Indicador | Base de dados na Sprint 2 | Como é extraído |
| --- | --- | --- |
| **Frequência de implantação** | 8 merges na `main` ao longo de 5 semanas | `gh pr list` (distribuição semanal) |
| **Tempo de espera da mudança (Lead Time)** | 8 PRs integrados | `gh pr view` + timestamps dos commits |
| **Taxa de retrabalho** | 8 PRs com avaliação formal na API | Revisões com `CHANGES_REQUESTED` |
| **Execuções do Pipeline (CI)** | 19 execuções do workflow | `gh run list` (duração e conclusão) |
| **Eficiência de fluxo** | 8 PRs (sessões de commit <= 60 min, mín. 30 min) | Intervalos entre commits e Lead Time total |

## Como Reproduzir

```bash
gh auth status
python3 scripts/metricas-dora.py --desde 2026-11-01 --ate 2026-11-30
python3 scripts/metricas-dora.py --desde 2026-09-01 --ate 2026-10-19   # Comparativo Sprint 1
```

---

## 1. Frequência de Implantação

**Definição:** quantidade de PRs integrados na `main` por semana ISO.
**Resultado:** **8 implantações em 5 semanas (média de 1,60 por semana).**

| Semana ISO | Período | Merges | PRs integrados |
| --- | --- | --- | --- |
| 2026-W44 | 26/10–01/11 (01/11 - início da sprint)| 0 | — |
| 2026-W45 | 02–08/11 | 1 | #30 |
| 2026-W46 | 09–15/11 | 2 | #33, #32 |
| 2026-W47 | 16–22/11 | 1 | #36 |
| 2026-W48 | 23–29/11 | 4 | #38, #39, #40, #42 |

- **Maior intervalo sem entrega:** 11,4 dias (entre os PRs #30 e #33).
- **Intervalo mediano entre merges:** 23,4 horas — indicando que, quando a dupla consegue janela de foco, as entregas saem em sequência curta.
- **Observação:** o workflow de CI foi introduzido em 11/11 (PR #33); o merge anterior (#30) não possui registro automático de pipeline.

---

## 2. Tempo de Espera da Mudança (Lead Time)

**Definição:** tempo decorrido entre o **primeiro commit** da branch do PR e o **merge** na `main`.

| PR | Autor | 1º Commit | Merge | Lead Time | PR aberto → Merge | Espera por revisão |
| --- | --- | --- | --- | --- | --- | --- |
| #30 | André (`AndreGGomes`) | 01/11 23:59 | 02/11 10:25 | 10,4 h | 9,9 h | 9,8 h |
| #33 | André (`AndreGGomes`) | 11/11 13:25 | 13/11 21:06 | 2,3 d | 2,3 d | 2,3 d |
| #32 | Jorge (`Jorgelino328`) | 03/11 06:11 | 14/11 17:58 | 11,5 d | 11,5 d | — *(sem registro API)* |
| #36 | Jorge (`Jorgelino328`) | 15/11 22:38 | 18/11 12:29 | 2,6 d | 2,6 d | — *(sem registro API)* |
| #38 | André (`AndreGGomes`) | 20/11 19:06 | 28/11 16:42 | 7,9 d | 7,9 d | 7,9 d |
| #39 | André (`AndreGGomes`) | 20/11 19:06 | 28/11 22:13 | 8,1 d | 8,1 d | 7,9 d |
| #40 | Jorge (`Jorgelino328`) | 29/11 13:33 | 29/11 21:40 | 8,1 h | 8,0 h | — *(sem registro API)* |
| #42 | André (`AndreGGomes`) | 29/11 22:05 | 29/11 23:37 | 1,5 h | 1,5 h | 26 min |

- **Resumo geral:** mediana de **2,4 dias (~58 h)** · média de 4,2 dias · mínimo de 1,5 h · máximo de 11,5 dias.

### Distribuição por semana

| Semana | Merges | Mediana | Mínimo | Máximo |
| --- | --- | --- | --- | --- |
| 2026-W45 | 1 | 10,4 h | 10,4 h | 10,4 h |
| 2026-W46 | 2 | 6,9 d | 2,3 d | 11,5 d |
| 2026-W47 | 1 | 2,6 d | 2,6 d | 2,6 d |
| 2026-W48 | 4 | 4,1 d | 1,5 h | 8,1 d |

- **Por autor:** André (`AndreGGomes`, 5 PRs) teve mediana de 2,3 dias; Jorge (`Jorgelino328`, 3 PRs) teve mediana de 2,6 dias. A espera é equivalente para ambos, refletindo a disponibilidade da dupla e não um gargalo individual.
- **Limitações da medida:** a contagem inicia no primeiro commit (não captura o tempo em que o cartão ficou parado em *Backlog*/*Ready*), e os PRs #38 e #39 compartilham um commit base (`193a141`).

---

## 3. Taxa de Retrabalho

**Definição:** proporção de PRs que receberam solicitação de ajustes (`CHANGES_REQUESTED`) antes da aprovação final.

- **PRs com ajustes solicitados:** **2 de 8 (25%)** — PRs #39 e #42 (ambos com 2 revisões registradas):

| PR | Lead Time | Espera por revisão | Ajuste solicitado na revisão |
| --- | --- | --- | --- |
| #39 | 8,1 d | 7,9 d | Substituir o toggle de ordenação por opções explícitas |
| #42 | 1,5 h | 26 min | Bloquear datas passadas no formulário e normalizar o cálculo nos dois sentidos |

---

## 4. Execuções do Pipeline (CI)

**Definição:** tempo total de execução e status do workflow `CI Pipeline` em eventos de `pull_request` e `push`.

- **Resumo das execuções:** **19 execuções** no período (17 com sucesso e 2 falhas em branches de trabalho: uma correção de configuração inicial em `feature/CI-workflow` e o teste proposital de bloqueio em `test/quebrando-CI`).
- **Duração:** mediana de **50 s** · média de 56 s · mínimo de 45 s · máximo de 74 s.
- **Estabilidade na `main`:** todas as 7 execuções de `push` na branch principal terminaram verdes (`success`).

---

## 5. Eficiência de Fluxo

**Definição:** razão entre o tempo ativo estimado de desenvolvimento (agrupando commits com intervalo de até 60 minutos em sessões de no mínimo 30 minutos) e o Lead Time total do PR.

| PR | Lead Time | Sessões | Tempo ativo estimado | Eficiência de fluxo |
| --- | --- | --- | --- | --- |
| #30 | 10,4 h | 1 | ~32 min | 5,1% |
| #33 | 2,3 d | 1 | ~30 min | 0,9% |
| #32 | 11,5 d | 2 | ~60 min | 0,4% |
| #36 | 2,6 d | 1 | ~30 min | 0,8% |
| #38 | 7,9 d | 1 | ~30 min | 0,3% |
| #39 | 8,1 d | 2 | ~60 min | 0,5% |
| #40 | 8,1 h | 2 | ~79 min | 16,1% |
| #42 | 1,5 h | 1 | ~46 min | 50,3% |

- **Resumo geral:** mediana de **0,9%** · média de **9,3%**.

---

## Interpretação dos Resultados

1. **Execução rápida, fila longa:** os PRs #30, #40 e #42 foram fechados entre 1,5 h e 10,4 h, e o tempo ativo estimado por tarefa fica entre 30 e 79 minutos. O CI também não atrasa o fluxo, com mediana de **50 segundos** em 19 execuções.
2. **A revisão concentra quase todo o Lead Time:** nos 5 PRs com revisão formal registrada na API, a espera mediana até a primeira avaliação foi de **2,3 dias** (chegando a 7,9 dias nos PRs #38 e #39), o que derruba a eficiência de fluxo mediana para **0,9%**. Nos PRs #32, #36 e #40, embora haja comentários e aprovação visíveis na página web do GitHub, o endpoint de revisões retorna vazio (`reviews: []`), indicando uso de comentários simples na timeline em vez do fluxo formal de *Review changes*.
3. **A revisão funciona quando aplicada:** os dois PRs que tiveram `CHANGES_REQUESTED` (#39 e #42) evitaram problemas de usabilidade e de regra de negócio antes do merge, mostrando valor real na revisão cruzada.
4. **Concentração na reta final:** metade dos merges (4 de 8) ocorreu na semana 48 (23–29/11), após a semana inicial sem entregas na `main`.
5. **Comparativo com a Sprint 1:** na primeira sprint houve 7 merges com mediana de 1,3 h e média de 2,9 dias. A mediana menor da Sprint 1 ocorreu porque vários PRs (#22, #24, #25) foram abertos e integrados no mesmo minuto no fechamento da entrega, sem passagem por revisão assíncrona.