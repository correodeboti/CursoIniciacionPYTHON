# Importar el módulo SQLITE3
import sqlite3
# Conectar a la base de datos / Crearla
conexion = sqlite3.connect("inventario.db")
# Crear un cursor para interactuar con la base de datos
cursor = conexion.cursor()
# Crea la tabla de productos si no existe
cursor.execute("""
    CREATE TABLE IF NOT EXISTS productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        categoria TEXT NOT NULL,
        cantidad INTEGER NOT NULL,
        precio REAL NOT NULL
    )
""")
# Confirma creación / Cierra conexión
conexion.commit()

# Función de buscar si existe un producto OK
def existe_producto(nombre_producto):
    cursor.execute("SELECT * FROM productos WHERE nombre = ?", (nombre_producto,))
    return cursor.fetchone() is not None

# OPCIÓN 1. Función de alta de productos nuevos OK
def alta_productos():
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    print("\n\t** Alta de productos nuevos **\n")
    nombre = input("Ingrese el nombre del producto: ").capitalize()
    cursor.execute("SELECT * FROM productos WHERE nombre = ?", (nombre,))
    resultado = cursor.fetchone()
    if resultado != None:
        print("\nProducto YA EXISTENTE, no es posible agregar producto")
        input("Presione ENTER para regresar al menú anterior...")
        return
    else:
        categoria = input("Ingrese la categoría: ").capitalize()
        
        # Valida ingreso de int en cantidad
        cantidad = "0"
        precio = 0.0
        while type(cantidad) != int and cantidad != 0:
            cantidad = input("Ingrese la cantidad: ")
            try:
                cantidad = int(cantidad)
                if cantidad <= 0:
                    print("Cantidad inválida, intente nuevamente...")
                    cantidad = "0"
            except ValueError:
                    print("Cantidad inválida, intente nuevamente...")
                    cantidad = "0"

        # Valida ingreso de float en precio
        while type(precio) == float and precio <= 0.0:
            precio = input("Ingrese el precio por unidad/kg: $ ")
            try:
                precio = float(precio)
                if precio <= 0.0:
                    print("Precio inválido, intente nuevamente...")
            except ValueError:
                print("Precio inválido, intente nuevamente...")
                precio = 0.0
            
        # Agrega producto y detalles a diccionario "productos"
        cursor.execute(
            "INSERT INTO productos (nombre, categoria, cantidad, precio) VALUES (?, ?, ?, ?)",
            (nombre, categoria, cantidad, precio))
        conexion.commit()
        conexion.close()
        print("\nPRODUCTO AGREGADO SATISFACTORIAMENTE")

        # Pregunta si desea agregar otro producto a diccionario
        agregar = input("\n¿Querés agregar otro producto? (si/no): ").lower()
        while agregar != "si" and agregar != "no":           
            print("\nOpción inválida...")
            agregar = input("\n¿Querés agregar otro producto? (si/no): ").lower()
        if agregar == "si":
            alta_productos()
        else:
            print("\nRegresando al menú principal...")

# OPCIÓN 2. Función de consulta de datos de productos OK
def consulta_productos():
    print("\n\t** Consulta de datos de productos **\n")
    nombre_producto = input("Ingrese el nombre del producto a consultar: ").capitalize()
    if existe_producto(nombre_producto):
        cursor.execute("SELECT * FROM productos WHERE nombre = ?", (nombre_producto,))
        producto = cursor.fetchone()
        print("\nLos datos del producto son:\n")
        print(f"ID || Nombre || Categoria || Cantidad || Precio $")
        print("-" * 55)
        print(f"{producto[0]} || {producto[1]} || {producto[2]} || {producto[3]} || {producto[4]}")
        input("\nPresione ENTER para regresar al menú principal...")
    else:
        input("\nProducto NO EXISTE en el inventario, presione ENTER para continuar...")

# OPCIÓN 3. Función de modificar datos de productos OK
def modificar_productos():
    print("\n\t** Modificar datos de productos **\n")
    nombre_producto = input("Ingrese el nombre del producto: ").capitalize()
    if existe_producto(nombre_producto):
        categoria = input("Ingrese la categoría: ").capitalize()
        
        # Valida ingreso de int en cantidad
        cantidad = "0"
        precio = 0.0
        while type(cantidad) != int and cantidad != 0:
            cantidad = input("Ingrese la cantidad: ")
            try:
                cantidad = int(cantidad)
                if cantidad < 0:
                    print("Cantidad inválida, intente nuevamente...")
                    cantidad = "0"
            except ValueError:
                    print("Cantidad inválida, intente nuevamente...")
                    cantidad = "0"

        # Valida ingreso de float en precio
        while type(precio) == float and precio <= 0.0:
            precio = input("Ingrese el precio por unidad/kg: $ ")
            try:
                precio = float(precio)
                if precio <= 0.0:
                    print("Precio inválido, intente nuevamente...")
            except ValueError:
                print("Precio inválido, intente nuevamente...")
                precio = 0.0
        
        # Modifica datos de producto ingresado
        cursor.execute(
            "UPDATE productos SET categoria = ? WHERE nombre = ?",
            (categoria, nombre_producto),
        )
        cursor.execute(
            "UPDATE productos SET cantidad = ? WHERE nombre = ?",
            (cantidad, nombre_producto),
        )
        cursor.execute(
            "UPDATE productos SET precio = ? WHERE nombre = ?",
            (precio, nombre_producto),
        )
        conexion.commit()
        input("\nProducto actualizado correctamente, presione ENTER para regresar al menú principal...")
    else:
        print("\nEse producto NO EXISTE en el stock. No es posible modificar producto")
        input("Presione ENTER para regresar al menú principal...")
        return

