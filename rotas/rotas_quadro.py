"""Rotas HTTP do quadro inteiro."""

from flask import Blueprint, jsonify

from serializadores import serializar_quadro
from servicos import servico_quadro

rotas_quadro = Blueprint("quadro", __name__, url_prefix="/api/quadro")


@rotas_quadro.get("")
def obter_quadro():
    quadro = servico_quadro.obter_quadro()
    return jsonify(serializar_quadro(quadro))


@rotas_quadro.post("/reiniciar")
def reiniciar_quadro():
    quadro = servico_quadro.reiniciar_quadro()
    return jsonify(serializar_quadro(quadro))
