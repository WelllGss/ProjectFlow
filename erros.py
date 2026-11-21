"""Erros da aplicação e sua tradução para respostas HTTP em JSON."""

from flask import jsonify
from werkzeug.exceptions import HTTPException


class ErroAplicacao(Exception):
    codigo_http = 500

    def __init__(self, mensagem):
        super().__init__(mensagem)
        self.mensagem = mensagem


class ErroValidacao(ErroAplicacao):
    codigo_http = 400


class ErroNaoEncontrado(ErroAplicacao):
    codigo_http = 404


def registrar_tratadores_de_erro(app):
    @app.errorhandler(ErroAplicacao)
    def tratar_erro_aplicacao(erro):
        return jsonify({"erro": erro.mensagem}), erro.codigo_http

    @app.errorhandler(HTTPException)
    def tratar_erro_http(erro):
        return jsonify({"erro": erro.description}), erro.code
