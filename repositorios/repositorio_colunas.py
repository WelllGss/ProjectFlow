"""Comandos SQL da tabela `colunas`."""

CAMPOS_COLUNA = "id, title, position"


def listar(conexao):
    return conexao.execute(
        f"SELECT {CAMPOS_COLUNA} FROM colunas ORDER BY position, id"
    ).fetchall()


def existe(conexao, id_coluna):
    coluna = conexao.execute(
        "SELECT 1 FROM colunas WHERE id = %s", (id_coluna,)
    ).fetchone()
    return coluna is not None


def buscar_proxima_posicao(conexao):
    resultado = conexao.execute(
        "SELECT COALESCE(MAX(position) + 1, 0) AS proxima_posicao FROM colunas"
    ).fetchone()
    return resultado["proxima_posicao"]


def inserir(conexao, coluna):
    return conexao.execute(
        f"""
        INSERT INTO colunas (id, title, position)
        VALUES (%(id)s, %(title)s, %(position)s)
        RETURNING {CAMPOS_COLUNA}
        """,
        coluna,
    ).fetchone()


def inserir_se_nao_existir(conexao, coluna):
    conexao.execute(
        """
        INSERT INTO colunas (id, title, position)
        VALUES (%(id)s, %(title)s, %(position)s)
        ON CONFLICT (id) DO NOTHING
        """,
        coluna,
    )


def excluir_todas(conexao):
    # As tarefas são excluídas junto (ON DELETE CASCADE).
    conexao.execute("DELETE FROM colunas")
