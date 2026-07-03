from generador import generar_contrasena

while True: 
    
    print("\n********** Bienvenido **********")
    print("\n    GENERADOR DE CONTRASEÑAS    ")
    print("\n********************************")
    print("1. Generar contraseña")
    print("2. Salir")

    opcion = input("\nSeleccione la opcion que desea: ")

    if opcion == "1":
        generar_contrasena()
    
    elif  opcion == "2":
        confirmar = input("¿Está seguro que desea salir? (SI/NO): ").upper()
        
        if confirmar == "SI":
            print("\nGracias por utilizar nuestro generador de contraseñas. Recuerde guardar la contraseña en un lugar seguro." 
                  "\nCreado por Agustin Otero. Todos los derechos reservados.")
            break
    
    else:
        print("Opción inválida.")


    
