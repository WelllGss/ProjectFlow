"""Validação dos dados recebidos pela API.

Cada função devolve o valor pronto para uso ou lança ErroValidacao.
"""

from datetime import date

from constantes import PRIORIDADES_VALIDAS
from erros import ErroValidacao


def validar_titulo(valor, tamanho_maximo):
    if not isinstance(valor, str) or not valor.strip():
        raise ErroValidacao("O título é obrigatório.")

    titulo = valor.strip()
    if len(titulo) > tamanho_maximo:
        raise ErroValidacao(
            f"O título deve ter no máximo {tamanho_maximo} caracteres."
        )
    return titulo


def validar_descricao(valor):
    if not isinstance(valor, str):
        raise ErroValidacao("A descrição deve ser um texto.")
    return valor.strip()


def validar_prioridade(valor):
    if valor not in PRIORIDADES_VALIDAS:
        opcoes = ", ".join(PRIORIDADES_VALIDAS)
        raise ErroValidacao(f"A prioridade deve ser uma destas: {opcoes}.")
    return valor


def validar_data_vencimento(valor):
    if valor in (None, ""):
        return None

    try:
        return date.fromisoformat(valor)
    except (TypeError, ValueError):
        raise ErroValidacao(
            "A data de vencimento deve estar no formato AAAA-MM-DD."
        ) from None


def validar_id_coluna(valor):
    if not isinstance(valor, str) or not valor:
        raise ErroValidacao("A coluna é obrigatória.")
    return valor


def validar_posicao(valor):
    eh_inteiro = isinstance(valor, int) and not isinstance(valor, bool)
    if not eh_inteiro or valor < 0:
        raise ErroValidacao("A posição deve ser um número inteiro não negativo.")
    return valor
