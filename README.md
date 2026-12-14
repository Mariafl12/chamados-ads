# API de Chamados de Suporte

**Estudante:** Maria da Conceição Freitas Lopes
**Matricula:** 2023011420

## Objetivo
API Flask de chamados de suporte, com CRUD persistido em SQLite, documentada com Flasgger (Swagger 2.0) e gerenciada com uv. Os chamados continuam salvos depois de reiniciar o servidor.

## Requisitos e instalação das dependências
- Python (versão indicada no `pyproject.toml`)
- [uv](https://docs.astral.sh/uv/)

Depois de clonar o repositório, dentro da pasta do projeto:
```bash
uv sync --locked
```

## Inicializar o banco
```bash
uv run flask --app app init-db
```
O comando cria as tabelas do `schema.sql` no arquivo `instance/chamados.sqlite`. Pode ser executado mais de uma vez, pois não apaga os registros já salvos.

## Iniciar a API
```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Documentação Swagger
- Swagger UI: `http://localhost:5000/apidocs/`
- Especificação JSON: `http://localhost:5000/apispec_1.json`

No Codespaces, use o endereço encaminhado da porta 5000 no lugar de `localhost:5000`.

## Exemplos de JSON
Cadastro:
```json
{"titulo": "Impressora sem conexão", "descricao": "A impressora do laboratório não aparece na rede.", "solicitante": "Ana", "prioridade": "media"}
```

Atualização:
```json
{"titulo": "Impressora sem conexão (atualizado)", "descricao": "Impressora reiniciada, ainda sem rede.", "solicitante": "Ana", "status": "em_andamento", "prioridade": "alta"}
```

## Endpoints
- `GET /`: verifica se a API está em funcionamento (200).
- `POST /chamados`: cadastra um chamado (201), com `id` e `status` "aberto", ou 400 se faltar algum campo.
- `GET /chamados`: lista todos os chamados (200), ou `[]`.
- `GET /chamados/{id}`: retorna o chamado (200) ou 404.
- `PUT /chamados/{id}`: atualiza titulo, descricao, solicitante, status e prioridade (200), 400 se faltar algum campo ou 404.
- `DELETE /chamados/{id}`: remove o chamado (204, sem corpo) ou 404.

## Testes
O roteiro de testes manuais executado pela Swagger UI está em [TESTES.md](TESTES.md).