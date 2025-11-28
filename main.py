from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid

app = FastAPI()

tarefas = {}

class Tarefa(BaseModel):
    titulo: str
    descricao: str = ""
    concluida: bool = False

@app.get("/")
def read_root():
    """Endpoint raiz da API."""
    return {"message": "Bem-vindo à API de Tarefas! Acesse /docs para a documentação interativa."}

@app.post("/tarefas", status_code=201)
def criar_tarefa(tarefa: Tarefa):
    if len(tarefa.titulo) < 3:
        raise HTTPException(status_code=422, detail="O título deve ter pelo menos 3 caracteres.")
    
    id_tarefa = str(uuid.uuid4())
    nova_tarefa = {
        "id": id_tarefa,
        "titulo": tarefa.titulo,
        "descricao": tarefa.descricao,
        "concluida": tarefa.concluida
    }
    tarefas[id_tarefa] = nova_tarefa
    return nova_tarefa

@app.get("/tarefas")
def listar_tarefas():
    return list(tarefas.values())

@app.get("/tarefas/{id_tarefa}")
def buscar_tarefa_por_id(id_tarefa: str):
    if id_tarefa not in tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada.")
    return tarefas[id_tarefa]

@app.put("/tarefas/{id_tarefa}")
def atualizar_tarefa(id_tarefa: str, tarefa: Tarefa):
    if id_tarefa not in tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada.")
    if len(tarefa.titulo) < 3:
        raise HTTPException(status_code=422, detail="O título deve ter pelo menos 3 caracteres.")

    tarefas[id_tarefa].update({
        "titulo": tarefa.titulo,
        "descricao": tarefa.descricao,
        "concluida": tarefa.concluida
    })
    return tarefas[id_tarefa]

@app.delete("/tarefas/{id_tarefa}", status_code=204)
def deletar_tarefa(id_tarefa: str):
    if id_tarefa not in tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada.")
    del tarefas[id_tarefa]
    return