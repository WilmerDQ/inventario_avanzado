
import os
import sqlite3

# Ruta de la base de datos junto al código
DB_PATH = os.path.join(os.path.dirname(__file__), "inventario.db")

def get_connection():
    """Retorna una conexión sqlite3 con row_factory para dict-like access."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Crea la tabla productos si no existe."""
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY,
                nombre TEXT NOT NULL,
                cantidad INTEGER NOT NULL CHECK (cantidad >= 0),
                precio REAL NOT NULL CHECK (precio >= 0)
            );
            """
        )
        conn.commit()
