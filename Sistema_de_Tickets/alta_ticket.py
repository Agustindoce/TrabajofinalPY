import random
from utilidades import cargar_tickets, guardar_tickets

def alta_ticket():
    tickets = cargar_tickets()
    
    while True:
     numero_ticket = random.randint(1000,9999)
     while str(numero_ticket) in tickets:
      numero_ticket = random.randint(1000,9999)
     nombre = input("Ingrese su nombre: ")
     apellido = input("Ingrese su apellido: ") 
     sector = input("Ingrese el sector: ")
     asunto = input("Ingrese el asunto: ")
     problema = input("Ingrese el problema: ")
     numero_ticket = random.randint(1000,9999)
     
     ticket = {
        "nombre": nombre,
        "apellido": apellido,
        "sector": sector,
        "asunto": asunto,
        "problema": problema
     }
     tickets[str(numero_ticket)] = ticket
     guardar_tickets(tickets)
     print("\n==============================")
     print("  TICKET CREADO CORRECTAMENTE ")
     print("     ¡ MUCHAS GRACIAS ! ")
     print("==============================")
     print(f"Número de Ticket: {numero_ticket}")
     print(f"Nombre: {nombre}")
     print(f"Apellido: {apellido}")
     print(f"Sector: {sector}")
     print(f"Asunto: {asunto}")
     print(f"Problema: {problema}")
     print("==============================")
     print("Recuerde guardar el número de ticket.")
     opcion = input("\n¿Desea crear otro ticket? (SI/NO): ").upper()

     if opcion == "SI":
       break
     elif opcion == "NO":
       return
     else: 
       print("Opcion invalida. Por favor escriba SI o NO")

     

