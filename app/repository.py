
from datetime import datetime, timezone

from app.database import get_connection
from app.schemas import SolicitudCrear, Estado, Prioridad

def crear_solicitud(solicitud: SolicitudCrear):
    datos = solicitud.model_dump(mode="json")
    datos["fecha_creacion"] = datetime.now(timezone.utc).isoformat()

    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT INTO solicitudes (
                id,
                tienda,
                tipo,
                descripcion,
                prioridad,
                estado,
                fecha_creacion
            )
            VALUES (
                :id,
                :tienda,
                :tipo,
                :descripcion,
                :prioridad,
                :estado,
                :fecha_creacion
            )
            ON CONFLICT(id) DO NOTHING
        """, datos)

        if cursor.rowcount == 0:
            return None

    return datos

def listar_solicitudes(
    estado: Estado | None = None,
    prioridad: Prioridad | None = None
):
    consulta = "SELECT * FROM solicitudes WHERE 1 = 1"
    parametros = []

    if estado is not None:
        consulta += " AND estado = ?"
        parametros.append(estado.value)

    if prioridad is not None:
        consulta += " AND prioridad = ?"
        parametros.append(prioridad.value)

    consulta += " ORDER BY id"

    with get_connection() as conn:
        resultados = conn.execute(
            consulta,
            parametros
        ).fetchall()

    return [dict(fila) for fila in resultados]