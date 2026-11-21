"""Testes das rotas de tarefas (RF01 a RF08)."""

ID_INEXISTENTE = "card-inexistente"


# RF01, RF07 e RF08 – cadastro com prioridade e data de vencimento


def test_cria_tarefa_com_todos_os_campos(cliente):
    resposta = cliente.post(
        "/api/tarefas",
        json={
            "title": "  Entregar relatório  ",
            "description": "Versão final",
            "priority": "alta",
            "dueDate": "2026-12-01",
        },
    )

    tarefa = resposta.get_json()
    assert resposta.status_code == 201
    assert tarefa["id"].startswith("card-")
    assert tarefa["title"] == "Entregar relatório"
    assert tarefa["description"] == "Versão final"
    assert tarefa["priority"] == "alta"
    assert tarefa["dueDate"] == "2026-12-01"
    assert tarefa["column"] == "todo"
    assert tarefa["position"] == 0


def test_cria_tarefa_apenas_com_titulo_usando_valores_padrao(cliente):
    tarefa = cliente.post("/api/tarefas", json={"title": "Simples"}).get_json()

    assert tarefa["description"] == ""
    assert tarefa["priority"] == "baixa"
    assert tarefa["dueDate"] is None
    assert tarefa["column"] == "todo"


def test_data_vazia_enviada_pelo_formulario_vira_sem_prazo(criar_tarefa):
    assert criar_tarefa(dueDate="")["dueDate"] is None


def test_novas_tarefas_entram_no_fim_da_coluna(criar_tarefa):
    posicoes = [criar_tarefa()["position"] for _ in range(3)]

    assert posicoes == [0, 1, 2]


def test_rejeita_tarefa_sem_titulo(cliente):
    resposta = cliente.post("/api/tarefas", json={"title": "   "})

    assert resposta.status_code == 400
    assert resposta.get_json() == {"erro": "O título é obrigatório."}


def test_rejeita_titulo_maior_que_o_limite_do_banco(cliente):
    resposta = cliente.post("/api/tarefas", json={"title": "a" * 151})

    assert resposta.status_code == 400


def test_rejeita_prioridade_invalida(cliente):
    resposta = cliente.post(
        "/api/tarefas", json={"title": "Tarefa", "priority": "urgente"}
    )

    assert resposta.status_code == 400


def test_rejeita_data_de_vencimento_invalida(cliente):
    resposta = cliente.post(
        "/api/tarefas", json={"title": "Tarefa", "dueDate": "31/12/2026"}
    )

    assert resposta.status_code == 400


def test_rejeita_tarefa_em_coluna_inexistente(cliente):
    resposta = cliente.post(
        "/api/tarefas", json={"title": "Tarefa", "column": "nao-existe"}
    )

    assert resposta.status_code == 404
    assert resposta.get_json() == {"erro": "Coluna não encontrada."}


def test_rejeita_corpo_que_nao_e_json(cliente):
    resposta = cliente.post("/api/tarefas", data="texto solto")

    assert resposta.status_code == 400


# RF02 e RF05 – visualização e organização por colunas


def test_lista_todas_as_tarefas(cliente, criar_tarefa):
    criar_tarefa(title="Primeira")
    criar_tarefa(title="Segunda")

    tarefas = cliente.get("/api/tarefas").get_json()

    assert [tarefa["title"] for tarefa in tarefas] == ["Primeira", "Segunda"]


def test_lista_tarefas_filtrando_por_coluna(cliente, criar_tarefa):
    criar_tarefa(title="A fazer")
    criar_tarefa(title="Fazendo", column="doing")

    tarefas = cliente.get("/api/tarefas?column=doing").get_json()

    assert [tarefa["title"] for tarefa in tarefas] == ["Fazendo"]


def test_busca_tarefa_por_id(cliente, criar_tarefa):
    tarefa = criar_tarefa()

    resposta = cliente.get(f"/api/tarefas/{tarefa['id']}")

    assert resposta.status_code == 200
    assert resposta.get_json() == tarefa


def test_busca_de_tarefa_inexistente_retorna_404(cliente):
    resposta = cliente.get(f"/api/tarefas/{ID_INEXISTENTE}")

    assert resposta.status_code == 404
    assert resposta.get_json() == {"erro": "Tarefa não encontrada."}


# RF03 – edição


