
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import init_db
from app.routes import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(
    title="API de Novedades de Inventario",
    description=(
        "Prototipo para centralizar y consultar "
        "las novedades de inventario de las tiendas."
    ),
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(router)

@app.get("/", tags=["Sistema"])
def inicio():
    return {
        "mensaje": "API de Novedades de Inventario",
        "estado": "Operativa",
        "version": "1.0.0",
        "documentacion": "/docs"
    }
    