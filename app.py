"""Ponto de entrada da API do quadro de tarefas."""

from flask import Flask
from flask_cors import CORS

from banco.conexao import iniciar_banco
from configuracao import obter_origens_permitidas, obter_url_banco
from erros import registrar_tratadores_de_erro
from rotas.rotas_colunas import rotas_colunas
from rotas.rotas_quadro import rotas_quadro
from rotas.rotas_tarefas import rotas_tarefas
from servicos import servico_quadro

GRUPOS_DE_ROTAS = (rotas_quadro, rotas_colunas, rotas_tarefas)


def criar_app():
    app = Flask(__name__)

    CORS(app, origins=obter_origens_permitidas())
    iniciar_banco(app, obter_url_banco())

    for grupo_de_rotas in GRUPOS_DE_ROTAS:
        app.register_blueprint(grupo_de_rotas)

    registrar_tratadores_de_erro(app)
    registrar_comandos(app)

    return app


def registrar_comandos(app):
    @app.cli.command("criar-banco")
    def criar_banco():
        """Cria as tabelas e as colunas padrão do quadro."""
        servico_quadro.preparar_banco()
        print("Banco de dados pronto.")
