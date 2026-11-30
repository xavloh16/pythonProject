from gasto import gasto

class GestorGastos:
    """Gestiona gastos usando un diccionario"""
    
    """Diccionario principal: clave (id) , valor (diccionario del gasto)"""
    gasto.ListaGastos = []
    gasto.siguiente_id = 1

    def insertar_gasto():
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
        gasto[siguiente_id] = gasto(descripcion, cantidad, categoria)
        print("Gasto guardado con ID" + siguiente_id + ".")
        siguiente_id += 1

    def buscar_gasto(self):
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
            if id_buscar in gasto.ListaGastos:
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

    def modificar_gasto():
        """Modifica la cantidad o la categoria de un gasto existente."""
        print("\n--- SEARCH COST ---")
        try: 
            id_mod = int(input("ID of the cost you want to modify: "))
        except ValueError:
            print("The ID should be an integer number.")
            return

        if id_mod not in gasto:
            print("There is no costs with that ID.")
            return

        g = gasto.ListaGastos[id_mod]
        print("ID:", id_mod)
        print("Date:", g["fecha"])
        print("Description:", g["descripcion"])
        print("Category:", g["categoria"])
        print("Quantity:", g["cantidad"], "€")
        print("1. Change quantity")
        print("2. Change category")
        opcion = input("Choose an option (1-2): ").strip()

        if opcion == "1":
            try:
                nueva_cantidad = float(input("New quantity of the cost (€): "))
                if nueva_cantidad <= 0:
                    print("Error: The cost should be more than zero or equal to it.")
                    return
                g["cantidad"] = nueva_cantidad
                print("Updated quantity.")
            except ValueError:
                print("Error: You may enter a valid number.")

        elif opcion == "2":
            nueva_categoria = input("New category: ").strip()

            if not nueva_categoria:
                print("Error: The category could not be empty.")
                return
            g["categoria"] = nueva_categoria
            print("Updated category.")
        else:
            print("Invalid option.")

    
        