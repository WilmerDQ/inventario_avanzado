
from typing import Dict, List
from models import Producto
from repository import ProductoRepository

class Inventario:
    """Inventario con caché en memoria (dict) y persistencia en SQLite."""

    def __init__(self, repo: ProductoRepository):
        self.repo = repo
        # Colección primaria: dict[id -> Producto] para O(1) al acceder
        self.items: Dict[int, Producto] = {p.id: p for p in self.repo.get_all()}

    # --- Operaciones CRUD ---
    def anadir(self, producto: Producto) -> None:
        if producto.id in self.items:
            raise ValueError(f"Ya existe un producto con ID {producto.id}.")
        self.repo.insert(producto)
        self.items[producto.id] = producto

    def eliminar(self, id_: int) -> None:
        if id_ not in self.items:
            raise KeyError(f"No existe un producto con ID {id_}.")
        affected = self.repo.delete(id_)
        if affected == 0:
            raise RuntimeError("No se pudo eliminar en la base de datos.")
        del self.items[id_]

    def actualizar_cantidad(self, id_: int, nueva_cantidad: int) -> None:
        if id_ not in self.items:
            raise KeyError(f"No existe un producto con ID {id_}.")
        if nueva_cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")
        self.repo.update_cantidad(id_, nueva_cantidad)
        p = self.items[id_]
        self.items[id_] = Producto(p.id, p.nombre, nueva_cantidad, p.precio)

    def actualizar_precio(self, id_: int, nuevo_precio: float) -> None:
        if id_ not in self.items:
            raise KeyError(f"No existe un producto con ID {id_}.")
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        self.repo.update_precio(id_, nuevo_precio)
        p = self.items[id_]
        self.items[id_] = Producto(p.id, p.nombre, p.cantidad, float(nuevo_precio))

    # --- Consultas ---
    def buscar_por_nombre(self, texto: str) -> List[Producto]:
        # Consultamos la BD (LIKE) y sincronizamos caché con resultados actualizados.
        productos = self.repo.find_by_name(texto)
        for p in productos:
            self.items[p.id] = p
        return productos

    def listar_todos(self) -> List[Producto]:
        # Refrescamos desde la BD para asegurar consistencia (opcional)
        productos = self.repo.get_all()
        self.items = {p.id: p for p in productos}
        return productos

    # --- Utilidad opcional ---
    def exportar_csv(self, ruta: str) -> int:
        """Exporta inventario actual a CSV. Retorna cantidad de filas exportadas."""
        import csv
        try:
            productos = self.listar_todos()
            with open(ruta, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["id", "nombre", "cantidad", "precio"])
                for p in productos:
                    writer.writerow([p.id, p.nombre, p.cantidad, f"{p.precio:.2f}"])
            return len(productos)
        except PermissionError:
            raise PermissionError("Permiso denegado al escribir el archivo CSV. Cierre el archivo si está abierto.")
        except FileNotFoundError:
            raise FileNotFoundError("Ruta no válida para exportar el CSV.")
