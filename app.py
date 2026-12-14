from pathlib import Path

from flask import Flask, jsonify, request
from flasgger import Swagger

from db import get_db, init_app

# criando a aplicação Flask
app = Flask(__name__)

# criar uma pasta para salvar o banco de dados
Path(app.instance_path).mkdir(parents=True, exist_ok=True)

# colocar o nome dessa pasta + arquivo de bd no config ['DATABASE']
app.config["DATABASE"] = str(Path(app.instance_path) / "chamados.sqlite")

# iniciar a nossa aplicação registrando o banco de dados
init_app(app)

# criar a interface da documentação da nossa API
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "description": "Projeto da disciplina ADS0021",
        "version": "0.1"
    }
})

def validar_dados(dados, campos):
    if not isinstance(dados, dict):
        return "Envie um objeto JSON"
    for campo in campos:
        valor = dados.get(campo, None)
        if not isinstance(valor, str) or not valor.strip():
            return f"O campo {campo} está vazio. Por favor, preencha"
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
    Cria um novo chamado no banco com status inicial "aberto" e um ID gerado pelo SQLite.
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
    dados = request.get_json(silent=True)
    erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade"])
    if erro:
        return jsonify({"mensagem": erro}), 400
    db = get_db()
    cursor = db.execute(
        "INSERT INTO chamados (titulo, descricao, solicitante, prioridade, status) "
        "VALUES (?, ?, ?, ?, ?)",
        (dados["titulo"], dados["descricao"], dados["solicitante"],
         dados["prioridade"], "aberto"),
    )
    db.commit()
    linha = db.execute(
        "SELECT * FROM chamados WHERE id = ?", (cursor.lastrowid,)
    ).fetchone()
    return jsonify(dict(linha)), 201


@app.get("/chamados")
def listar_chamados():
    """Listar chamados
    Consulta o banco e retorna todos os chamados. Sem registros, retorna uma lista vazia.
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
    db = get_db()
    linhas = db.execute("SELECT * FROM chamados ORDER BY id").fetchall()
    return jsonify([dict(linha) for linha in linhas]), 200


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
    db = get_db()
    linha = db.execute(
        "SELECT * FROM chamados WHERE id = ?", (chamado_id,)
    ).fetchone()
    if linha is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404
    return jsonify(dict(linha)), 200


@app.put("/chamados/<int:chamado_id>")
def atualizar_chamado(chamado_id):
    """Atualizar chamado
    Atualiza no banco os campos editáveis de um chamado existente, preservando o ID.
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
    dados = request.get_json()
    db = get_db()
    cursor = db.execute(
        "UPDATE chamados SET titulo = ?, descricao = ?, solicitante = ?, "
        "prioridade = ?, status = ? WHERE id = ?",
        (dados["titulo"], dados["descricao"], dados["solicitante"],
         dados["prioridade"], dados["status"], chamado_id),
    )
    db.commit()
    if cursor.rowcount == 0:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404
    linha = db.execute(
        "SELECT * FROM chamados WHERE id = ?", (chamado_id,)
    ).fetchone()
    return jsonify(dict(linha)), 200


@app.delete("/chamados/<int:chamado_id>")
def excluir_chamado(chamado_id):
    """Excluir chamado
    Remove do banco o chamado correspondente ao ID informado.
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
    db = get_db()
    cursor = db.execute("DELETE FROM chamados WHERE id = ?", (chamado_id,))
    db.commit()
    if cursor.rowcount == 0:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404
    return "", 204