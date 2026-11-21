"""Regras de negócio das tarefas."""

from banco.conexao import abrir_transacao
from constantes import (
    ID_COLUNA_PADRAO,
    PREFIXO_ID_TAREFA,
    PRIORIDADE_PADRAO,
    TAMANHO_MAXIMO_TITULO_TAREFA,
)
from erros import ErroNaoEncontrado
from identificadores import gerar_id
from repositorios import repositorio_colunas, repositorio_tarefas
from validadores import (
    validar_data_vencimento,
    validar_descricao,
    validar_id_coluna,
    validar_posicao,
    validar_prioridade,
    validar_titulo,
)


def listar_tarefas(id_coluna=None):
    with abrir_transacao() as conexao:
        if id_coluna is None:
            return repositorio_tarefas.listar(conexao)
        return repositorio_tarefas.listar_por_coluna(conexao, id_coluna)


def buscar_tarefa(id_tarefa):
    with abrir_transacao() as conexao:
        return _buscar_tarefa_existente(conexao, id_tarefa)


def criar_tarefa(dados):
    nova_tarefa = {
        "id": gerar_id(PREFIXO_ID_TAREFA),
        "title": validar_titulo(dados.get("title"), TAMANHO_MAXIMO_TITULO_TAREFA),
        "description": validar_descricao(dados.get("description", "")),
        "priority": validar_prioridade(dados.get("priority", PRIORIDADE_PADRAO)),
        "due_date": validar_data_vencimento(dados.get("dueDate")),
        "column_id": validar_id_coluna(dados.get("column", ID_COLUNA_PADRAO)),
    }

    with abrir_transacao() as conexao:
        _garantir_que_coluna_existe(conexao, nova_tarefa["column_id"])
        nova_tarefa["position"] = repositorio_tarefas.buscar_proxima_posicao(
            conexao, nova_tarefa["column_id"]
        )
        return repositorio_tarefas.inserir(conexao, nova_tarefa)


def editar_tarefa(id_tarefa, dados):
    """Altera apenas os campos enviados; os demais permanecem como estão."""
    with abrir_transacao() as conexao:
        tarefa_atual = _buscar_tarefa_existente(conexao, id_tarefa)
        dados_editados = _aplicar_alteracoes(tarefa_atual, dados)
        return repositorio_tarefas.atualizar_dados(
            conexao, id_tarefa, dados_editados
        )


def mover_tarefa(id_tarefa, dados):
    """Leva a tarefa para uma coluna; sem posição informada, vai para o fim."""
    id_coluna_destino = validar_id_coluna(dados.get("column"))

    with abrir_transacao() as conexao:
        _buscar_tarefa_existente(conexao, id_tarefa)
        _garantir_que_coluna_existe(conexao, id_coluna_destino)
        posicao_destino = _reservar_posicao(
            conexao, id_coluna_destino, dados.get("position")
        )
        return repositorio_tarefas.atualizar_localizacao(
            conexao, id_tarefa, id_coluna_destino, posicao_destino
        )


def excluir_tarefa(id_tarefa):
    with abrir_transacao() as conexao:
        foi_excluida = repositorio_tarefas.excluir(conexao, id_tarefa)

    if not foi_excluida:
        raise ErroNaoEncontrado("Tarefa não encontrada.")


def _buscar_tarefa_existente(conexao, id_tarefa):
    tarefa = repositorio_tarefas.buscar_por_id(conexao, id_tarefa)
    if tarefa is None:
        raise ErroNaoEncontrado("Tarefa não encontrada.")
    return tarefa


def _garantir_que_coluna_existe(conexao, id_coluna):
    if not repositorio_colunas.existe(conexao, id_coluna):
        raise ErroNaoEncontrado("Coluna não encontrada.")


def _aplicar_alteracoes(tarefa_atual, dados):
    data_vencimento = tarefa_atual["due_date"]
    if "dueDate" in dados:
        data_vencimento = validar_data_vencimento(dados["dueDate"])

    return {
        "title": validar_titulo(
            dados.get("title", tarefa_atual["title"]),
            TAMANHO_MAXIMO_TITULO_TAREFA,
        ),
        "description": validar_descricao(
            dados.get("description", tarefa_atual["description"])
        ),
        "priority": validar_prioridade(
            dados.get("priority", tarefa_atual["priority"])
        ),
        "due_date": data_vencimento,
    }


def _reservar_posicao(conexao, id_coluna, posicao_informada):
    if posicao_informada is None:
        return repositorio_tarefas.buscar_proxima_posicao(conexao, id_coluna)

    posicao = validar_posicao(posicao_informada)
    repositorio_tarefas.abrir_espaco(conexao, id_coluna, posicao)
    return posicao
