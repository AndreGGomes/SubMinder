# Mapeamento de Fluxo de Valor — Sprint 2

**Período:** 01/11/2026 a 30/11/2026 · **Fonte:** datas de commits, Pull Requests, revisões e execuções do CI no GitHub, além do histórico local do `git`. **Horas corridas em UTC** (horário local = UTC−3).

## O fluxo real, da ideia até a integração

No SubMinder, consideramos um item concluído quando o **código entra na `main` com o CI verde** — não há ambiente de produção externo. O quadro (GitHub Projects) cobre as etapas iniciais de planejamento e execução; as demais ocorrem diretamente no GitHub e no pipeline de CI.

```mermaid
flowchart LR
    A["Backlog<br/>(sem dados no repo)"] --> B["Ready / In progress<br/>desenvolvimento local"]
    B -->|"1º commit"| C["PR aberto"]
    C --> D["Espera por revisão<br/>MEDIANA 2,3 d"]
    D --> E["Revisão + ajustes<br/>2/8 PRs com mudanças"]
    E --> F["Aprovação e merge<br/>média < 1 min"]
    F --> G["CI: build + testes + lint<br/>~50 s"]
    G -->|"merge na main"| H["Integrado<br/>(main verde)"]
```

### Etapas e tempos observados

| Etapa | Responsável | Como é medido | Tempo observado |
| --- | --- | --- | --- |
| **1. Backlog → Ready** | Dupla | Datas do cartão no Projects | **Não coletado** na Sprint 1 foi estimado em ~12 dias |
| **2. Desenvolvimento** | André / Jorge | Sessões de commit (`git`/`gh`) | 30–79 min por item (estimado; ver método abaixo) |
| **3. PR aberto → 1ª revisão** | Revisor | `createdAt` → `submittedAt` da 1ª revisão | Mediana de **2,3 d** (máx. 7,9 d) nos itens com registro formal na API |
| **4. Revisão → ajuste** | Autor | `submittedAt` → commit seguinte | 1,7 h (#39) e 19 min (#42) |
| **5. Aprovação → merge** | Revisor | `APPROVED` → `mergedAt` | Segundos (0–1 min) |
| **6. CI** | GitHub Actions | `createdAt` → `updatedAt` da execução | Mediana de **50 s** (mín. 45 s, máx. 74 s) |

## Exemplos concluídos, etapa por etapa

### #32 — "feat: adiciona frontend de login/cadastro" (Jorge)

| Etapa | Tempo | Fonte |
| --- | --- | --- |
| Desenvolvimento | ~60 min **estim.** (2 sessões de commit: 03/11 06:11 e 14/11 03:30) | `gh pr view 32 --json commits` |
| PR aberto → merge | **11,5 d** (03/11 06:22 → 14/11 17:58) | `createdAt` / `mergedAt` |
| Revisão | Revisado e aprovado na interface do GitHub (sem timestamp no endpoint `reviews` da API) | Timeline web do PR #32 |
| CI | 47 s | `gh run list` |
| **Lead time** | **11,5 d** | 1º commit → merge |
| **Eficiência de fluxo** | **0,4%** | 60 min ÷ 11,5 d |

### #39 — "Feature/assinaturas ordenadas por cobranca" (André)

| Etapa | Tempo | Fonte |
| --- | --- | --- |
| Desenvolvimento | ~60 min **estim.** (2 sessões: 20/11 19:06–19:20 e 28/11 18:38) | `gh pr view 39 --json commits` |
| PR aberto → 1ª revisão | **7,9 d** (20/11 19:23 → 28/11 16:57) | `createdAt` → `reviews[0].submittedAt` |
| Revisão → ajuste | **1,7 h** (16:57 → 18:38, após `CHANGES_REQUESTED`) | Revisão + commit `f1834f1` |
| Aprovação → merge | 7 s (22:13:43 → 22:13:50) | `reviews[1].submittedAt` → `mergedAt` |
| CI | 48 s + 60 s (duas execuções) | `gh run list` |
| **Lead time** | **8,1 d** | 1º commit → merge |
| **Eficiência de fluxo** | **0,5%** | 60 min ÷ 8,1 d |

### #42 — "corrige o avanço da data de cobrança" (André)

| Etapa | Tempo | Fonte |
| --- | --- | --- |
| Desenvolvimento | ~46 min **estim.** (1 sessão: 22:05–22:51) | `gh pr view 42 --json commits` |
| PR aberto → 1ª revisão | **26 min** (22:06 → 22:32, `CHANGES_REQUESTED`) | `createdAt` → `submittedAt` |
| Revisão → ajuste | **19 min** (22:32 → 22:51, commit `d399037`) | Revisão + commit |
| Aprovação → merge | 11 s (23:37:11 → 23:37:22) | `reviews[1].submittedAt` → `mergedAt` |
| CI | 49 s + 49 s | `gh run list` |
| **Lead time** | **1,5 h** | 1º commit → merge |
| **Eficiência de fluxo** | **50,3%** | 46 min ÷ 1,5 h |

### Como o tempo ativo foi estimado

Como o GitHub não registra horas trabalhadas, utilizamos as **sessões de commit** como proxy:

- Commits com intervalo de até **60 minutos** entre si formam uma mesma sessão de trabalho, medida entre o primeiro e o último commit do bloco;
- Cada sessão recebe o piso conservador de **30 minutos** para contemplar commits únicos ou isolados.

Enquanto o tempo ativo é uma estimativa, os tempos de fila e o *Lead Time* são medidos diretamente pelos timestamps do repositório (`python3 scripts/metricas-dora.py`).

## Lead time e eficiência de fluxo (todos os itens)

| PR | Lead time | Processamento estim. | Eficiência de fluxo |
| --- | --- | --- | --- |
| #30 | 10,4 h | 32 min | 5,1% |
| #33 | 2,3 d | 30 min | 0,9% |
| #32 | 11,5 d | 60 min | 0,4% |
| #36 | 2,6 d | 30 min | 0,8% |
| #38 | 7,9 d | 30 min | 0,3% |
| #39 | 8,1 d | 60 min | 0,5% |
| #40 | 8,1 h | 79 min | 16,1% |
| #42 | 1,5 h | 46 min | 50,3% |

**Eficiência média: 9,3% · mediana: 0,9%.**  
A média é elevada pelos dois itens fechados no mesmo dia (#40 e #42), enquanto a mediana reflete o comportamento típico da sprint: **mais de 99% do lead time corresponde a tempo de espera**.

## Gargalo identificado

> **Espera por revisão.** Nos PRs com timestamps de revisão capturados na API, a mediana entre abrir o PR e receber a primeira avaliação foi de **2,3 dias** (~55 h). Nos dois casos mais longos (#38 e #39), a espera chegou a **7,9 dias**, representando cerca de **98% do lead time** total de cada entrega.

O gargalo não está na velocidade de desenvolvimento nem na automação — o pipeline de CI leva ~50 segundos e o tempo ativo por item fica abaixo de 1h20. O atraso ocorre por **fila de disponibilidade**: como a dupla costumava revisar em conjunto via call no Discord em meio à carga de outras disciplinas, os PRs aguardavam janelas simultâneas livres e acabavam integrados em lote (4 dos 8 merges ocorreram entre 28 e 29/11).

## Melhoria proposta

| O que muda no processo | Como aplicar | Responsável | Meta esperada |
| --- | --- | --- | --- |
| **Revisão assíncrona com tempo limíte de 4 h úteis** | Ao abrir o PR, o autor sinaliza o colega; o revisor realiza a avaliação de forma assíncrona pelo fluxo formal (*Review changes*) no GitHub em até 4 h úteis, mantendo PRs menores (~200 linhas) e exigindo aprovação na proteção da `main`. | André e Jorge | Reduzir a mediana de **PR aberto → 1ª revisão** de 55 h para **≤ 4 h úteis** e elevar a eficiência de fluxo mediana de 0,9% para **≥ 25%** |

**Como verificar:** Caso houvesse uma nova sprint, executaria `python3 scripts/metricas-dora.py` para comparar as seções *Tempo de Espera da Mudança* e *Eficiência de Fluxo* com os resultados atuais.