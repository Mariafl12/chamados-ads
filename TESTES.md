# Testes manuais do CRUD com SQLite

Banco novo, criado a partir do `schema.sql`. 

IDs retornados pela API: `ID_A = 1` e `ID_B = 2`

## 1. Cadastrar, reiniciar a API e consultar

### 1. Listar sem registros
- Operação: `GET /chamados`
- Esperado: 200 e `[]`
- Observado: 200, `[]`
- Resultado: sucesso

### 2. Cadastrar dois chamados diferentes
- Operação: `POST /chamados` (duas vezes)
- JSON enviado (1º, chamado A):
```json
{"titulo": "Impressora sem conexão", "descricao": "A impressora do laboratório não aparece na rede.", "solicitante": "Ana", "prioridade": "media"}
```
- JSON enviado (2º, chamado B):
```json
{"titulo": "Computador não liga", "descricao": "O computador da recepção não liga.", "solicitante": "Carlos", "prioridade": "alta"}
```
- Esperado: 201 em ambos, IDs distintos, status "aberto"
- Observado: 201 nos dois, com id 1 e id 2, ambos com status "aberto"
- Resultado: sucesso

### 3. Reiniciar a API
- Operação: Parei o servidor com `Ctrl+C` e iniciei de novo
- Esperado: API sobe normalmente, sem apagar o banco
- Observado: Banco mantido (nova instância da aplicação sobre o mesmo arquivo)
- Resultado: sucesso

### 4. Consultar depois do reinício
- Operação: `GET /chamados`, `GET /chamados/ID_A` e `GET /chamados/ID_B`
- Esperado: 200 com os dois chamados cadastrados
- Observado: 200 com os chamados 1 (Ana) e 2 (Carlos), com os mesmos dados do cadastro
- Resultado: sucesso

## 2. Atualizar, reiniciar a API e conferir os novos dados

### 5. Atualizar o chamado A
- Operação: `PUT /chamados/ID_A`
- JSON enviado:
```json
{"titulo": "Impressora sem conexão (atualizado)", "descricao": "Impressora reiniciada, ainda sem rede.", "solicitante": "Ana", "status": "em_andamento", "prioridade": "alta"}
```
- Esperado: 200, mesmo ID e campos atualizados
- Observado: 200, id 1, status "em_andamento", prioridade "alta" e descrição nova
- Resultado: sucesso

### 6. Reiniciar a API
- Operação: Parei o servidor com `Ctrl+C` e iniciei de novo
- Esperado: API sobe normalmente, sem apagar o banco
- Observado: Banco mantido
- Resultado: sucesso

### 7. Consultar os dois chamados
- Operação: `GET /chamados/ID_A` e `GET /chamados/ID_B`
- Esperado: 200, chamado A com os novos dados e chamado B sem alteração
- Observado: 200 com o chamado 1 atualizado e o chamado 2 igual ao cadastro
- Resultado: sucesso

## 3. Excluir, reiniciar a API e confirmar o 404

### 8. Excluir o chamado A
- Operação: `DELETE /chamados/ID_A`
- Esperado: 204, sem corpo
- Observado: 204, sem corpo
- Resultado: sucesso

### 9. Reiniciar a API
- Operação: Parei o servidor com `Ctrl+C` e iniciei de novo
- Esperado: API sobe normalmente, sem apagar o banco
- Observado: Banco mantido
- Resultado: sucesso

### 10. Consultar o chamado excluído
- Operação: `GET /chamados/ID_A`
- Esperado: 404 e mensagem JSON
- Observado: 404, `{"mensagem": "Chamado não encontrado"}`
- Resultado: sucesso

## 4. Atualizar e excluir não modificam os demais chamados

### 11. Conferir o chamado B depois das alterações no A
- Operação: `GET /chamados`
- Esperado: 200 com o chamado B igual ao cadastro (mesmo após o `PUT` e o `DELETE` no A) e sem o chamado A
- Observado: 200 apenas com o chamado 2, igual ao cadastro
- Resultado: sucesso

## 5. Consultar, atualizar e excluir IDs inexistentes

### 12. Consultar, atualizar e excluir um ID inexistente
- Operação: `GET`, `PUT` e `DELETE` em `/chamados/9999`
- JSON enviado no `PUT`:
```json
{"titulo": "Impressora sem conexão (atualizado)", "descricao": "Impressora reiniciada, ainda sem rede.", "solicitante": "Ana", "status": "em_andamento", "prioridade": "alta"}
```
- Esperado: 404 com mensagem JSON nas três, sem alterar os registros existentes
- Observado: 404, `{"mensagem": "Chamado não encontrado"}` nas três; o chamado 2 continuou no banco
- Resultado: sucesso

## 6. Validações mantidas

### 13. Cadastrar com campo vazio
- Operação: `POST /chamados`
- JSON enviado:
```json
{"titulo": "", "descricao": "Teste de validação", "solicitante": "Ana", "prioridade": "media"}
```
- Esperado: 400 com mensagem JSON, sem criar registro
- Observado: 400, `{"mensagem": "O campo titulo está vazio. Por favor, preencha"}`; a listagem seguinte não mostrou registro novo
- Resultado: sucesso

## Falhas encontradas

Na revisão do código, o cadastro retornava 200 em vez de 201 e a função `validar_dados` não era chamada no `POST` nem no `PUT`. Com as duas correções, os cenários acima passaram.