# Instruções do Projeto

## Padrão de Branches

Usar o formato: `tipo/issue_number-short-description`

Exemplo: `feat/devtam-188-add-product-list`

Tipos disponíveis:
- `feat` - nova funcionalidade
- `fix` - correção de bug
- `chore` - tarefas de manutenção
- `refactor` - refatoração de código
- `docs` - documentação

## Ferramentas e Práticas

- Usar MCP de conexão com banco de dados (query-mssql) para exploração da base e montagem de queries
- Usar Context7 para trazer contexto atualizado dos frameworks e bibliotecas

## Stack do Projeto

- **Frontend/UI:** Streamlit
- **Banco de Dados:** SQL Server (pymssql)
- **Gráficos:** Plotly
- **Configuração:** environs (variáveis de ambiente via .env)
- **Gerenciador de Pacotes:** uv com pyproject.toml

## Estrutura do Projeto

```
ai-project-demo/
├── src/ai_project_demo/
│   ├── __init__.py
│   ├── app.py          # App Streamlit principal
│   ├── config.py       # Configuração usando environs
│   └── database.py     # Conexão com SQL Server
├── .env                # Variáveis de ambiente (não commitado)
├── .env.example        # Template das variáveis
├── .gitignore
├── pyproject.toml
└── uv.lock
```

## Configuração do Banco de Dados

Variáveis de ambiente necessárias no `.env`:
- `DB_SERVER` - Servidor SQL Server
- `DB_DATABASE` - Nome da base de dados
- `DB_USER` - Usuário
- `DB_PASSWORD` - Senha

## Comandos Úteis

```bash
# Rodar o app
uv run streamlit run src/ai_project_demo/app.py

# Adicionar dependência
uv add <pacote>
```

## Tabelas Principais do Banco

- `ticket` - Tickets processados pelas automações
- `schedule` - Automações/schedules configurados
- `ticket_action_log` - Logs de execução das actions
- `action` - Actions disponíveis

## Funcionalidades Implementadas

1. **Dashboard de Tickets por Automação**
   - Gráfico de pizza mostrando distribuição de tickets por schedule
   - Filtro de período (data inicial e final)
   - Métrica de total de tickets
   - Tabela expansível com dados detalhados
