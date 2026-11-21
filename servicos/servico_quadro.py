"""Operações sobre o quadro inteiro (colunas + tarefas)."""

from banco.conexao import abrir_transacao, criar_tabelas
from constantes import COLUNAS_PADRAO
from repositorios import repositorio_colunas, repositorio_tarefas


def obter_quadro():
    with abrir_transacao() as conexao:
        return _montar_quadro(conexao)


def reiniciar_quadro():
    """Apaga todas as tarefas e colunas e recria as colunas padrão."""
    with abrir_transacao() as conexao:
        repositorio_colunas.excluir_todas(conexao)
        _inserir_colunas_padrao(conexao)
        return _montar_quadro(conexao)


def preparar_banco():
    """Cria as tabelas e as colunas padrão, sem apagar dados existentes."""
    criar_tabelas()
    with abrir_transacao() as conexao:
        _inserir_colunas_padrao(conexao)


def _montar_quadro(conexao):
    return {
        "colunas": repositorio_colunas.listar(conexao),
        "tarefas": repositorio_tarefas.listar(conexao),
    }


def _inserir_colunas_padrao(conexao):
    for coluna in COLUNAS_PADRAO:
        repositorio_colunas.inserir_se_nao_existir(conexao, coluna)
