from fastapi import FastAPI

app = FastAPI()

imagenes = []

@app.post("/imagenes")
def agregar(imagen: dict):
    imagenes.append(imagen)
    return {"mensaje": "Imagen agregada"}

@app.get("/imagenes")
def listar():
    return imagenes

@app.get("/imagenes/{id}")
def leer(id: int):
    return {"id": id}

@app.put("/imagenes/{id}")
def modificar(id: int, imagen: dict):
    return {"mensaje": f"Imagen {id} modificada"}

@app.delete("/imagenes/{id}")
def eliminar(id: int):
    return {"mensaje": f"Imagen {id} eliminada"}
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def inicio():
    return {"mensaje": "Sistema de Procesamiento de Imágenes"}