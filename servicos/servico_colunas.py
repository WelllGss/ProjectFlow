"""Regras de negócio das colunas do quadro."""

from banco.conexao import abrir_transacao
from constantes import PREFIXO_ID_COLUNA, TAMANHO_MAXIMO_TITULO_COLUNA
from identificadores import gerar_id
from repositorios import repositorio_colunas
from validadores import validar_titulo


def listar_colunas():
    with abrir_transacao() as conexao:
        return repositorio_colunas.listar(conexao)


def criar_coluna(dados):
    titulo = validar_titulo(dados.get("title"), TAMANHO_MAXIMO_TITULO_COLUNA)

    with abrir_transacao() as conexao:
        nova_coluna = {
            "id": gerar_id(PREFIXO_ID_COLUNA),
            "title": titulo,
            "position": repositorio_colunas.buscar_proxima_posicao(conexao),
        }
        return repositorio_colunas.inserir(conexao, nova_coluna)
