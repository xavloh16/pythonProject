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

        opcion = input("Choose an option(1-6): ")

        if opcion == "1":
            gestor.insertar_gasto()
        elif opcion == "2":
            gestor.buscar_gasto()
        elif opcion == "3":
            gestor.modificar_gasto()
        elif opcion == "4":
            gestor.eliminar_gasto()
        elif opcion == "5":
            gestor.mostrar_gastos()
        elif opcion == "6":
            print("\n¡Data was saved correctly! Leaving the program...")
            break
        else:
            print("\nInvalid option. Choose a number between 1 and 6!")

main()
