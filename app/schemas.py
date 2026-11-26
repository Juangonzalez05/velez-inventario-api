
from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field

class Prioridad(str, Enum):
    BAJA = "Baja"
    MEDIA = "Media"
    ALTA = "Alta"

class Estado(str, Enum):
    PENDIENTE = "Pendiente"
    EN_PROCESO = "En proceso"
    RESUELTA = "Resuelta"

class SolicitudCrear(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    id: int = Field(gt=0, strict=True)
    tienda: str = Field(min_length=1)
    tipo: str = Field(min_length=1)
    descripcion: str = Field(min_length=1)
    prioridad: Prioridad
    estado: Estado

class SolicitudRespuesta(SolicitudCrear):
    fecha_creacion: datetime