"""Preparação dos testes: usa um banco exclusivo e zera o quadro a cada teste."""

import os

import pytest
from dotenv import load_dotenv

load_dotenv()

VARIAVEL_BANCO_TESTE = "DATABASE_URL_TESTE"


@pytest.fixture(scope="session")
def app():
    url_banco_teste = os.environ.get(VARIAVEL_BANCO_TESTE)
    if not url_banco_teste:
        pytest.skip(f"Defina {VARIAVEL_BANCO_TESTE} para rodar os testes.")

    os.environ["DATABASE_URL"] = url_banco_teste

    from app import criar_app
    from servicos import servico_quadro

    app = criar_app()
    with app.app_context():
        servico_quadro.preparar_banco()
    return app


@pytest.fixture
def cliente(app):
    cliente = app.test_client()
    cliente.post("/api/quadro/reiniciar")
    return cliente


@pytest.fixture
def criar_tarefa(cliente):
    def _criar_tarefa(**campos):
        dados = {"title": "Estudar para a prova", **campos}
        return cliente.post("/api/tarefas", json=dados).get_json()

    return _criar_tarefa
