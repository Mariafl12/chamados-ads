from flask import Flask, jsonify, request
from flasgger import Swagger

app = Flask(__name__)
swagger = Swagger(app)

chamados = []
proximo_id = 1


def buscar_chamado(chamado_id):
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado
    return None


@app.get("/")
def inicio():
    """Rota inicial
    Verifica se a API está em funcionamento.
    ---
    tags:
      - Geral
    responses:
      200:
        description: API em funcionamento
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: API de chamados em funcionamento
    """
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


@app.post("/chamados")
def cadastrar_chamado():
    """Cadastrar chamado
    Cria um novo chamado com status inicial "aberto" e um ID gerado automaticamente.
    ---
    tags:
      - Chamados
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado criado, com id e status "aberto"
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
            descricao:
              type: string
            solicitante:
              type: string
            prioridade:
              type: string
            status:
              type: string
              example: aberto
    """
    global proximo_id
    dados = request.get_json()

    chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto",
    }
    chamados.append(chamado)
    proximo_id += 1

    return jsonify(chamado), 201


@app.get("/chamados")
def listar_chamados():
    """Listar chamados
    Retorna todos os chamados cadastrados. Sem registros, retorna uma lista vazia.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados (pode ser vazia)
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              titulo:
                type: string
              descricao:
                type: string
              solicitante:
                type: string
              prioridade:
                type: string
              status:
                type: string
    """
    return jsonify(chamados), 200


@app.get("/chamados/<int:chamado_id>")
def consultar_chamado(chamado_id):
    """Consultar chamado por ID
    Retorna os dados do chamado correspondente ao ID informado.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
        example: 1
    responses:
      200:
        description: Chamado encontrado
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
            descricao:
              type: string
            solicitante:
              type: string
            prioridade:
              type: string
            status:
              type: string
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    chamado = buscar_chamado(chamado_id)
    if chamado is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404
    return jsonify(chamado), 200


@app.put("/chamados/<int:chamado_id>")
def atualizar_chamado(chamado_id):
    """Atualizar chamado
    Atualiza os campos editáveis de um chamado existente, preservando o ID.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
        example: 1
      - name: body
        in: body
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão (atualizado)
            descricao:
              type: string
              example: Impressora reiniciada, ainda sem rede.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em_andamento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado, com o mesmo ID
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
            descricao:
              type: string
            solicitante:
              type: string
            prioridade:
              type: string
            status:
              type: string
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    chamado = buscar_chamado(chamado_id)
    if chamado is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    dados = request.get_json()
    chamado["titulo"] = dados["titulo"]
    chamado["descricao"] = dados["descricao"]
    chamado["solicitante"] = dados["solicitante"]
    chamado["status"] = dados["status"]
    chamado["prioridade"] = dados["prioridade"]

    return jsonify(chamado), 200


@app.delete("/chamados/<int:chamado_id>")
def excluir_chamado(chamado_id):
    """Excluir chamado
    Remove o chamado correspondente ao ID informado.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
        example: 1
    responses:
      204:
        description: Chamado removido (sem corpo na resposta)
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    chamado = buscar_chamado(chamado_id)
    if chamado is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    chamados.remove(chamado)
    return "", 204
    