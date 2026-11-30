# Uso de IA — Sprint 2

Registro do que foi feito com apoio de IA generativa (assistentes de código) durante a sprint. Cada linha aponta para a evidência no repositório — commit, PR ou arquivo. A dupla revisa e complementa este registro ao final da sprint.

## Onde a IA ajudou

| Data | Tarefa | Evidência | O que a IA fez |
| --- | --- | --- | --- |
| 01/11 | Configurar formatação e análise estática | PR #30 (`b68498a`, `21b9502`) | Propôs a configuração do Spotless (google-java-format AOSP) e do Checkstyle no `pom.xml`, ligados à fase `verify` |
| 11/11 | Criar o workflow de CI | PR #33 (`1d5e530`, `431c318`) | Montou o workflow com serviço de PostgreSQL, health check do banco e variáveis de ambiente de teste |
| 14/11 | Corrigir um elemento ausente no formulário | PR #32 (`c5f370a`) | Ajudou a localizar o campo `form-message` que faltava no HTML |
| 28–29/11 | Estruturar a revisão dos PRs | PRs #39 e #42 | Apoiou a escrever os cenários de teste manual e a apontar inconsistências de UX (o toggle de ordenação) |
| 29/11 | Corrigir a regra de avanço da data de cobrança | PR #42 (`f354f73`, `d399037`) | Propôs a âncora de dia (`billing_day`) com `min(âncora, dias do mês)`, o avanço na leitura/criação/edição e a normalização nos dois sentidos |
| 29/11 | Medir o processo | `scripts/metricas-dora.py`, `docs/metricas-02.md`, `docs/fluxo-de-valor.md` | Ajudou a transformar o histórico de PRs, revisões e execuções do CI em tabelas e números reprodutíveis |

## Onde a IA atrapalhou

| Situação | Evidência | O que aconteceu | O que fizemos |
| --- | --- | --- | --- |
| Primeira versão da correção de datas | PR #42 | A regra só empurrava a data para frente; não voltava quando o relógio do computador era corrigido, e o formulário aceitava datas passadas | A revisão do PR testou com o calendário alterado e pediu mudanças; a segunda versão normaliza nos dois sentidos e bloqueia datas passadas no front e no back |
| Pipeline sem lint explícito e sem imagem | PR #33 | A primeira versão do workflow rodava só `mvn verify` e apenas em push para a `main` | O workflow foi reescrito para rodar em todo push e PR, com passos separados de build/testes, Spotless, Checkstyle e build da imagem |

## O que faríamos diferente

Ler com o dobro de cuidado as sugestões da IA antes de aplicá-las. Em alguns momentos, o código ou a configuração pareciam corretos à primeira vista, mas deixavam passar casos de borda da nossa regra de negócio (como o retorno de datas no PR #42) ou não batiam exatamente com a estrutura esperada pelo projeto (como os gatilhos iniciais do workflow no PR #33).

## Declaração

Todo código e texto gerado com apoio de IA passou por revisão da dupla antes do merge, com CI verde e revisão cruzada nos PRs #39 e #42. O registro acima cobre as tarefas em que a IA foi usada de forma deliberada; ajustes pequenos de digitação e formatação não foram listados.