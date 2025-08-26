
# Sistema Avanzado de Gestión de Inventario (Consola + SQLite)

Proyecto de ejemplo (Ferretería/Librería/Panadería) para gestionar inventario aplicando **POO**, **colecciones** y **persistencia en SQLite**.

## Estructura
```
inventario_avanzado/
├── .gitignore
├── README.md
├── requirements.txt
├── db.py
├── repository.py
├── models.py
├── inventory.py
└── main.py
```
- `models.py`: Clase `Producto` con validaciones básicas.
- `repository.py`: Capa de acceso a datos (CRUD en SQLite).
- `inventory.py`: Clase `Inventario` que usa **diccionario** (`dict`) como caché en memoria para acceso rápido, delegando persistencia al repositorio.
- `main.py`: Menú de consola para operar el sistema.
- `db.py`: Utilidades de conexión e inicialización de la base de datos.

## Requisitos
- Python 3.10+ (no requiere paquetes externos).

## Ejecutar
```bash
# (Opcional) crear entorno virtual
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# Linux/Mac
source .venv/bin/activate

# Entrar a la carpeta del proyecto
cd inventario_avanzado

# Iniciar la BD y correr el programa
python main.py
```

## Funcionalidades
- Añadir productos (ID único, nombre, cantidad, precio).
- Eliminar producto por ID.
- Actualizar **cantidad** o **precio**.
- Buscar por **nombre** (coincidencia parcial, no sensible a mayúsculas).
- Listar todo el inventario.
- Exportar a CSV (opcional, desde el menú).

## Cómo se aplican los requisitos
- **POO**: Clases `Producto` y `Inventario` separadas; `Inventario` compone un `ProductoRepository`.
- **Colecciones**: `Inventario` mantiene un **diccionario** (`id -> Producto`) como caché para acceso O(1) y sincroniza con SQLite.
- **CRUD + SQLite**: `repository.py` implementa `insert`, `update`, `delete`, `get`, `find_by_name`, `get_all`.
- **Menú interactivo**: `main.py` provee interfaz de consola con validación de entradas y manejo de errores controlado.

## Notas
- La base `inventario.db` se crea automáticamente en la misma carpeta la primera vez que se ejecuta el programa.
- Se usan restricciones en la tabla (`CHECK`) para evitar valores negativos.
- El código está comentado para facilitar su defensa en presentación.
