from flask import Blueprint, jsonify, request
from services import auth_service
from repositories import usuario_repository
from utils.responses import success,error
from utils.decorators import token_required

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/usuarios", methods=["POST"])
def cadastrar_usuario():
    dados = request.get_json()

    if not dados:
        return jsonify(error("JSON não enviado")), 400

    usuario, erros, status = auth_service.cadastrar_usuario(dados)

    if erros:
        return jsonify(error("Erro ao cadastrar usuário", erros)), status

    return jsonify(success(usuario, "Usuário cadastrado com sucesso")), status

@auth_bp.route("/usuarios", methods=["GET"])
@token_required
def listar_usuarios(usuario_logado):
    usuarios = usuario_repository.listar_todos()
    return jsonify(success(usuarios))

@auth_bp.route("/login", methods=["POST"])
def login():
    dados = request.get_json()
    
    if not dados:
        return jsonify(error("JSON não enviado"))
    
    resultado, erros, status = auth_service.login(dados)
    
    if erros:
        return jsonify(error("Erro ao fazer login", erros)), status
    
    return jsonify(success(resultado, "Login realizado com sucesso")), status


@auth_bp.route("/me", methods=["GET"])
@token_required
def me(usuario_logado):
    return jsonify(success(usuario_logado, "Usuário autenticado"))

