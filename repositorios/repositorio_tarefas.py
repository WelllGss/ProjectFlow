"""Comandos SQL da tabela `tarefas`."""

CAMPOS_TAREFA = "id, title, description, priority, due_date, column_id, position"


def listar(conexao):
    return conexao.execute(
        f"SELECT {CAMPOS_TAREFA} FROM tarefas ORDER BY column_id, position, id"
    ).fetchall()


def listar_por_coluna(conexao, id_coluna):
    return conexao.execute(
        f"""
        SELECT {CAMPOS_TAREFA} FROM tarefas
        WHERE column_id = %s
        ORDER BY position, id
        """,
        (id_coluna,),
    ).fetchall()


def buscar_por_id(conexao, id_tarefa):
    return conexao.execute(
        f"SELECT {CAMPOS_TAREFA} FROM tarefas WHERE id = %s", (id_tarefa,)
    ).fetchone()


def buscar_proxima_posicao(conexao, id_coluna):
    resultado = conexao.execute(
        """
        SELECT COALESCE(MAX(position) + 1, 0) AS proxima_posicao
        FROM tarefas
        WHERE column_id = %s
        """,
        (id_coluna,),
    ).fetchone()
    return resultado["proxima_posicao"]


def inserir(conexao, tarefa):
    return conexao.execute(
        f"""
        INSERT INTO tarefas
            (id, title, description, priority, due_date, column_id, position)
        VALUES
            (%(id)s, %(title)s, %(description)s, %(priority)s, %(due_date)s,
             %(column_id)s, %(position)s)
        RETURNING {CAMPOS_TAREFA}
        """,
        tarefa,
    ).fetchone()


def atualizar_dados(conexao, id_tarefa, dados):
    return conexao.execute(
        f"""
        UPDATE tarefas
        SET title = %(title)s,
            description = %(description)s,
            priority = %(priority)s,
            due_date = %(due_date)s
        WHERE id = %(id)s
        RETURNING {CAMPOS_TAREFA}
        """,
        {**dados, "id": id_tarefa},
    ).fetchone()


def abrir_espaco(conexao, id_coluna, posicao):
    """Empurra uma casa para baixo as tarefas a partir de `posicao`."""
    conexao.execute(
        """
        UPDATE tarefas
        SET position = position + 1
        WHERE column_id = %s AND position >= %s
        """,
        (id_coluna, posicao),
    )


def atualizar_localizacao(conexao, id_tarefa, id_coluna, posicao):
    return conexao.execute(
        f"""
        UPDATE tarefas
        SET column_id = %s, position = %s
        WHERE id = %s
        RETURNING {CAMPOS_TAREFA}
        """,
        (id_coluna, posicao, id_tarefa),
    ).fetchone()


def excluir(conexao, id_tarefa):
    resultado = conexao.execute(
        "DELETE FROM tarefas WHERE id = %s", (id_tarefa,)
    )
    return resultado.rowcount > 0
