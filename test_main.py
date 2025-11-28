from fastapi.testclient import TestClient
from main import app, tarefas

import unittest

from main import * 

client = TestClient(app)

def limpar_banco():
    tarefas.clear()

def test_criar_tarefa_sucesso():
    limpar_banco()
    resposta = client.post("/tarefas", json={"titulo": "Estudar"})
    assert resposta.status_code == 201
    dados = resposta.json()
    assert "id" in dados
    assert dados["titulo"] == "Estudar"
    assert dados["concluida"] == False

def test_criar_tarefa_sem_titulo():
    limpar_banco()
    resposta = client.post("/tarefas", json={"descricao": "sem título"})
    assert resposta.status_code == 422

def test_listar_tarefas_vazio():
    limpar_banco()
    resposta = client.get("/tarefas")
    assert resposta.status_code == 200
    assert resposta.json() == []

def test_listar_tarefas_com_itens():
    limpar_banco()
    client.post("/tarefas", json={"titulo": "Tarefa 1"})
    client.post("/tarefas", json={"titulo": "Tarefa 2"})
    resposta = client.get("/tarefas")
    assert len(resposta.json()) == 2

def test_buscar_tarefa_existente():
    limpar_banco()
    post = client.post("/tarefas", json={"titulo": "Buscar"})
    id_tarefa = post.json()["id"]
    resposta = client.get(f"/tarefas/{id_tarefa}")
    assert resposta.status_code == 200
    assert resposta.json()["id"] == id_tarefa

def test_buscar_tarefa_inexistente():
    limpar_banco()
    resposta = client.get("/tarefas/nao_existe")
    assert resposta.status_code == 404

def test_atualizar_tarefa_sucesso():
    limpar_banco()
    post = client.post("/tarefas", json={"titulo": "Antigo"})
    id_tarefa = post.json()["id"]
    resposta = client.put(f"/tarefas/{id_tarefa}", json={"titulo": "Novo", "descricao": "Feito", "concluida": True})
    dados = resposta.json()
    assert resposta.status_code == 200
    assert dados["titulo"] == "Novo"
    assert dados["concluida"] == True

def test_atualizar_tarefa_inexistente():
    limpar_banco()
    resposta = client.put("/tarefas/semid", json={"titulo": "Nada", "descricao": "", "concluida": False})
    assert resposta.status_code == 404

def test_deletar_tarefa_sucesso():
    limpar_banco()
    post = client.post("/tarefas", json={"titulo": "Apagar"})
    id_tarefa = post.json()["id"]
    delete = client.delete(f"/tarefas/{id_tarefa}")
    assert delete.status_code == 204
    get = client.get(f"/tarefas/{id_tarefa}")
    assert get.status_code == 404

def test_deletar_tarefa_inexistente():
    limpar_banco()
    resposta = client.delete("/tarefas/nao_existe")
    assert resposta.status_code == 404


if __name__ == "__main__":
    unittest.main()