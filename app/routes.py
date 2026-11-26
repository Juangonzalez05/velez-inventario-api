
from fastapi import APIRouter, HTTPException, status

from app.schemas import (
    SolicitudCrear,
    SolicitudRespuesta,
    Estado,
    Prioridad
)
from app.repository import (
    crear_solicitud,
    listar_solicitudes
)

router = APIRouter(
    prefix="/solicitudes",
    tags=["Solicitudes"]
)

@router.post(
    "",
    response_model=SolicitudRespuesta,
    status_code=status.HTTP_201_CREATED
)
def registrar(solicitud: SolicitudCrear):
    resultado = crear_solicitud(solicitud)

    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Ya existe una solicitud con ID {solicitud.id}"
        )

    return resultado

@router.get(
    "",
    response_model=list[SolicitudRespuesta]
)
def consultar(
    estado: Estado | None = None,
    prioridad: Prioridad | None = None
):
    return listar_solicitudes(estado, prioridad)