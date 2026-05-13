from Tienda import Tienda
from carrito_sencillo import Carrito
from Memoria import Memoria

# ======================== FUNCIONES DEL MENÚ ========================

def ver_catalogo(tienda):
    print("\n" + "="*50)
    print("  CATÁLOGO — SOUND OF METAL")
    print("="*50)
    for prod in tienda.PRODUCTOS:
        print(prod)
    input("\nPresiona Enter para continuar...")


def buscar_por_nombre(tienda):
    print("\n" + "="*50)
    print("  BUSCAR POR NOMBRE")
    print("="*50)
    texto = input("Escribe el nombre a buscar: ").lower().strip()
    resultado = []
    for prod in tienda.PRODUCTOS:
        if texto in prod.nombre_producto.lower():
            resultado.append(prod)
    if len(resultado) == 0:
        print("No se encontraron productos.")
    else:
        for prod in resultado:
            print(prod)
    input("\nPresiona Enter para continuar...")


# def buscar_por_categoria(tienda):
#     print("\n" + "="*50)
#     print("  BUSCAR POR CATEGORÍA")
#     print("="*50)
#
#     # Mostrar categorías disponibles
#     categorias = []
#     for prod in tienda.PRODUCTOS:
#         if prod.categoria not in categorias:
#             categorias.append(prod.categoria)
#
#     for i, cat in enumerate(categorias):
#         print(f"  [{i+1}] {cat}")
#
#     opcion = input("\nElige una categoría (número): ").strip()
#
#     try:
#         indice = int(opcion) - 1
#         categoria_elegida = categorias[indice]
#         resultado = []
#         for prod in tienda.PRODUCTOS:
#             if prod.categoria == categoria_elegida:
#                 resultado.append(prod)
#         print(f"\nProductos en '{categoria_elegida}':")
#         for prod in resultado:
#             print(prod)
#     except (ValueError, IndexError):
#         print("Opción no válida.")
#
#     input("\nPresiona Enter para continuar...")


# def filtrar_por_precio(tienda):
#     print("\n" + "="*50)
#     print("  FILTRAR POR PRECIO MÁXIMO")
#     print("="*50)
#     try:
#         precio_max = float(input("Precio máximo: $"))
#         resultado = []
#         for prod in tienda.PRODUCTOS:
#             if prod.precio <= precio_max:
#                 resultado.append(prod)
#         if len(resultado) == 0:
#             print("No se encontraron productos en ese rango.")
#         else:
#             print(f"\nProductos hasta ${precio_max:,.2f}:")
#             for prod in resultado:
#                 print(prod)
#     except ValueError:
#         print("Ingresa un número válido.")
#
#     input("\nPresiona Enter para continuar...")


def agregar_al_carrito(tienda, carrito, memoria):
    print("\n" + "="*50)
    print("  AGREGAR AL CARRITO")
    print("="*50)
    id_buscado = input("Escribe el ID del producto: ").strip()

    producto_encontrado = None
    for prod in tienda.PRODUCTOS:
        if prod.id_producto == id_buscado:
            producto_encontrado = prod
            break

    if producto_encontrado is None:
        print("Producto no encontrado.")
    else:
        carrito.agregar(producto_encontrado)
        memoria.guardar(carrito)
        print(f"✅ '{producto_encontrado.nombre_producto}' agregado al carrito.")

    input("\nPresiona Enter para continuar...")


def ver_carrito(carrito):
    print("\n" + "="*50)
    print("  MI CARRITO")
    print("="*50)
    if len(carrito.items) == 0:
        print("  El carrito está vacío.")
    else:
        carrito.mostrar()
    input("\nPresiona Enter para continuar...")


def quitar_del_carrito(carrito, memoria):
    print("\n" + "="*50)
    print("  QUITAR DEL CARRITO")
    print("="*50)
    if len(carrito.items) == 0:
        print("  El carrito está vacío.")
    else:
        carrito.mostrar()
        id_buscado = input("Escribe el ID del producto a quitar: ").strip()
        if id_buscado in carrito.items:
            carrito.quitar(id_buscado)
            memoria.guardar(carrito)
            print(f"✅ Producto eliminado del carrito.")
        else:
            print("Ese producto no está en el carrito.")
    input("\nPresiona Enter para continuar...")


def finalizar_compra(carrito, memoria):
    print("\n" + "="*50)
    print("  FINALIZAR COMPRA — SOUND OF METAL")
    print("="*50)
    if len(carrito.items) == 0:
        print("  El carrito está vacío.")
    else:
        total = 0.0
        total_items = 0
        for key, value in carrito.items.items():
            nombre   = value["Producto"].nombre_producto
            cantidad = value["cantidad"]
            precio   = value["Producto"].precio
            subtotal = precio * cantidad
            total       += subtotal
            total_items += cantidad
            print(f"  {nombre[:30]:<30}  x{cantidad}  =  ${subtotal:,.2f}")

        print("-"*50)
        print(f"  Artículos: {total_items}")
        print(f"  TOTAL:     ${total:,.2f} MXN")
        print("="*50)

        confirmar = input("\n¿Confirmar compra? (s/n): ").strip().lower()
        if confirmar == "s":
            carrito.items.clear()
            memoria.guardar(carrito)
            print("\n✅ ¡Compra realizada! Gracias por tu compra.")
        else:
            print("\nCompra cancelada.")

    input("\nPresiona Enter para continuar...")


# ======================== MAIN ========================


sound_of_metal = Tienda()
mi_carrito     = Carrito()
memoria_carrito = Memoria()

memoria_carrito.cargar(carrito=mi_carrito, productos=sound_of_metal.PRODUCTOS)

while True:
    print("\n" + "="*50)
    print("       🎷 SOUND OF METAL 🎷")
    print("="*50)
    print("  [1] Ver catálogo")
    print("  [2] Buscar por nombre")
    print("  [3] Agregar al carrito")
    print("  [4] Ver carrito")
    print("  [5] Quitar del carrito")
    print("  [6] Finalizar compra")
    # print("  [7] Buscar por categoría")
    # print("  [8] Filtrar por precio")
    print("  [0] Salir")
    print("="*50)

    opcion = input("Elige una opción: ").strip()

    if opcion == "1":
        ver_catalogo(sound_of_metal)
    elif opcion == "2":
        buscar_por_nombre(sound_of_metal)
    elif opcion == "3":
        agregar_al_carrito(sound_of_metal, mi_carrito, memoria_carrito)
    elif opcion == "4":
        ver_carrito(mi_carrito)
    elif opcion == "5":
        quitar_del_carrito(mi_carrito, memoria_carrito)
    elif opcion == "6":
        finalizar_compra(mi_carrito, memoria_carrito)
    # elif opcion == "7":
    #     buscar_por_categoria(sound_of_metal)
    # elif opcion == "8":
    #     filtrar_por_precio(sound_of_metal)
    elif opcion == "0":
        print("\n¡Hasta luego! 🎷")
        break
    else:
        print("Opción no válida, intenta de nuevo.")