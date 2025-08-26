
from db import init_db
from repository import ProductoRepository
from inventory import Inventario
from models import Producto

def pedir_entero(msg: str) -> int:
    while True:
        try:
            return int(input(msg).strip())
        except ValueError:
            print("❌ Debe ingresar un número entero.")

def pedir_flotante(msg: str) -> float:
    while True:
        try:
            return float(input(msg).strip())
        except ValueError:
            print("❌ Debe ingresar un número (use punto para decimales).")

def pedir_texto(msg: str) -> str:
    while True:
        s = input(msg).strip()
        if s:
            return s
        print("❌ No puede estar vacío.")

def menu():
    print("""
==============================
   GESTIÓN DE INVENTARIO
==============================
1) Añadir producto
2) Eliminar producto por ID
3) Actualizar CANTIDAD de un producto
4) Actualizar PRECIO de un producto
5) Buscar productos por NOMBRE
6) Mostrar TODOS los productos
7) Exportar inventario a CSV
0) Salir
""")

def main():
    init_db()
    repo = ProductoRepository()
    inv = Inventario(repo)

    while True:
        menu()
        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                print("➕ Añadir producto")
                id_ = pedir_entero("ID (entero positivo): ")
                nombre = pedir_texto("Nombre: ")
                cantidad = pedir_entero("Cantidad (>=0): ")
                precio = pedir_flotante("Precio (>=0): ")
                p = Producto(id_, nombre, cantidad, precio)
                inv.anadir(p)
                print("✅ Producto añadido correctamente.")

            elif opcion == "2":
                print("🗑️ Eliminar producto")
                id_ = pedir_entero("ID a eliminar: ")
                inv.eliminar(id_)
                print("✅ Producto eliminado.")

            elif opcion == "3":
                print("✏️ Actualizar CANTIDAD")
                id_ = pedir_entero("ID del producto: ")
                nueva = pedir_entero("Nueva cantidad: ")
                inv.actualizar_cantidad(id_, nueva)
                print("✅ Cantidad actualizada.")

            elif opcion == "4":
                print("💲 Actualizar PRECIO")
                id_ = pedir_entero("ID del producto: ")
                nuevo = pedir_flotante("Nuevo precio: ")
                inv.actualizar_precio(id_, nuevo)
                print("✅ Precio actualizado.")

            elif opcion == "5":
                texto = pedir_texto("Texto a buscar en nombre: ")
                resultados = inv.buscar_por_nombre(texto)
                if resultados:
                    print("🔎 Resultados:")
                    for p in resultados:
                        print(f" - ID {p.id} | {p.nombre} | Cant: {p.cantidad} | $ {p.precio:.2f}")
                else:
                    print("⚠️ No se encontraron coincidencias.")

            elif opcion == "6":
                print("📋 Inventario completo:")
                productos = inv.listar_todos()
                if not productos:
                    print("   (Vacío)")
                for p in productos:
                    print(f" - ID {p.id} | {p.nombre} | Cant: {p.cantidad} | $ {p.precio:.2f}")

            elif opcion == "7":
                import os
                ruta = input("Ruta del CSV (ENTER para 'inventario.csv' aquí mismo): ").strip()
                if not ruta:
                    ruta = os.path.join(os.path.dirname(__file__), "inventario.csv")
                filas = inv.exportar_csv(ruta)
                print(f"✅ CSV exportado con {filas} filas en: {ruta}")

            elif opcion == "0":
                print("👋 ¡Hasta luego!")
                break

            else:
                print("❌ Opción inválida. Intente de nuevo.")

        except Exception as e:
            print(f"❗ Error: {e}")

if __name__ == "__main__":
    main()
