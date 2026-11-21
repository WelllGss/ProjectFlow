"""Rotas HTTP das tarefas."""

from flask import Blueprint, jsonify, request

from rotas.corpo_requisicao import ler_corpo_json
from serializadores import serializar_tarefa
from servicos import servico_tarefas

rotas_tarefas = Blueprint("tarefas", __name__, url_prefix="/api/tarefas")


@rotas_tarefas.get("")
def listar_tarefas():
    id_coluna = request.args.get("column")
    tarefas = servico_tarefas.listar_tarefas(id_coluna)
    return jsonify([serializar_tarefa(tarefa) for tarefa in tarefas])


@rotas_tarefas.get("/<id_tarefa>")
def buscar_tarefa(id_tarefa):
    tarefa = servico_tarefas.buscar_tarefa(id_tarefa)
    return jsonify(serializar_tarefa(tarefa))


@rotas_tarefas.post("")
def criar_tarefa():
    tarefa = servico_tarefas.criar_tarefa(ler_corpo_json())
    return jsonify(serializar_tarefa(tarefa)), 201


@rotas_tarefas.patch("/<id_tarefa>")
def editar_tarefa(id_tarefa):
    tarefa = servico_tarefas.editar_tarefa(id_tarefa, ler_corpo_json())
    return jsonify(serializar_tarefa(tarefa))


@rotas_tarefas.patch("/<id_tarefa>/mover")
def mover_tarefa(id_tarefa):
    tarefa = servico_tarefas.mover_tarefa(id_tarefa, ler_corpo_json())
    return jsonify(serializar_tarefa(tarefa))


@rotas_tarefas.delete("/<id_tarefa>")
def excluir_tarefa(id_tarefa):
    servico_tarefas.excluir_tarefa(id_tarefa)
    return "", 204
