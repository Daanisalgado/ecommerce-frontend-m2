catalogo = [
{"id": 1, "nombre": "Colgante Libélula", "categoria": "Colgantes", "precio": 44990},
{"id": 2, "nombre": "Argolla tamaño L", "categoria": "Aros", "precio": 45990},
{"id": 3, "nombre": "Anillo Alma Roja", "categoria": "Anillos", "precio": 42990},
{"id": 4, "nombre": "Pulsera Flor", "categoria": "Pulseras", "precio": 29990}
]

carrito = []

def mostrar_menu():
    print("\n--- Bienvenido/a a Uphoria Joyas ---")
    print("1) Ver catálogo de productos")
    print("2) Buscar producto")
    print("3) Agregar al carrito")
    print("4) Ver carrito y total")
    print("5) Vaciar carrito")
    print("0) Salir")


def listar_productos(lista):
    print("\n--- NUESTRO CATÁLOGO ---")
    for p in lista:
        print(f"ID: {p['id']} | {p['nombre']} | ${p['precio']}")

def buscar_producto(catalogo):
    busqueda = input("\nIngrese el nombre o categoría que busca: ").lower()
    
    encontrado = False
    print(f"\n--- Resultados para '{busqueda}' ---")
    
    for p in catalogo:
        
        if busqueda in p['nombre'].lower() or busqueda in p['categoria'].lower():
            print(f"ID: {p['id']} | {p['nombre']} | ${p['precio']}")
            encontrado = True
            
    if not encontrado:
        print("No se encontraron productos con ese término.")

def agregar_al_carrito(catalogo, carrito):
    try:
        id_buscar = int(input("\nIngrese el ID del producto que desea agregar: "))
        producto_encontrado = None
        
        for p in catalogo:
            if p['id'] == id_buscar:
                producto_encontrado = p
                break
        
        if producto_encontrado:
            cantidad = int(input(f"¿Cuántas unidades de '{producto_encontrado['nombre']}' desea?: "))
            if cantidad > 0:
                item_carrito = {
                    "id": producto_encontrado['id'],
                    "nombre": producto_encontrado['nombre'],
                    "precio_unitario": producto_encontrado['precio'],
                    "cantidad": cantidad,
                    "subtotal": producto_encontrado['precio'] * cantidad
                }
                carrito.append(item_carrito)
                print(f"¡{cantidad} x {producto_encontrado['nombre']} agregado(s)!")
            else:
                print("Error: La cantidad debe ser mayor a cero.")
        else:
            print(f"Error: El ID {id_buscar} no existe.")
            
    except ValueError:
        print("Error: Por favor, ingrese solo números enteros.")

def ver_carrito(carrito):
    if len(carrito) == 0:
        print("\nEl carrito está vacío.")
    else:
        print("\n--- TU CARRITO ---")
        total = 0
        for item in carrito:
            print(f"{item['cantidad']} x {item['nombre']} - ${item['subtotal']}")
            total = total + item['subtotal']
        print(f"TOTAL A PAGAR: ${total}")

# --- CICLO PRINCIPAL ---
while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        listar_productos(catalogo)
    elif opcion == "2":
        buscar_producto(catalogo)
    elif opcion == "3":
        agregar_al_carrito(catalogo, carrito)
    elif opcion == "4":
        ver_carrito(carrito)
    elif opcion == "5":
        carrito.clear()
        print("Carrito vaciado.")
    elif opcion == "0":
        print("Gracias por visitar Uphoria Joyas. ¡Hasta pronto!")
        break
    else:
        print("Opción no válida.")