def test_edita_somente_os_campos_enviados(cliente, criar_tarefa):
    tarefa = criar_tarefa(description="Original", dueDate="2026-12-01")

    resposta = cliente.patch(
        f"/api/tarefas/{tarefa['id']}",
        json={"title": "Novo título", "priority": "media"},
    )

    tarefa_editada = resposta.get_json()
    assert resposta.status_code == 200
    assert tarefa_editada["title"] == "Novo título"
    assert tarefa_editada["priority"] == "media"
    assert tarefa_editada["description"] == "Original"
    assert tarefa_editada["dueDate"] == "2026-12-01"


def test_edicao_permite_remover_a_data_de_vencimento(cliente, criar_tarefa):
    tarefa = criar_tarefa(dueDate="2026-12-01")

    resposta = cliente.patch(
        f"/api/tarefas/{tarefa['id']}", json={"dueDate": None}
    )

    assert resposta.get_json()["dueDate"] is None


def test_edicao_rejeita_titulo_vazio(cliente, criar_tarefa):
    tarefa = criar_tarefa()

    resposta = cliente.patch(f"/api/tarefas/{tarefa['id']}", json={"title": ""})

    assert resposta.status_code == 400


def test_edicao_de_tarefa_inexistente_retorna_404(cliente):
    resposta = cliente.patch(
        f"/api/tarefas/{ID_INEXISTENTE}", json={"title": "Novo"}
    )

    assert resposta.status_code == 404


# RF04 – exclusão


def test_exclui_tarefa(cliente, criar_tarefa):
    tarefa = criar_tarefa()

    resposta = cliente.delete(f"/api/tarefas/{tarefa['id']}")

    assert resposta.status_code == 204
    assert cliente.get("/api/tarefas").get_json() == []


def test_exclusao_de_tarefa_inexistente_retorna_404(cliente):
    resposta = cliente.delete(f"/api/tarefas/{ID_INEXISTENTE}")

    assert resposta.status_code == 404


# RF06 – movimentação entre colunas


def test_move_tarefa_para_o_fim_de_outra_coluna(cliente, criar_tarefa):
    criar_tarefa(title="Já estava", column="doing")
    tarefa = criar_tarefa(title="Movida")

    resposta = cliente.patch(
        f"/api/tarefas/{tarefa['id']}/mover", json={"column": "doing"}
    )

    tarefa_movida = resposta.get_json()
    assert resposta.status_code == 200
    assert tarefa_movida["column"] == "doing"
    assert tarefa_movida["position"] == 1


def test_move_tarefa_para_posicao_especifica(cliente, criar_tarefa):
    criar_tarefa(title="Primeira", column="doing")
    criar_tarefa(title="Segunda", column="doing")
    tarefa = criar_tarefa(title="Movida")

    cliente.patch(
        f"/api/tarefas/{tarefa['id']}/mover",
        json={"column": "doing", "position": 1},
    )

    tarefas = cliente.get("/api/tarefas?column=doing").get_json()
    assert [t["title"] for t in tarefas] == ["Primeira", "Movida", "Segunda"]


def test_reordena_tarefa_dentro_da_mesma_coluna(cliente, criar_tarefa):
    criar_tarefa(title="Primeira")
    criar_tarefa(title="Segunda")
    tarefa = criar_tarefa(title="Terceira")

    cliente.patch(
        f"/api/tarefas/{tarefa['id']}/mover",
        json={"column": "todo", "position": 0},
    )

    tarefas = cliente.get("/api/tarefas?column=todo").get_json()
    assert [t["title"] for t in tarefas] == ["Terceira", "Primeira", "Segunda"]


def test_movimentacao_rejeita_coluna_inexistente(cliente, criar_tarefa):
    tarefa = criar_tarefa()

    resposta = cliente.patch(
        f"/api/tarefas/{tarefa['id']}/mover", json={"column": "nao-existe"}
    )

    assert resposta.status_code == 404


def test_movimentacao_exige_coluna(cliente, criar_tarefa):
    tarefa = criar_tarefa()

    resposta = cliente.patch(f"/api/tarefas/{tarefa['id']}/mover", json={})

    assert resposta.status_code == 400


def test_movimentacao_rejeita_posicao_negativa(cliente, criar_tarefa):
    tarefa = criar_tarefa()

    resposta = cliente.patch(
        f"/api/tarefas/{tarefa['id']}/mover",
        json={"column": "doing", "position": -1},
    )

    assert resposta.status_code == 400


def test_movimentacao_de_tarefa_inexistente_retorna_404(cliente):
    resposta = cliente.patch(
        f"/api/tarefas/{ID_INEXISTENTE}/mover", json={"column": "doing"}
    )

    assert resposta.status_code == 404
