
import sqlite3

from contextlib import contextmanager, closing
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "inventario.db"

@contextmanager
def get_connection():
    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.row_factory = sqlite3.Row

        with conn:
            yield conn

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS solicitudes (
                id INTEGER PRIMARY KEY,
                tienda TEXT NOT NULL,
                tipo TEXT NOT NULL,
                descripcion TEXT NOT NULL,
                prioridad TEXT NOT NULL,
                estado TEXT NOT NULL,
                fecha_creacion TEXT NOT NULL
            )
        """)