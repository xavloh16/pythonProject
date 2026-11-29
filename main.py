from gestor import GestorGastos

def main():
    """Muestra el menú y ejecuta la opción elegida por el usuario."""
    gestor = GestorGastos() 

    while True:
        print("==============================")
        print("        PERSONAL COSTS        ")
        print("==============================")
        print("1. Add cost")
        print("2. Search cost")
        print("3. Modify cost")
        print("4. Remove cost")
        print("5. Show all the costs")
        print("6. Exit")

        option = input("Choose an option(1-6):")

        if opcion == "1":
            gestor.insertar_elemento()
        elif opcion == "2":
            gestor.buscar_elemento()
        elif opcion == "3":
            gestor.modificar_elemento()
        elif opcion == "4":
            gestor.eliminar_elemento()
        elif opcion == "5":
            gestor.mostrar_todos()
        elif opcion == "6":
            print("\n¡Data was save correctly! Leaving the program...")
            break
        else:
            print("\nInvalid option. Choose a number between 1 and 6!")

if __name__ == "__main__":
    main()
