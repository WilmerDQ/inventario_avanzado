
from typing import List, Optional
from models import Producto
from db import get_connection

class ProductoRepository:
    """Capa de acceso a datos (SQLite) para Producto."""

    def insert(self, producto: Producto) -> None:
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO productos (id, nombre, cantidad, precio) VALUES (?, ?, ?, ?)",
                (producto.id, producto.nombre.strip(), producto.cantidad, producto.precio),
            )
            conn.commit()

    def update(self, producto: Producto) -> None:
        with get_connection() as conn:
            conn.execute(
                "UPDATE productos SET nombre = ?, cantidad = ?, precio = ? WHERE id = ?",
                (producto.nombre.strip(), producto.cantidad, producto.precio, producto.id),
            )
            conn.commit()

    def update_cantidad(self, id_: int, cantidad: int) -> None:
        with get_connection() as conn:
            conn.execute(
                "UPDATE productos SET cantidad = ? WHERE id = ?",
                (cantidad, id_),
            )
            conn.commit()

    def update_precio(self, id_: int, precio: float) -> None:
        with get_connection() as conn:
            conn.execute(
                "UPDATE productos SET precio = ? WHERE id = ?",
                (precio, id_),
            )
            conn.commit()

    def delete(self, id_: int) -> int:
        with get_connection() as conn:
            cur = conn.execute("DELETE FROM productos WHERE id = ?", (id_,))
            conn.commit()
            return cur.rowcount

    def get_by_id(self, id_: int) -> Optional[Producto]:
        with get_connection() as conn:
            cur = conn.execute("SELECT * FROM productos WHERE id = ?", (id_,))
            row = cur.fetchone()
            if row:
                return Producto(int(row["id"]), row["nombre"], int(row["cantidad"]), float(row["precio"]))
            return None

    def find_by_name(self, query: str) -> List[Producto]:
        like = f"%{query.strip()}%"
        with get_connection() as conn:
            cur = conn.execute("SELECT * FROM productos WHERE lower(nombre) LIKE lower(?) ORDER BY nombre ASC", (like,))
            rows = cur.fetchall()
            return [Producto(int(r["id"]), r["nombre"], int(r["cantidad"]), float(r["precio"])) for r in rows]

    def get_all(self) -> List[Producto]:
        with get_connection() as conn:
            cur = conn.execute("SELECT * FROM productos ORDER BY id ASC")
            rows = cur.fetchall()
            return [Producto(int(r["id"]), r["nombre"], int(r["cantidad"]), float(r["precio"])) for r in rows]
