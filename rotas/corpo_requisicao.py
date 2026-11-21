"""Leitura do corpo JSON das requisições."""

from flask import request

from erros import ErroValidacao


def ler_corpo_json():
    corpo = request.get_json(silent=True)
    if not isinstance(corpo, dict):
        raise ErroValidacao("O corpo da requisição deve ser um objeto JSON.")
    return corpo
