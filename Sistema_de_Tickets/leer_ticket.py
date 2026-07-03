from utilidades import cargar_tickets

def leer_ticket():
    tickets = cargar_tickets()
    
    print("Funcion Leer Ticket")
    
    while True: 
     numero = input("Ingrese el numero de ticket: ")
     if numero in tickets:
        ticket = tickets[numero]
        
     
        print("\n===================================")
        print("    TICKET ENCONTRADO CON EXITO")
        print("=====================================")
        print(f"Numero: {numero}")
        print(f"Nombre: {ticket['nombre']}")
        print(f"Apellido: {ticket['apellido']}")
        print(f"Sector: {ticket['sector']}")
        print(f"Asunto: {ticket['asunto']}")
        print(f"Problema: {ticket['problema']}")
        print("======================================")
     else:
      print("No existe un ticket con ese numero")


     while True: 
        opcion = input("¿Quiere buscar otro ticket? (SI/NO): ").upper()


        if opcion == "SI":
            break

        elif opcion == "NO":
            return
            



