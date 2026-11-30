from flask import Flask, request

app = Flask(__name__)

"""
variáveis para salvar os dados do chamado --temporário
"""
chamados = []
proximo_id = 1


"""
Rotas da aplicação:
"""

@app.get("/")
def inicio():
    """Rota incial da aplicação"""
    return {
        "mensagem":"API de chamados em funcionamento"
    }

@app.post("/chamados")
def create_chamado():
    """Cadastra um chamado em memória."""
    global proximo_id

    chamado = request.get_json()
    chamado["id"] = proximo_id
    chamado["status"] = "aberto"
    chamados.append(chamado)
    proximo_id += 1

    return chamado, 201


@app.get("/chamados")
def get_chamados():
    return chamados


@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    """Retorna o chamado correspondente ao identificador."""
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200
    return {"mensagem": "Chamado não encontrado"}, 404