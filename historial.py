ARCHIVO_PEDIDOS = "pedidos.txt"

def ver_historial():
    try:
        print("\nHistorial de pedidos:")
        with open(ARCHIVO_PEDIDOS, "r", encoding="utf-8") as archivo:
            pedidos = archivo.readlines()

            if pedidos:
                for i, pedido in enumerate(pedidos, start=1):
                    print(f"{str(i)}. {pedido.strip()}")
            else:
                print("No hay pedidos en el historial")
    except FileNotFoundError:
        print("No hay historial de pedidos")