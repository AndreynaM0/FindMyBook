
from flask import Blueprint, request, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from services import auth_service

login_controller = Blueprint('autenticacao', __name__)

@login_controller.route('/cadastro', methods=['POST'])
def cadastroUsuario():
    dados = request.get_json(silent=True) or {}
    # silent - parâmetro do método get jason, como está true, se o flask não conseguir interpretar o jason ele retorna None ao invés de um erro http#

    nome = dados.get('nome')
    email = dados.get('email')
    senha = dados.get('senha')

    if not nome or not email or not senha:
        return jsonify(erro="Preencha todos os campos"), 400

    usuario, erro = auth_service.cadastrarUsuario(nome, email, senha)

    if erro:
        return jsonify(erro=erro), 409
    login_user(usuario)
    return jsonify(usuario={"id":usuario.id, "nome": usuario.nome, "email": usuario.email}), 201


@login_controller.route('/login', methods=['POST'])
def login():
    dados = request.get_json(silent=True) or {}

    email = dados.get('email')
    senha = dados.get('senha')

    usuario, erro = auth_service.autenticar(email, senha)

    if erro:
        return jsonify(erro=erro), 401
    login_user(usuario)
    return  jsonify(usuario={"id": usuario.id, "nome": usuario.nome, "email": usuario.email})


@login_controller.route('/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    return jsonify(mensagem="Sessão encerrada."), 200


@login_controller.route('/eu', methods=['GET'])
@login_required
def eu():
    return jsonify(usuario={"id": current_user.id, "nome": current_user.nome, "email": current_user.email})