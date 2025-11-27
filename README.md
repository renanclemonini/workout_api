# WorkOut API 🏋️

API REST para gerenciamento de atletas, categorias e centros de treinamento.

## 🚀 Tecnologias

- Python 3.12
- FastAPI
- SQLAlchemy 2.0 (async)
- PostgreSQL 11
- Alembic (migrations)
- Docker & Docker Compose
- Poetry

## 📋 Pré-requisitos

- Docker
- Docker Compose
- Git

## 🔧 Instalação e Execução

### 1. Clone o repositório
```bash
git clone https://github.com/renanclemonini/workout_api.git
cd workout_api
```

### 2. Suba a aplicação com Docker
```bash
# Build e inicia os containers (banco de dados + API)
# As migrations são executadas automaticamente no startup
docker-compose up --build
```

✅ **Pronto!** A aplicação já está rodando com o banco de dados configurado e tabelas criadas.

### 3. Acesse a aplicação

- **API Docs (Swagger)**: http://localhost:8000/docs
- **API ReDoc**: http://localhost:8000/redoc
- **API Base URL**: http://localhost:8000

## 🗄️ Banco de Dados

O PostgreSQL estará disponível em:
- **Host**: localhost
- **Porta**: 5433
- **Database**: workout
- **User**: workout
- **Password**: workout

## 📦 Comandos Úteis
```bash
# Ver logs da API em tempo real
docker-compose logs -f api

# Ver logs do banco de dados
docker-compose logs -f db

# Parar os containers
docker-compose down

# Parar e remover volumes (limpa o banco de dados)
docker-compose down -v

# Reiniciar (migrations rodam automaticamente)
docker-compose restart api

# Entrar no container da API
docker-compose exec api bash

# Criar nova migration (dentro do container)
docker-compose exec api alembic revision --autogenerate -m "nome_da_migration"

# Aplicar migrations manualmente (se necessário)
docker-compose exec api alembic upgrade head

# Reverter última migration
docker-compose exec api alembic downgrade -1
```

## 🔄 Desenvolvimento Local (sem Docker)

Se preferir rodar localmente:

### 1. Instale as dependências
```bash
# Instale o Poetry
pip install poetry

# Instale as dependências do projeto
poetry install
```

### 2. Suba apenas o banco de dados no Docker
```bash
docker-compose up db -d
```

### 3. Configure a variável de ambiente

Crie um arquivo `.env`:
```env
DB_URL=postgresql+asyncpg://workout:workout@localhost:5433/workout
```

### 4. Execute as migrations
```bash
poetry run alembic upgrade head
```

### 5. Inicie a aplicação
```bash
poetry run uvicorn workout_api.main:app --reload
```

## 📚 Endpoints Principais

### Categorias
- `POST /categories/` - Criar categoria
- `GET /categories/` - Listar categorias
- `GET /categories/{id}` - Buscar categoria por ID

### Centros de Treinamento
- `POST /training-centers/` - Criar centro de treinamento
- `GET /training-centers/` - Listar centros
- `GET /training-centers/{id}` - Buscar centro por ID

### Atletas
- `POST /athletes/` - Criar atleta
- `GET /athletes/` - Listar atletas (com filtros e paginação)
- `GET /athletes/{id}` - Buscar atleta por ID

**Filtros disponíveis em `/athletes/`:**
- `nome` - Filtrar por nome (busca parcial)
- `cpf` - Filtrar por CPF (busca exata)
- `limit` - Quantidade de registros por página (padrão: 10, máximo: 100)
- `offset` - Número de registros para pular (padrão: 0)

**Exemplo:**
```
GET /athletes/?nome=joao&limit=20&offset=0
```

## 🏗️ Estrutura do Projeto
```
workout_api/
├── workout_api/
│   ├── athletes/          # Módulo de atletas
│   ├── categories/        # Módulo de categorias
│   ├── training_center/   # Módulo de centros de treinamento
│   ├── configs/           # Configurações (database, settings)
│   ├── contrib/           # Modelos base e dependências
│   ├── routers.py         # Roteamento principal
│   └── main.py            # Aplicação FastAPI
├── alembic/               # Migrations do banco
├── docker-compose.yml     # Configuração Docker Compose
├── Dockerfile             # Imagem Docker da API
├── entrypoint.sh          # Script de inicialização (roda migrations)
├── pyproject.toml         # Dependências Poetry
└── README.md
```

## 🔄 Como as Migrations Funcionam

As migrations do banco de dados são executadas **automaticamente** quando o container da API inicia, através do script `entrypoint.sh`:

1. Container inicia
2. Script executa `alembic upgrade head`
3. Tabelas são criadas/atualizadas
4. Aplicação FastAPI inicia

Você só precisa criar novas migrations quando fizer alterações nos models:
```bash
docker-compose exec api alembic revision --autogenerate -m "descricao_da_mudanca"
docker-compose restart api  # Aplica automaticamente
```

## 🐛 Troubleshooting

### Migrations não executaram
Reinicie o container para forçar a execução:
```bash
docker-compose restart api
```

Ou execute manualmente:
```bash
docker-compose exec api alembic upgrade head
```

### Erro: "port is already allocated"
Mude a porta no `docker-compose.yml` ou mate o processo que está usando a porta:
```bash
# Ver o que está usando a porta 8000
lsof -i :8000  # Linux/Mac
netstat -ano | findstr :8000  # Windows

# Matar o processo
kill -9 <PID>  # Linux/Mac
taskkill /PID <PID> /F  # Windows
```

### Erro de conexão com o banco
Verifique se o banco está rodando:
```bash
docker-compose ps
```

Reinicie os containers:
```bash
docker-compose down
docker-compose up --build
```

### Resetar completamente o banco
```bash
# Remove tudo (containers, volumes, dados)
docker-compose down -v

# Sobe novamente (recria tudo do zero)
docker-compose up --build
```

## 📝 Licença

Este projeto está sob a licença MIT.

## 👤 Autor

**Renan Clemonini**

- GitHub: [@renanclemonini](https://github.com/renanclemonini)

---

⭐ Se este projeto te ajudou, deixe uma estrela no repositório!