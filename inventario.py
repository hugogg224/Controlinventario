# ==========================================
# SISTEMA DE INVENTARIO PARA UNA TIENDA
# ==========================================

# Nombre del archivo donde se guardará el inventario
ARCHIVO = "inventario.txt"

# Arreglo principal donde se almacenan los productos
inventario = []


# ==========================================
# FUNCION: CARGAR INVENTARIO DESDE ARCHIVO
# ==========================================
def cargar_inventario():

    try:
        # Abrimos el archivo en modo lectura
        with open(ARCHIVO, "r") as archivo:

            # Recorremos cada línea del archivo
            for linea in archivo:

                # Eliminamos saltos de línea y separamos por coma
                datos = linea.strip().split(",")

                # Convertimos los datos al formato correcto
                producto = {
                    "codigo": datos[0],
                    "nombre": datos[1],
                    "categoria": datos[2],
                    "stock": int(datos[3]),
                    "precio": float(datos[4])
                }

                # Agregamos el producto al inventario
                inventario.append(producto)

        print("Inventario cargado correctamente.\n")

    # Si el archivo no existe
    except FileNotFoundError:
        print("El archivo inventario.txt no existe todavía.\n")


# ==========================================
# FUNCION: GUARDAR INVENTARIO EN ARCHIVO
# ==========================================
def guardar_inventario():

    # Abrimos el archivo en modo escritura
    with open(ARCHIVO, "w") as archivo:

        # Recorremos todos los productos
        for producto in inventario:

            # Convertimos los datos a texto
            linea = (
                f"{producto['codigo']},"
                f"{producto['nombre']},"
                f"{producto['categoria']},"
                f"{producto['stock']},"
                f"{producto['precio']}\n"
            )

            # Guardamos la línea en el archivo
            archivo.write(linea)

    print("Inventario guardado correctamente.\n")


# ==========================================
# FUNCION: AGREGAR PRODUCTO
# ==========================================
def agregar_producto():

    print("\n=== AGREGAR PRODUCTO ===")

    codigo = input("Código: ")

    # Verificamos si el código ya existe
    for producto in inventario:

        if producto["codigo"] == codigo:

            print("Ese código ya está registrado.\n")
            return

    nombre = input("Nombre: ")
    categoria = input("Categoría: ")
    stock = int(input("Stock: "))
    precio = float(input("Precio: "))

    # Creamos el producto en forma de diccionario
    producto = {
        "codigo": codigo,
        "nombre": nombre,
        "categoria": categoria,
        "stock": stock,
        "precio": precio
    }

    # Agregamos el producto al inventario
    inventario.append(producto)

    print("Producto agregado correctamente.\n")


# ==========================================
# FUNCION: BUSCAR PRODUCTO POR CODIGO
# ==========================================
def buscar_producto():

    print("\n=== BUSCAR PRODUCTO ===")

    codigo = input("Ingrese el código del producto: ")

    # Recorremos el inventario
    for producto in inventario:

        # Verificamos si el código coincide
        if producto["codigo"] == codigo:

            print("\nProducto encontrado:")
            print(f"Código: {producto['codigo']}")
            print(f"Nombre: {producto['nombre']}")
            print(f"Categoría: {producto['categoria']}")
            print(f"Stock: {producto['stock']}")
            print(f"Precio: ${producto['precio']}\n")

            return

    print("Producto no encontrado.\n")


# ==========================================
# FUNCION: ACTUALIZAR STOCK
# ==========================================
def actualizar_stock():

    print("\n=== ACTUALIZAR STOCK ===")

    codigo = input("Ingrese el código del producto: ")

    for producto in inventario:

        if producto["codigo"] == codigo:

            cantidad = int(input("Cantidad a agregar: "))

            # Sumamos al stock actual
            producto["stock"] += cantidad

            print("Stock actualizado correctamente.\n")
            return

    print("Producto no encontrado.\n")


# ==========================================
# FUNCION: VENDER PRODUCTO
# ==========================================
def vender_producto():

    print("\n=== VENDER PRODUCTO ===")

    codigo = input("Ingrese el código del producto: ")

    for producto in inventario:

        if producto["codigo"] == codigo:

            cantidad = int(input("Cantidad a vender: "))

            # Verificamos si hay suficiente stock
            if producto["stock"] >= cantidad:

                # Restamos del stock
                producto["stock"] -= cantidad

                total = cantidad * producto["precio"]

                print(f"Venta realizada correctamente.")
                print(f"Total a pagar: ${total}\n")

            else:
                print("No hay suficiente stock.\n")

            return

    print("Producto no encontrado.\n")


# ==========================================
# FUNCION: MOSTRAR INVENTARIO
# ==========================================
def mostrar_inventario():

    print("\n=== INVENTARIO ===")

    # Verificamos si el inventario está vacío
    if len(inventario) == 0:
        print("No hay productos registrados.\n")
        return

    # Mostramos todos los productos
    for producto in inventario:

        print(
            f"Código: {producto['codigo']} | "
            f"Nombre: {producto['nombre']} | "
            f"Categoría: {producto['categoria']} | "
            f"Stock: {producto['stock']} | "
            f"Precio: ${producto['precio']}"
        )

    print()


# ==========================================
# FUNCION: ELIMINAR PRODUCTO
# ==========================================
def eliminar_producto():

    print("\n=== ELIMINAR PRODUCTO ===")

    codigo = input("Ingrese el código del producto: ")

    # Recorremos el inventario
    for producto in inventario:

        # Verificamos si el producto existe
        if producto["codigo"] == codigo:

            # Eliminamos el producto
            inventario.remove(producto)

            print("Producto eliminado correctamente.\n")
            return

    print("Producto no encontrado.\n")


# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================

# Cargamos el inventario al iniciar
cargar_inventario()

while True:

    print("====== SISTEMA DE INVENTARIO ======")
    print("1. Agregar producto")
    print("2. Buscar producto")
    print("3. Actualizar stock")
    print("4. Vender producto")
    print("5. Mostrar inventario")
    print("6. Eliminar producto")
    print("7. Guardar y salir")

    opcion = input("Seleccione una opción: ")

    # MENÚ
    if opcion == "1":
        agregar_producto()

    elif opcion == "2":
        buscar_producto()

    elif opcion == "3":
        actualizar_stock()

    elif opcion == "4":
        vender_producto()

    elif opcion == "5":
        mostrar_inventario()

    elif opcion == "6":
        eliminar_producto()

    elif opcion == "7":

        # Guardamos antes de salir
        guardar_inventario()

        print("Saliendo del sistema...")
        break

    else:
        print("Opción inválida.\n")