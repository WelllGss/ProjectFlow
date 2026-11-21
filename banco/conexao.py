"""Acesso ao PostgreSQL por meio de um pool de conexões."""

import atexit
from pathlib import Path

from flask import current_app
from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

CHAVE_POOL = "pool_conexoes"
CAMINHO_SCHEMA = Path(__file__).parent / "schema.sql"

MINIMO_CONEXOES = 1
MAXIMO_CONEXOES = 5

OPCOES_CONEXAO = {
    # Cada linha consultada vira um dicionário {nome_da_coluna: valor}.
    "row_factory": dict_row,
    # O pooler do Supabase (porta 6543) não aceita prepared statements.
    "prepare_threshold": None,
}


def iniciar_banco(app, url_banco):
    pool = ConnectionPool(
        url_banco,
        min_size=MINIMO_CONEXOES,
        max_size=MAXIMO_CONEXOES,
        kwargs=OPCOES_CONEXAO,
        open=True,
    )
    atexit.register(pool.close)
    app.extensions[CHAVE_POOL] = pool


def abrir_transacao():
    """Empresta uma conexão do pool para uso em um bloco `with`.

    Ao sair do bloco, as alterações são confirmadas (commit); se ocorrer
    um erro, são desfeitas (rollback).
    """
    return current_app.extensions[CHAVE_POOL].connection()


def criar_tabelas():
    with abrir_transacao() as conexao:
        conexao.execute(CAMINHO_SCHEMA.read_text(encoding="utf-8"))
