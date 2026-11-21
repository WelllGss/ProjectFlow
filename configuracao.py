"""Configurações da aplicação, lidas das variáveis de ambiente."""

import os

from dotenv import load_dotenv

load_dotenv()

ORIGEM_FRONTEND_PADRAO = "http://localhost:5173"


def obter_url_banco():
    url_banco = os.environ.get("DATABASE_URL")
    if not url_banco:
        raise RuntimeError("Defina a variável de ambiente DATABASE_URL.")
    return url_banco


def obter_origens_permitidas():
    origens = os.environ.get("ORIGENS_PERMITIDAS", ORIGEM_FRONTEND_PADRAO)
    return [origem.strip() for origem in origens.split(",")]
