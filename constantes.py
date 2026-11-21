"""Constantes de domínio do quadro de tarefas."""

ID_COLUNA_PADRAO = "todo"

COLUNAS_PADRAO = [
    {"id": ID_COLUNA_PADRAO, "title": "Iniciar", "position": 0},
    {"id": "doing", "title": "Em Andamento", "position": 1},
    {"id": "done", "title": "Concluído", "position": 2},
]

PRIORIDADES_VALIDAS = ("baixa", "media", "alta")
PRIORIDADE_PADRAO = "baixa"

TAMANHO_MAXIMO_TITULO_COLUNA = 100
TAMANHO_MAXIMO_TITULO_TAREFA = 150

PREFIXO_ID_COLUNA = "column"
PREFIXO_ID_TAREFA = "card"
