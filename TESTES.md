# Testes manuais do CRUD (Swagger UI)

Servidor iniciado do zero antes do roteiro; testes executados pela Swagger UI em `/apidocs/`.

## 1. Listar sem registros
- Operação: `GET /chamados`
- Esperado: 200 e `[]`
- Observado: 200, `[]`
- Resultado: sucesso

## 2. Cadastrar dois chamados diferentes
- Operação: `POST /chamados` (duas vezes)
- JSON enviado (1º):
```json
{"titulo": "Impressora sem conexão", "descricao": "A impressora do laboratório não aparece na rede.", "solicitante": "Ana", "prioridade": "media"}
```
- JSON enviado (2º):
```json
{"titulo": "Computador não liga", "descricao": "O computador da recepção não liga.", "solicitante": "Carlos", "prioridade": "alta"}
```
- Esperado: 201 em ambos, IDs distintos, status "aberto"
- Observado: 201 com id 1 e 201 com id 2, ambos com status "aberto"
- Resultado: sucesso

## 3. Listar os chamados
- Operação: `GET /chamados`
- Esperado: os dois registros cadastrados
- Observado: 200 com os chamados 1 (Ana) e 2 (Carlos), ambos "aberto"
- Resultado: sucesso

## 4. Consultar cada chamado pelo ID
- Operação: `GET /chamados/1` e `GET /chamados/2`
- Esperado: 200 e os dados correspondentes
- Observado: 200 com a impressora (id 1) e 200 com o computador (id 2)
- Resultado: sucesso

## 5. Atualizar o primeiro chamado
- Operação: `PUT /chamados/1`
- JSON enviado:
```json
{"titulo": "Impressora sem conexão (atualizado)", "descricao": "Impressora reiniciada, ainda sem rede.", "solicitante": "Ana", "status": "em_andamento", "prioridade": "alta"}
```
- Esperado: 200, mesmo ID e campos atualizados
- Observado: 200, id 1, com os campos atualizados
- Resultado: sucesso

## 6. Consultar os dois chamados novamente
- Operação: `GET /chamados/1` e `GET /chamados/2`
- Esperado: primeiro atualizado e segundo preservado
- Observado: 200 com o chamado 1 atualizado e 200 com o chamado 2 igual ao cadastro
- Resultado: sucesso

## 7. Excluir o primeiro chamado
- Operação: `DELETE /chamados/1`
- Esperado: 204, sem corpo
- Observado: 204, sem corpo
- Resultado: sucesso

## 8. Consultar o chamado excluído
- Operação: `GET /chamados/1`
- Esperado: 404 e mensagem JSON
- Observado: 404, `{"mensagem": "Chamado não encontrado"}`
- Resultado: sucesso

## 9. Listar novamente
- Operação: `GET /chamados`
- Esperado: apenas o segundo chamado
- Observado: 200 com apenas o chamado 2 (Computador não liga, Carlos, alta, aberto)
- Resultado: sucesso

## 10. Atualizar e excluir um ID inexistente
- Operação: `PUT /chamados/999` (com o mesmo JSON do teste 5) e `DELETE /chamados/999`
- Esperado: 404 em ambas, sem alterar os registros existentes
- Observado: 404 com `{"mensagem": "Chamado não encontrado"}` nas duas; a listagem seguinte continuou com apenas o chamado 2
- Resultado: sucesso

## Falhas encontradas
Nenhuma falha de implementação. Em um teste anterior, um PUT foi enviado ao ID errado por engano na Swagger UI (campo do ID com valor do teste anterior); o servidor foi reiniciado e o roteiro foi refeito do início.