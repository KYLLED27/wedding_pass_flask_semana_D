from functools import wraps
from flask import request, jsonify
from utils.auth import decodificar_token
from utils.responses import error


def token_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get("Authorization")

        if not auth_header:
            return jsonify(error("Token não enviado")), 401

        if not auth_header.startswith("Bearer "):
            return jsonify(error("Formato do token inválido")), 401

        token = auth_header.replace("Bearer ", "")

        usuario, erro_token = decodificar_token(token)

        if erro_token:
            return jsonify(error(erro_token)), 401

        return func(usuario, *args, **kwargs)

    return wrapper


def admin_required(func):
    @wraps(func)
    def wrapper(usuario, *args, **kwargs):
        if usuario["perfil"] != "admin":
            return jsonify(error("Apenas admin pode realizar esta ação")), 403

        return func(usuario, *args, **kwargs)

    return wrapper


def checkin_permission_required(func):
    @wraps(func)
    def wrapper(usuario, *args, **kwargs):
        if usuario["perfil"] not in ["admin", "recepcao"]:
            return jsonify(error("Sem permissão para check-in")), 403

        return func(usuario, *args, **kwargs)

    return wrapper