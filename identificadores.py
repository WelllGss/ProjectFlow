"""Geração de identificadores únicos."""

from uuid import uuid4


def gerar_id(prefixo):
    return f"{prefixo}-{uuid4().hex}"
