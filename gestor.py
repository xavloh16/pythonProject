from gasto import gasto

class GestorGastos:
    """Gestiona gastos usando un diccionario"""
    
    """Diccionario principal: clave (id) , valor (diccionario del gasto)"""
    def __init__(self):
        self.ListaGastos = {}
        self.siguiente_id = 1

    """Pide los datos al usuario, valida y guarda el gasto en el diccionario."""
    def insertar_gasto(self): 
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

        # Guarda el nuevo diccionario usando self.siguiente_id como clave
        self.ListaGastos[self.siguiente_id] = gasto(descripcion, cantidad, categoria)
        print("Saved cost by ID " + str(self.siguiente_id) + ".")
        self.siguiente_id += 1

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

            #Acceso directo por clave en el diccionario
            if id_buscar in self.ListaGastos:
                datos_gasto = self.ListaGastos[id_buscar]
                print("ID: ", id_buscar)
                print("Date: ", datos_gasto["fecha"])
                print("Description: ", datos_gasto["descripcion"])
                print("Category: ", datos_gasto["categoria"])
                print("Quantity: ", datos_gasto["cantidad"], "€")
            else:
                print("Error: There is no costs with this ID.")
        
        elif opcion == "2":
            categoria_buscar = input("Enter the category: ").strip().lower()
            encontrados = False        

            #Acceso por categoría en el diccionario
            for id_gasto, datos_gasto in self.ListaGastos.items():
                if categoria_buscar in datos_gasto["categoria"].lower():
                    print("ID: ", id_gasto)
                    print("Date: ", datos_gasto["fecha"])
                    print("Description: ", datos_gasto["descripcion"])
                    print("Category: ", datos_gasto["categoria"])
                    print("Quantity: ", datos_gasto["cantidad"], "€")
                    encontrados = True

            if not encontrados:
                print("Error: There is no costs on this category.")

        else:
            print("Error: Invalid option.")

    def modificar_gasto(self):
        """Modifica la cantidad o la categoria de un gasto existente."""
        print("\n--- MODIFY COST ---")
        try: 
            id_mod = int(input("Enter the ID of the cost you want to modify: "))

        except ValueError:
            print("Error: The ID should be an integer number.")
            return

        if id_mod not in gasto:
            print("There is no costs with that ID.")
            return

        datos_gasto = self.ListaGastos[id_mod]
        print("ID: ", id_mod)
        print("Date: ", datos_gasto["fecha"])
        print("Description: ", datos_gasto["descripcion"])
        print("Category: ", datos_gasto["categoria"])
        print("Quantity: ", datos_gasto["cantidad"], "€")
        print("1. Change quantity")
        print("2. Change category")
        opcion = input("Choose an option (1-2): ").strip()

        if opcion == "1":
            try:
                nueva_cantidad = float(input("New quantity of the cost (€): "))
                if nueva_cantidad < 0:
                    print("Error: The cost should be more than zero or equal to it.")
                    return
                datos_gasto["cantidad"] = nueva_cantidad
                print("Updated quantity.")

            except ValueError:
                print("Error: You may enter a valid number.")

        elif opcion == "2":
            nueva_categoria = input("New category: ").strip()

            if not nueva_categoria:
                print("Error: The category could not be empty.")
                return
            datos_gasto["categoria"] = nueva_categoria
            print("Updated category.")

        else:
            print("Error: Invalid option.")

    def eliminar_gasto(self):
        """Elimina un gasto del diccionario por su ID."""
        print("\n--- REMOVE COST ---")
        try:
            id_eliminar = int(input("Enter the ID of the cost you want to remove: "))
        except ValueError:
            print("Error: The ID should be an integer number.")
            return

        #pop() elimina la clave si existe y devuelve su valor (o None si no existe)
        eliminado = self.ListaGastos.pop(id_eliminar, None)
        if eliminado:
            print("Cost " + eliminado["descripcion"] + " removed.")
        else:
            print("Error: There is no costs with that ID.")

    def mostrar_gastos(self):
        """Muestra todos los gastos guardados y el total acumulado."""
        print("\n--- SHOW ALL THE COSTS ---")
        if not self.ListaGastos:
            print("There is no registered costs.")
            return

        total = 0
        for id_gasto, datos_gasto in self.ListaGastos.items():
            print("ID:", id_gasto)
            print("Date:", datos_gasto["fecha"])
            print("Description:", datos_gasto["descripcion"])
            print("Category:", datos_gasto["categoria"])
            print("Quantity:", datos_gasto["cantidad"], "€")
            total += datos_gasto["monto"]

        print("-" * 50)
        print("Total gastado: ", total, "€")
    
        