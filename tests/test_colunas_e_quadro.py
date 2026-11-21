"""Testes das rotas de colunas e do quadro inteiro."""

TITULOS_PADRAO = ["Iniciar", "Em Andamento", "Concluído"]


def test_lista_colunas_padrao_na_ordem(cliente):
    colunas = cliente.get("/api/colunas").get_json()

    assert [coluna["id"] for coluna in colunas] == ["todo", "doing", "done"]
    assert [coluna["title"] for coluna in colunas] == TITULOS_PADRAO


def test_cria_coluna_no_fim_do_quadro(cliente):
    resposta = cliente.post("/api/colunas", json={"title": "Revisão"})

    coluna = resposta.get_json()
    assert resposta.status_code == 201
    assert coluna["id"].startswith("column-")
    assert coluna["title"] == "Revisão"
    assert coluna["position"] == 3


def test_rejeita_coluna_sem_titulo(cliente):
    resposta = cliente.post("/api/colunas", json={})

    assert resposta.status_code == 400


def test_quadro_traz_colunas_e_tarefas_em_uma_requisicao(cliente, criar_tarefa):
    tarefa = criar_tarefa()

    quadro = cliente.get("/api/quadro").get_json()

    assert len(quadro["colunas"]) == 3
    assert quadro["tarefas"] == [tarefa]


def test_reiniciar_apaga_tarefas_e_restaura_colunas_padrao(cliente, criar_tarefa):
    criar_tarefa()
    cliente.post("/api/colunas", json={"title": "Extra"})

    resposta = cliente.post("/api/quadro/reiniciar")

    quadro = resposta.get_json()
    assert resposta.status_code == 200
    assert [coluna["title"] for coluna in quadro["colunas"]] == TITULOS_PADRAO
    assert quadro["tarefas"] == []


def test_rota_desconhecida_responde_erro_em_json(cliente):
    resposta = cliente.get("/api/rota-que-nao-existe")

    assert resposta.status_code == 404
    assert "erro" in resposta.get_json()
