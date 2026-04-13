# -*- coding: utf-8 -*-

from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

# =========================
# Base de datos simulada (10 libros)
# =========================
libros_db = {
    0: {"titulo": "1984", "autor": "George Orwell"},
    1: {"titulo": "El principito", "autor": "Antoine de Saint-Exupery"},
    2: {"titulo": "Cien anios de soledad", "autor": "Gabriel Garcia Marquez"},
    3: {"titulo": "Don Quijote de la Mancha", "autor": "Miguel de Cervantes"},
    4: {"titulo": "La odisea", "autor": "Homero"},
    5: {"titulo": "Hamlet", "autor": "William Shakespeare"},
    6: {"titulo": "El codigo Da Vinci", "autor": "Dan Brown"},
    7: {"titulo": "Harry Potter", "autor": "J.K. Rowling"},
    8: {"titulo": "El senor de los anillos", "autor": "J.R.R. Tolkien"},
    9: {"titulo": "Orgullo y prejuicio", "autor": "Jane Austen"}
}

# =========================
# Endpoint raiz
# =========================
@app.get("/")
def inicio():
    return {"mensaje": "API funcionando correctamente"}

# =========================
# GET libros
# =========================
@app.get("/libros")
def obtener_libros():
    return {"data": libros_db}

# =========================
# GET por id
# =========================
@app.get("/libros/{libro_id}")
def obtener_libro(libro_id: int):
    return {"libro": libros_db[libro_id]}

# =========================
# GET validado (404)
# =========================
@app.get("/libros-validado/{libro_id}")
def obtener_libro_validado(libro_id: int):
    if libro_id in libros_db:
        return {"libro": libros_db[libro_id]}
    else:
        raise HTTPException(
            status_code=404,
            detail={"mensaje": "Libro no encontrado", "id": libro_id}
        )

# =========================
# POST params
# =========================
@app.post("/agregar-libro")
def agregar_libro(titulo: str, autor: str):
    nuevo_id = len(libros_db)
    libros_db[nuevo_id] = {"titulo": titulo, "autor": autor}
    return {"id": nuevo_id, "data": libros_db[nuevo_id]}

# =========================
# Modelo salida
# =========================
class LibroSalida(BaseModel):
    id: int
    titulo: str
    autor: str

# =========================
# POST con modelo
# =========================
@app.post("/crear-libro-modelo", response_model=LibroSalida, status_code=201)
def crear_libro_modelo(titulo: str, autor: str):
    nuevo_id = len(libros_db)
    libros_db[nuevo_id] = {"titulo": titulo, "autor": autor}
    return {"id": nuevo_id, "titulo": titulo, "autor": autor}

# =========================
# Modelo validado
# =========================
class LibroValidado(BaseModel):
    id: int = Field(ge=0)
    titulo: str = Field(min_length=3)
    autor: str | None = None

# =========================
# Modelo entrada
# =========================
class LibroEntrada(BaseModel):
    titulo: str
    autor: str
    paginas: int = Field(gt=0)

# =========================
# POST JSON
# =========================
@app.post("/libros-body", response_model=LibroValidado, status_code=201)
def crear_libro_body(libro: LibroEntrada):
    nuevo_id = len(libros_db)
    libros_db[nuevo_id] = {
        "titulo": libro.titulo,
        "autor": libro.autor
    }
    return {
        "id": nuevo_id,
        "titulo": libro.titulo,
        "autor": libro.autor
    }