# OPCIÓN 4. Función de eliminar productos OK
def baja_productos():
    print("\n\t** Eliminar productos **\n")
    nombre_producto = input("Ingrese el nombre del producto: ").capitalize()
    if existe_producto(nombre_producto):
        cursor.execute("DELETE FROM productos WHERE nombre = ?", (nombre_producto,))
        conexion.commit()
        print(f'\nPRODUCTO "{nombre_producto}" ELIMINADO SATISFACTORIAMENTE')
        input("Presione ENTER para regresar al menú principal...")
    else:
        print(f'\nEl producto "{nombre_producto}" NO EXISTE en el stock. No es posible eliminar producto')
        input("Presione ENTER para regresar al menú principal...")   

# OPCIÓN 5. Función de listado completo de los productos OK
def listado_productos():
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM productos")
    resultados = cursor.fetchall()
    print("\n\t** Listado completo de los productos **\n")
    print("-" * 55)
    print(f"ID || Nombre || Categoria || Cantidad || Precio $")
    print("-" * 55)
    for registro in resultados:
        print(f"{registro[0]} || {registro[1]} || {registro[2]} || {registro[3]} || {registro[4]}")
    conexion.close()
    input('\nPresione ENTER para regresar al menú anterior...')

# OPCIÓN 6. Función de listado de baja cantidad de productos en stock
def lista_baja_cantidad():
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    baja_cantidad = "0"
    print("\n\t** Lista de productos con baja cantidad de stock **\n")
    while type(baja_cantidad) != int:
        baja_cantidad = input('Ingrese el número que considera "Baja cantidad de stock": ')
        try:
            baja_cantidad = int(baja_cantidad)
            if baja_cantidad <= 0:
                print("Cantidad inválida, intente nuevamente...")
                baja_cantidad = "0"
        except ValueError:
                print("Cantidad inválida, intente nuevamente...")
                baja_cantidad = "0"
    cursor.execute("SELECT * FROM productos WHERE cantidad <= ?", (baja_cantidad,))
    productos = cursor.fetchall()
    if productos:
        print(f"\nLista de productos con cantidad stock menor a {baja_cantidad}\n")
        print(f"ID || Nombre || Categoria || Cantidad || Precio $")
        print("-" * 55)
        for producto in productos:
            print(f"{producto[0]} || {producto[1]} || {producto[2]} || {producto[3]} || {producto[4]}")
    else:
        print(f'\nNO hay productos con igual o menor cantidad a "{baja_cantidad}" (No hay bajo de stock)')

    #for clave, valor in productos.items():
    #    if valor["Cantidad"] <= baja_cantidad:
    #        print(f"{clave} || {valor["Categoria"]} || {valor["Cantidad"]} || {valor["Precio"]}")
    input('\nPresione ENTER para regresar al menú anterior...')

# Menú de opciones
def menu_principal(): 
    while True:
        print("\n")
        print("=" * 65)
        print("\t*** Menú de Gestión de Productos Supermercado ***")
        print("=" * 65)
        print("1. Alta de productos nuevos")
        print("2. Consulta de datos de producto")
        print("3. Modificar datos de producto")
        print("4. Eliminar productos")
        print("5. Listado completo de los productos")
        print("6. Lista de productos con cantidad baja de stock")
        print("7. Salir")

        # Solicitar al usuario que seleccione una opcióncan
        opcion = input("\nPor favor, seleccione una opción (1 al 7): ")

        # OPCIÓN 1. Alta de productos nuevos
        if opcion == "1":
            alta_productos()
        
        # OPCIÓN 2. Consulta de datos de producto
        elif opcion == "2":
            consulta_productos()

        # OPCIÓN 3. Modificar datos de producto
        elif opcion == "3":
            modificar_productos()

        # OPCIÓN 4. Eliminar productos
        elif opcion == "4":
            baja_productos()

        # OPCIÓN 5. Listado completo de los productos
        elif opcion == "5":
            listado_productos()

        # OPCIÓN 6. Lista de productos con cantidad baja de stock
        elif opcion == "6":
            lista_baja_cantidad()

        # OPCIÓN 7. Salir del Menú
        elif opcion == "7":
            print("\nSaliendo del Menú...\n")
            break
    
        # Opción errónea
        else:
            input("\nOpción inválida, presione ENTER para intentar nuevamente...")

menu_principal()
conexion.close()