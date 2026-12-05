# API de Chamados de Suporte

**Estudante:** Maria da Conceição Freitas Lopes
**Matricula:** 2023011420

## Objetivo
API Flask de chamados de suporte, com CRUD em memória, documentada com Flasgger (Swagger 2.0) e gerenciada com uv. Os chamados desaparecem ao reiniciar o servidor.

## Instalação
```bash
uv sync --locked
```

## Execução
```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Endpoints
- `GET /`: verifica se a API está em funcionamento (200).
- `POST /chamados`: cadastra um chamado (201), com `id` e `status` "aberto".
- `GET /chamados`: lista todos os chamados (200), ou `[]`.
- `GET /chamados/{id}`: retorna o chamado (200) ou 404.
- `PUT /chamados/{id}`: atualiza titulo, descricao, solicitante, status e prioridade (200) ou 404.
- `DELETE /chamados/{id}`: remove o chamado (204, sem corpo) ou 404.

## Documentação
- Swagger UI: `http://localhost:5000/apidocs/`
- Especificação JSON: `http://localhost:5000/apispec_1.json`

No Codespaces, use o endereço encaminhado da porta 5000 no lugar de `localhost:5000`.

## Testes
O roteiro de testes manuais executado pela Swagger UI está em [TESTES.md](TESTES.md).

Passo 4: publicar e criar a tag. No terminal:

bash
git status
git add .
git commit -m "CRUD completo, Flasgger e testes"
git push origin main
git tag -a semana-03 -m "Entrega da atividade 3"
git push origin semana-03