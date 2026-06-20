class EquipamentoDAO:
    def __init__(self):
        self.equipamentos = []
        self.proximo_id = 1

    def adicionar(self, dados):
        novo_equipamento = {
            "id": self.proximo_id,
            "nome": dados.get("nome"),
            "tipo": dados.get("tipo"),
            "serie": dados.get("serie")
        }
        self.equipamentos.append(novo_equipamento)
        self.proximo_id += 1
        return novo_equipamento

    def listar(self):
        return self.equipamentos

    def buscar_por_id(self, id_busca):
        for e in self.equipamentos:
            if e["id"] == id_busca:
                return e
        return None

    def alterar(self, id_busca, dados_novos):
        equipamento = self.buscar_por_id(id_busca)
        if equipamento:
            equipamento["nome"] = dados_novos.get("nome", equipamento["nome"])
            equipamento["tipo"] = dados_novos.get("tipo", equipamento["tipo"])
            equipamento["serie"] = dados_novos.get("serie", equipamento["serie"])
            return equipamento
        return None

    def apagar(self, id_busca):
        equipamento = self.buscar_por_id(id_busca)
        if equipamento:
            self.equipamentos.remove(equipamento)
            return True
        return False


class AdministradorDAO:
    def __init__(self):
        self.administradores = []
        self.proximo_id = 1

    def adicionar(self, dados):
        novo_admin = {
            "id": self.proximo_id,
            "nome": dados.get("nome"),
            "email": dados.get("email"),
            "usuario": dados.get("usuario")
        }
        self.administradores.append(novo_admin)
        self.proximo_id += 1
        return novo_admin

    def listar(self):
        return self.administradores

    def buscar_por_id(self, id_busca):
        for a in self.administradores:
            if a["id"] == id_busca:
                return a
        return None

    def alterar(self, id_busca, dados_novos):
        admin = self.buscar_por_id(id_busca)
        if admin:
            admin["nome"] = dados_novos.get("nome", admin["nome"])
            admin["email"] = dados_novos.get("email", admin["email"])
            admin["usuario"] = dados_novos.get("usuario", admin["usuario"])
            return admin
        return None

    def apagar(self, id_busca):
        admin = self.buscar_por_id(id_busca)
        if admin:
            self.administradores.remove(admin)
            return True
        return False


equipamento_dao = EquipamentoDAO()
admin_dao = AdministradorDAO()


from flask import Flask, jsonify, request

app = Flask(__name__)

# ==========================================
# 2. ENDPOINTS RESTful - EQUIPAMENTOS
# ==========================================

@app.route("/api/equipamentos", methods=["GET"])
def listar_equipamentos():
    return jsonify(equipamento_dao.listar()), 200

@app.route("/api/equipamentos", methods=["POST"])
def criar_equipamento():
    dados = request.json # Recebe o JSON enviado pelo cliente
    novo = equipamento_dao.adicionar(dados)
    return jsonify(novo), 201

@app.route("/api/equipamentos/<int:id>", methods=["PUT"])
def atualizar_equipamento(id):
    dados = request.json
    editado = equipamento_dao.alterar(id, dados)
    if editado:
        return jsonify(editado), 200
    return jsonify({"erro": "Equipamento não encontrado"}), 404

@app.route("/api/equipamentos/<int:id>", methods=["DELETE"])
def deletar_equipamento(id):
    sucesso = equipamento_dao.apagar(id)
    if sucesso:
        return jsonify({"mensagem": "Equipamento deletado com sucesso"}), 200
    return jsonify({"erro": "Equipamento não encontrado"}), 404


# ==========================================
# 3. ENDPOINTS RESTful - ADMINISTRADORES
# ==========================================

@app.route("/api/administradores", methods=["GET"])
def listar_administradores():
    return jsonify(admin_dao.listar()), 200

@app.route("/api/administradores", methods=["POST"])
def criar_administrador():
    dados = request.json
    novo = admin_dao.adicionar(dados)
    return jsonify(novo), 201

@app.route("/api/administradores/<int:id>", methods=["PUT"])
def atualizar_administrador(id):
    dados = request.json
    editado = admin_dao.alterar(id, dados)
    if editado:
        return jsonify(editado), 200
    return jsonify({"erro": "Administrador não encontrado"}), 404

@app.route("/api/administradores/<int:id>", methods=["DELETE"])
def deletar_administrador(id):
    sucesso = admin_dao.apagar(id)
    if sucesso:
        return jsonify({"mensagem": "Administrador deletado com sucesso"}), 200
    return jsonify({"erro": "Administrador não encontrado"}), 404


if __name__ == "__main__":
    app.run(debug=True)