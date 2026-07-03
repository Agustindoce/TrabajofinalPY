from alta_ticket import alta_ticket
from leer_ticket import leer_ticket


def menu(): 
    print("\n===== SISTEMA DE TICKETS =====")
    print("1. Alta Ticket")
    print("2. Leer Ticket")
    print("3. Salir")

while True:
    menu()

    opcion = input("Seleccione una opcion: ")
    if opcion == "1":
        alta_ticket()
    elif opcion == "2":
        leer_ticket() 
    elif opcion == "3":
        confirmar = input("¿Seguro que quiere salir? (SI/NO): ")
        if confirmar.upper() == "SI":
            print("Programa finalizado")
            break
    else:
        print("Opcion invalida") 




