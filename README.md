# API do Flow

API REST que liga o front-end React (`flow/`) ao banco PostgreSQL do projeto.
Feita em Python com Flask e SQL puro (psycopg), sem ORM.

## Como a API está organizada

Cada requisição atravessa três camadas, e cada camada tem uma única
responsabilidade:

```
Front-end (React)
      │  HTTP + JSON
      ▼
rotas/         recebe a requisição e devolve a resposta (nada de regra ou SQL)
      ▼
servicos/      valida os dados e aplica as regras de negócio
      ▼
repositorios/  executa o SQL
      ▼
PostgreSQL
```

| Arquivo | Responsabilidade |
| --- | --- |
| `app.py` | Monta a aplicação: CORS, banco, rotas e erros |
| `configuracao.py` | Lê as variáveis de ambiente |
| `constantes.py` | Valores fixos do domínio (colunas padrão, prioridades, limites) |
| `validadores.py` | Confere cada campo recebido |
| `serializadores.py` | Converte os registros do banco para o JSON que o front usa |
| `erros.py` | Erros da aplicação e sua resposta HTTP |
| `banco/conexao.py` | Pool de conexões e transações |
| `banco/schema.sql` | Estrutura das tabelas |

Os nomes dos campos no JSON (`title`, `description`, `priority`, `dueDate`,
`column`) são os mesmos que o front já usava no `localStorage`, então os
componentes não precisam mudar.

## Rotas

| Método | Rota | O que faz | Requisito |
| --- | --- | --- | --- |
| GET | `/api/quadro` | Colunas e tarefas em uma única requisição | RF02, RF05 |
| POST | `/api/quadro/reiniciar` | Apaga tudo e recria as colunas padrão | — |
| GET | `/api/colunas` | Lista as colunas em ordem | RF05 |
| POST | `/api/colunas` | Cria uma coluna | RF05 |
| GET | `/api/tarefas` | Lista as tarefas (`?column=id` filtra por coluna) | RF02 |
| GET | `/api/tarefas/<id>` | Busca uma tarefa | RF02 |
| POST | `/api/tarefas` | Cadastra uma tarefa | RF01, RF07, RF08 |
| PATCH | `/api/tarefas/<id>` | Edita os campos enviados | RF03, RF07, RF08 |
| PATCH | `/api/tarefas/<id>/mover` | Move para outra coluna ou posição | RF06 |
| DELETE | `/api/tarefas/<id>` | Exclui uma tarefa | RF04 |

### Exemplos

Cadastrar tarefa — só `title` é obrigatório:

```http
POST /api/tarefas
{ "title": "Entregar relatório", "description": "Versão final",
  "priority": "alta", "dueDate": "2026-12-01" }
```

```json
{ "id": "card-3f2a…", "title": "Entregar relatório", "description": "Versão final",
  "priority": "alta", "dueDate": "2026-12-01", "column": "todo", "position": 0 }
```

Mover tarefa — sem `position`, ela vai para o fim da coluna:

```http
PATCH /api/tarefas/card-3f2a…/mover
{ "column": "doing", "position": 0 }
```

### Erros

Todo erro volta em JSON no formato `{ "erro": "mensagem" }`.

| Código | Quando |
| --- | --- |
| 400 | Dado inválido (título vazio, prioridade ou data inválida…) |
| 404 | Tarefa ou coluna não encontrada |
| 500 | Falha inesperada no servidor |

## Como rodar

Requisitos: Python 3.11+ e um PostgreSQL (local ou Supabase).

```bash
cd api
python -m venv .venv
.venv\Scripts\activate          # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt

copy .env.example .env          # Windows  (Linux/macOS: cp .env.example .env)
# edite o .env e preencha DATABASE_URL

flask criar-banco               # cria as tabelas e as colunas padrão
flask run                       # API em http://localhost:5000
```

`flask criar-banco` pode ser executado em um banco que já foi criado com o
script `Banco Projeto de Extensão.sql`: ele não apaga nem duplica nada.

## Testes

Os testes rodam contra um PostgreSQL de verdade e **apagam os dados do banco
usado**. Por isso leem uma variável separada, `DATABASE_URL_TESTE`, que deve
apontar para um banco só de testes.

```bash
pip install -r requirements-dev.txt
pytest
```

## Publicação (Render + Supabase)

- **Build command:** `pip install -r requirements.txt`
- **Start command:** `gunicorn "app:criar_app()"`
- **Variáveis de ambiente:** `DATABASE_URL` (string de conexão do Supabase) e
  `ORIGENS_PERMITIDAS` (endereço do front publicado).

No front, defina `VITE_URL_API` com o endereço da API publicada
(ex.: `https://sua-api.onrender.com/api`).
