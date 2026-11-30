## SubMinder

Aplicação web para gerenciar assinaturas (streaming, música, nuvem, etc.): cadastro de serviços,
valor, ciclo de cobrança e a próxima data de pagamento, com o total gasto por mês e por ano.

Projeto da disciplina **DIM0510 — Processos de Software** (2026.2), do Bacharelado em Engenharia de
Software da UFRN, ministrada pelo Prof. Dr. Fernando Marques Figueira Filho.

## Funcionalidades (MVP)

| Fluxo | O que faz |
| --- | --- |
| Cadastro e login | Conta com e-mail e senha; autenticação por JWT |
| Painel | Total mensal, projeção anual e contagem de assinaturas |
| Assinaturas | Adicionar, editar e excluir serviços (nome, preço, ciclo, próxima cobrança) |
| Próxima cobrança | Avança sozinha quando a data vence, mantendo o dia-âncora (31/01 → 28/02 → 31/03) |
| Ordenação | Lista por nome ou por data de cobrança |
| Gráfico | Distribuição do gasto por serviço, mensal ou anual |
| API | Documentação interativa em `/swagger-ui/index.html` |

## Stack

- **Java 25** + **Spring Boot 4.1** (Web MVC, Data JPA, Security, Validation, Actuator)
- **PostgreSQL 17**
- Frontend em **HTML, CSS e JavaScript** (sem framework), servido pela própria aplicação
- **Docker** + **Docker Compose**
- Qualidade: **Spotless** (google-java-format AOSP) e **Checkstyle** na fase `verify`

## Como rodar a aplicação

### 1) Configure as variáveis de ambiente
Crie uma cópia do arquivo `.env.example` e renomeie para `.env`:

```bash
cp .env.example .env
```

Depois, gere uma chave JWT forte e substitua o valor de `JWT_SECRET` no arquivo `.env`.

Exemplo de geração no Linux/macOS:

```bash
openssl rand -base64 64
```

Ou em Python:

```bash
python -c "import secrets; print(secrets.token_urlsafe(64))"
```

### 2) Suba o banco de dados e a aplicação
No diretório do projeto:

```bash
docker compose up -d --build
```

### 3) Acesse a API
A aplicação Spring Boot fica disponível em:

```text
http://localhost:8080
```

O frontend de login e criação de conta também fica disponível no mesmo endereço.
Depois de entrar ou criar uma conta, você será redirecionado para uma página inicial
temporária, que será implementada em uma atualização futura.

O PostgreSQL fica em:

```text
localhost:5432
```

## Pipeline

O workflow `.github/workflows/ci.yml` roda em **todo push** e em **todo pull request para a `main`**:

| Job | O que verifica |
| --- | --- |
| **Build, testes e lint** | `mvn clean test` (com PostgreSQL de serviço), `spotless:check` e `checkstyle:check` |

## Documentação da sprint 2

- [`docs/retrospectiva-02.md`](docs/retrospectiva-02.md) — retrospectiva final (ações da Sprint 1 conferidas)
- [`docs/metricas-02.md`](docs/metricas-02.md) — métricas DORA, com o método de coleta e a interpretação
- [`docs/fluxo-de-valor.md`](docs/fluxo-de-valor.md) — mapeamento do fluxo de valor, gargalo e melhoria
- [`docs/uso-de-ia.md`](docs/uso-de-ia.md) — registro do uso de IA na sprint
- [`scripts/metricas-dora.py`](scripts/metricas-dora.py) — script que reproduz os números do relatório

## Equipe

**Nome do Grupo:** AJ Spring

| Nome | Matrícula | Usuário do GitHub |
| --- | --- | --- |
| André Lucas Gonçalves Gomes | 20240019775 | [AndreGGomes](https://github.com/AndreGGomes) |
| Jorge William Câmara Sales | 20210050012 | [Jorgelino328](https://github.com/Jorgelino328) |

- **Coorte de apresentação:** B
- **Integração com outras matérias:** N/A
- **Quadro no GitHub Projects:** [Subminder Kanban](https://github.com/users/AndreGGomes/projects/1)

## Vídeos

- **Sprint 0:** https://youtu.be/r4zvOKh_s_g
- **Sprint 1:** https://youtu.be/Jmv_JQGDh0A
- **Sprint 2:** <!-- preencher com o link do vídeo -->
 
## Licença

Material licenciado sob [CC BY-NC-SA 4.0](LICENSE) (Creative Commons
Atribuição-NãoComercial-CompartilhaIgual 4.0 Internacional).
