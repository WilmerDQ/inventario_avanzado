
from dataclasses import dataclass

@dataclass(slots=True)
class Producto:
    id: int
    nombre: str
    cantidad: int
    precio: float

    def __post_init__(self):
        # Validaciones básicas
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("El ID debe ser un entero positivo.")
        if not isinstance(self.nombre, str) or not self.nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")
        if not isinstance(self.cantidad, int) or self.cantidad < 0:
            raise ValueError("La cantidad debe ser un entero >= 0.")
        try:
            self.precio = float(self.precio)
        except Exception as exc:
            raise ValueError("El precio debe ser numérico.") from exc
        if self.precio < 0:
            raise ValueError("El precio debe ser >= 0.0")
