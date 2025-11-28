ARCHIVO_PEDIDOS = "pedidos.txt"

def pedir_cafe():
    print("\nElige el café que deseas pedir:")
    print("1. Espresso")
    print("2. Latte")
    print("3. Cappuccino")    
    print("4. Americano")

    opcion = input("Selecciona una opción: ")

    cafes = {
        "1": "Espresso",
        "2": "Latte",
        "3": "Cappuccino",
        "4": "Americano"
    }

    if opcion in cafes:
        cafe_elegido = cafes[opcion]
        print(f"Has pedido un {cafe_elegido}. Preparando tu café...")

        with open (ARCHIVO_PEDIDOS, "a", encoding="utf-8") as archivo:
            archivo.write(f"{cafe_elegido}\n")
    else:
        print("Opción no válida. Por favor, inténtelo de nuevo")