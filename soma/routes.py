from fastapi import FastAPI
import lista

app = FastAPI()

@app.get("/soma")

def soma_numeros():
    numeros = lista.somar_lista(lista.num)
    return {"soma": numeros}