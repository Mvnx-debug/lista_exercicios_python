from fastapi import FastAPI
import dados


app = FastAPI()

@app.get("/usuarios")

def obter_usuarios():
    """
    Endpoint GET que retorna usuarios em JSON
    """
    usuarios = dados.criar_dicionario_usuario(dados.nomes)
    return usuarios
    