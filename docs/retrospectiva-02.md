# Retrospectiva da Sprint 2 (Final)

**Período:** 01/11/2026 a 30/11/2026 · **Fontes dos dados:** `scripts/metricas-dora.py`, [`metricas-02.md`](metricas-02.md) e [`fluxo-de-valor.md`](fluxo-de-valor.md).

## 1. Balanço das Ações da Sprint 1

| Ação combinada | Prazo | Status | O que aconteceu na prática |
| --- | --- | --- | --- |
| **1. Registrar resumo das decisões verbais nos PRs** | Ao longo da Sprint 2 | **Parcial** | A qualidade subiu bastante: PRs como o #39 (`CHANGES_REQUESTED` detalhando o problema do toggle) e o #42 (roteiro de teste alterando o relógio do sistema) tiveram boas revisões. Porém, o script de métricas acusou `reviews: []` nos PRs #32, #36 e #40 — embora, abrindo a página de cada um no GitHub, constem comentários e aprovação do outro integrante normalmente. |
| **2. Reservar horários fixos de foco e pareamento** | Final da Sprint 2 | **Não cumprida** | Não há registro no repositório e a distribuição de commits mostra o mesmo padrão da Sprint 1: 44% do volume (11 de 25 commits) concentrou-se na semana 48, com metade dos merges ocorrendo em 28 e 29/11. |
| **3. Meta mínima de uma entrega funcional por semana** | Ao longo da Sprint 2 | **Total (4/4 semanas)** | Tivemos merges nas semanas 45 (1), 46 (2), 47 (1) e 48 (4), a primeira semana (W44) passou zerada, visto que a sprint começou oficialmente no domingo 01/11, que ainda é contabilizado como W44. |

Em resumo: melhoramos a documentação dentro das revisões quando elas são registradas formalmente, mas o ritmo de desenvolvimento seguiu concentrado na reta final da sprint.

## 2. Evolução do Processo (Sprint 1 vs. Sprint 2)

| Indicador | Sprint 1 (até 19/10) | Sprint 2 (01/11 a 30/11) |
| --- | --- | --- |
| **Entregas** | 4 cartões concluídos | **8 merges na `main`** |
| **Lead time mediano** | ~12 dias (estimado pelo quadro) | **2,4 dias** (1º commit → merge) |
| **Lead time médio** | Não medido | **4,2 dias** (máx. 11,5 dias) |
| **Tempo ativo de trabalho** | ~1 dia | **30–79 min por item** (sessões de commit) |
| **Eficiência de fluxo** | Não medida | **Mediana de 0,9%** (média de 9,3%) |
| **Espera por revisão (mediana)** | Não medida (feita em call) | **2,3 dias** (máx. 7,9 dias) |
| **PRs sem revisão na API** | Não contabilizado | **3 de 8 (38%)** — divergência visual vs. API |
| **CI** | Inexistente | **19 execuções (17 verdes)**, mediana de 50 s |
| **Implantação** | Manual, sem validação | Merge na `main` (com proteção de branch)|

O maior avanço técnico foi estruturar o pipeline de CI (build, testes e lint) rodando rápido e estável. Já o gargalo do fluxo continua sendo o tempo de espera: o desenvolvimento ativo de cada tarefa leva cerca de uma hora, mas os PRs ficam aguardando revisão por mais de dois dias na mediana.

Embora a API do github tenha respondido que 3 PRs tiveram o merge realizado sem aprovação, pode-se ver nas proprias PRs que todas as 3 foram revisadas, comentadas e corrigidas quando necessário. Não sabemos ao certo a motivação da discrepancia do observado no site com a resposta da API.

## 3. O Uso de IA no Desenvolvimento

O detalhamento completo está em [`uso-de-ia.md`](uso-de-ia.md). Na prática, a IA funcionou como acelerador técnico, mas exigiu validação constante:

- **Onde ajudou:** agilidade para configurar o Spotless/Checkstyle (PR #30), estruturar o workflow inicial de CI (PR #33), corrigir a lógica da âncora de cobrança (PR #42) e gerar o script de extração das métricas.
- **Onde exigiu ajustes:** as primeiras versões geradas vinham incompletas para o nosso contexto — como o cálculo de datas no PR #42, que inicialmente não bloqueava datas passadas no formulário.
- **Aprendizado:** usar a IA para gerar a estrutura base economiza tempo, mas precisamos ler as sugestões com o dobro de cuidado e validar os casos de borda antes de aplicar.

## 4. Fatos da Sprint

1. **Acúmulo na reta final:** das 8 entregas integradas, 4 aconteceram nos dias 28 e 29/11. A primeira semana da sprint não teve nenhum merge.
2. **A espera por revisão domina o lead time:** o tempo mediano de espera até a revisão foi de 2,3 dias (chegando a 7,9 dias nos dois piores casos), o que representa quase a totalidade do lead time dos itens.
3. **Divergência no registro de revisões:** os PRs #32, #36 e #40 aparecem com `reviews: []` na extração via script/API, mesmo tendo sido devidamente revisados, comentados e aprovados pelo colega na interface web do GitHub. Ainda não identificamos o motivo técnico dessa inconsistência (possível diferença entre comentário simples na timeline e aprovação formal via *Files changed*).
4. **Pipeline rápido e proteção pendente:** o CI responde em ~50 segundos e não teve falhas na `main`. O bug de data passada no PR #42 foi pego nos testes manuais (alterando o relógio do sistema), já que a suíte automatizada ainda cobre apenas o carregamento de contexto. Além disso, o PR #34 (`test/quebrando-CI`) já está aberto com falha proposital para validar o bloqueio, faltando apenas ativar a regra de *branch protection* na `main`.

## 5. Causas (5 Porquês) — Espera por Revisão

1. *Por que o lead time mediano é de 2,4 dias se o código leva menos de 1 hora para ser escrito?* Porque os PRs ficam parados aguardando revisão.
2. *Por que demoram tanto para serem revisados?* Porque a alta demanda de outras disciplinas, com provas e trabalhos de entrega urgente, consumiu a maior parte da nossa rotina semanal.
3. *Por que essa demanda atrasou tanto o fluxo de revisão?* Porque mantivemos o hábito de revisar em conjunto via call no Discord, o que exigia que ambos tivessem tempo livre simultaneamente em meio às entregas urgentes da faculdade.
4. *Por que não adaptamos o processo diante da falta de horários em comum?* Porque não definimos um SLA (prazo máximo) para revisão assíncrona no GitHub nem estabelecemos uma rotação de responsável para revisar sem depender de chamada síncrona.
5. *Por que a falta de revisão formal não impediu as entregas?* Porque o acordo entre a dupla apenas atrasou a integração enquanto aguardávamos um ao outro — sem bloquear tecnicamente o fluxo, embora tenha reduzido nossa eficiência de fluxo para 0,9%.

## 6. Revisão do Acordo de Processo

- **Revisão de código:** passa a ser feita de forma assíncrona diretamente pelo botão *Review changes* do GitHub (garantindo o registro oficial na API), deixando calls no Discord apenas para dúvidas pontuais de arquitetura.
- **Testes:** um merge só pode ser feito após o build e o lint do código.
- **Proteção da branch:** ativação imediata da *branch protection* na `main` exigindo CI verde e 1 aprovação, validando o bloqueio com o PR #34.