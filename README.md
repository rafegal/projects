# AI Project Demo

Dashboard em Streamlit para visualização de dados de automações.

## Requisitos

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) (gerenciador de pacotes)

## Instalação

1. Clone o repositório:
```bash
git clone <repo-url>
cd ai-project-demo
```

2. Instale as dependências:
```bash
uv sync
```

3. Configure as variáveis de ambiente:
```bash
cp .env.example .env
```

4. Edite o arquivo `.env` com as credenciais do banco de dados:
```
DB_SERVER=seu_servidor
DB_DATABASE=sua_base
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
```

## Execução

```bash
uv run streamlit run src/ai_project_demo/app.py
```

O dashboard estará disponível em `http://localhost:8501`

## Funcionalidades

### Dashboard de Tickets por Automação
- Gráfico de pizza com distribuição de tickets processados por automação
- Filtro de período com seleção de data inicial e final
- Métrica de total de tickets no período
- Tabela expansível com dados detalhados

## Stack

- **Streamlit** - Interface web
- **Plotly** - Gráficos interativos
- **pymssql** - Conexão com SQL Server
- **environs** - Gestão de variáveis de ambiente

## Estrutura

```
src/ai_project_demo/
├── __init__.py
├── app.py          # Aplicação Streamlit
├── config.py       # Configurações (environs)
└── database.py     # Conexão com banco de dados
```
