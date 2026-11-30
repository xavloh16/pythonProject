from gasto import crear_gasto

class GestorGastos:
    """Gestiona gastos usando un diccionario"""
    def __init__(self):
        """Diccionario principal: clave (id) , valor (diccionario del gasto)"""
        self.gastos = {}
        self.siguiente_id = 1

    def insertar_elemento(self):
        """Pide los datos al usuario, valida y guarda el gasto en el diccionario."""
        print("\n--- ADD COST ---")

        categoria = input("Category (Food, Business,...): ").strip()
        if not categoria:
            print("Error: The category could not be empty.")
            return    

        descripcion = input("Description: ").strip()
        if not descripcion:
            print("Error: The description could not be empty.")
            return
        
        try:
            cantidad = float(input("Quantity (€): "))
            if cantidad < 0:
                print("Error: The cost should be more than zero or equal to it.")
                return
                
        except ValueError:
            print("Error: You may enter a valid number.")
            return

        """Guarda el nuevo diccionario usando self.siguiente_id como clave"""
        self.gastos[self.siguiente_id] = crear_gasto(descripcion, cantidad, categoria)
        print("Gasto guardado con ID" + self.siguiente_id + ".")
        self.siguiente_id += 1

    def buscar_elemento(self):
        """Busca un gasto por ID o gastos por categoría."""
        print("\n--- SEARCH COST ---")
        print("1. Search by ID")
        print("2. Search by category")
        opcion = input("Choose an option (1-2): ").strip()

        if opcion == "1":
            try:
                id_buscar = int(input("Enter the ID: "))
            except ValueError:
                print("Error: The ID should be an integer number.")
                return

            """Acceso directo por clave en el diccionario"""
            if id_buscar in self.gastos:
                gasto = self.gastos[id_buscar]
                print("ID: ", id_buscar)
                print("Date: ", gasto["fecha"])
                print("Description: ", gasto["descripcion"])
                print("Category: ", gasto["categoria"])
                print("Quantity: ", gasto["cantidad"], "€")
            else:
                print("No existe ningún gasto con ese ID.")
        
        elif opcion == "2":
            categoria_buscar = input("Enter the category: ").strip().lower()
            encontrados = False        

            """Acceso por categoría en el diccionario"""
            for id_gasto, gasto in self.gastos.items():
                if categoria_buscar in gasto["categoria"].lower():
                    print("ID:", id_gasto)
                    print("Date:", gasto["fecha"])
                    print("Description:", gasto["descripcion"])
                    print("Category:", gasto["categoria"])
                    print("Quantity:", gasto["cantidad"], "€")
                    encontrados = True

            if not encontrados:
                print("There is no costs on this category.")

        else:
            print("Error: Invalid option.")