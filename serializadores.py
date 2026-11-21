"""Tradução dos registros do banco para o formato JSON usado pelo front-end."""


def serializar_coluna(coluna):
    return {
        "id": coluna["id"],
        "title": coluna["title"],
        "position": coluna["position"],
    }


def serializar_tarefa(tarefa):
    return {
        "id": tarefa["id"],
        "title": tarefa["title"],
        "description": tarefa["description"],
        "priority": tarefa["priority"],
        "dueDate": _formatar_data(tarefa["due_date"]),
        "column": tarefa["column_id"],
        "position": tarefa["position"],
    }


def serializar_quadro(quadro):
    return {
        "colunas": [serializar_coluna(coluna) for coluna in quadro["colunas"]],
        "tarefas": [serializar_tarefa(tarefa) for tarefa in quadro["tarefas"]],
    }


def _formatar_data(data):
    return data.isoformat() if data else None
