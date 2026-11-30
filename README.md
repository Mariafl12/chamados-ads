# API de Chamados de Suporte

**Estudante:** Maria da Conceição Freitas Lopes
**Matricula:** 2023011420

## Objetivo
API Flask de chamados de suporte, gerenciada com uv. Os chamados ficam em memória e desaparecem ao reiniciar o servidor.

## Instalação
```bash
uv sync --locked
```

## Execução
```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Endpoints
- `GET /`: retorna `{"mensagem": "API de chamados em funcionamento"}` (200).
- `POST /chamados`: cadastra um chamado (201) com `id` e `status` "aberto".
- `GET /chamados`: lista todos os chamados (200), ou `[]` se não houver nenhum.
- `GET /chamados/{id}`: retorna o chamado (200) ou `{"mensagem": "Chamado não encontrado"}` (404).

## Exemplo de cadastro
```bash
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{"titulo":"Impressora sem conexão","descricao":"A impressora do laboratório não aparece na rede.","solicitante":"Ana","prioridade":"media"}'
```

Resposta esperada (201):
```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```