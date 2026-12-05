#Configuração da primeira API

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def inicio():
    return {"mensagem": "API funcionando!"}

# Lista dos pratos do restaurante
pratos = [
    {"id": 1, "nome": "Baião de Dois", "preco": 35.0},
    {"id": 2, "nome": "Carne de Sol", "preco": 45.0},
    {"id": 3, "nome": "Tapioca", "preco": 15.0},
]

# Rota que mostra todos os pratos
@app.get("/pratos")
def listar_pratos():
    return pratos

# Rota que mostra um prato pelo id
@app.get("/pratos/{prato_id}")
def buscar_prato(prato_id: int):
    for prato in pratos:
        if prato["id"] == prato_id:
            return prato
    return {"erro": "Prato não encontrado"}