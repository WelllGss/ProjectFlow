"""Rotas HTTP das colunas."""

from flask import Blueprint, jsonify

from rotas.corpo_requisicao import ler_corpo_json
from serializadores import serializar_coluna
from servicos import servico_colunas

rotas_colunas = Blueprint("colunas", __name__, url_prefix="/api/colunas")


@rotas_colunas.get("")
def listar_colunas():
    colunas = servico_colunas.listar_colunas()
    return jsonify([serializar_coluna(coluna) for coluna in colunas])


@rotas_colunas.post("")
def criar_coluna():
    coluna = servico_colunas.criar_coluna(ler_corpo_json())
    return jsonify(serializar_coluna(coluna)), 201
