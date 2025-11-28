from menu import mostrar_menu
from pedidos import pedir_cafe
from historial import ver_historial

def main():
    while True:
        mostrar_menu()
        opcion = input("Seleciona una opción: ")

        if opcion == "1":
            pedir_cafe()
        elif opcion == "2":
            ver_historial()
        elif opcion == "3":
            print("\n Muchas gracias por su visita. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Por favor, inténtelo de nuevo")

if __name__ == "__main__":
    main()