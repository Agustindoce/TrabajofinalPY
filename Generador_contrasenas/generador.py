import random
import string

def preguntar_si_no(mensaje):
    while True:

        respuesta = input(mensaje).upper()

        if respuesta == "SI" or respuesta == "NO":
            return respuesta
        
        print("Opcion inválida. Escriba unicamente SI o NO")

def generar_contrasena():

    while True:

        print("\n***********************************")
        print("     GENERADOR DE CONTRASEÑAS        ")
        print("\n***********************************")

        
        while True:

            try:

                longitud = int(input("Ingrese la longitud de la contraseña (8 a 64 caracteres): "))

                if 8 <= longitud <= 64:
                    break

                else:
                    print("La longitud debe estar entre 8 y 64 caracteres.")

            except ValueError:
                print("Debe ingresar un número.")

        
        letras = preguntar_si_no("¿Desea incluir letras? (SI/NO): ")
        numeros = preguntar_si_no("¿Desea incluir números? (SI/NO): ")
        simbolos = preguntar_si_no("¿Desea incluir símbolos? (SI/NO): ")

        
        if letras == "NO" and numeros == "NO" and simbolos == "NO":
            print("\nDebe seleccionar al menos un tipo de carácter.")
            continue

        
        caracteres = ""

        if letras == "SI":
            caracteres += string.ascii_letters

        if numeros == "SI":
            caracteres += string.digits

        if simbolos == "SI":
            caracteres += string.punctuation

        
        contrasena = ""

        for i in range(longitud):
            contrasena += random.choice(caracteres)
        
        if longitud >=16:
            seguridad = "ALTA"
        
        elif longitud >=12:
            seguridad = "MEDIA"

        else: 
            seguridad = "BAJA PROTECCIÓN"

        
        print("\n=====================================")
        print("\n  CONTRASEÑA GENERADA CON EXITO !    ")
        print("\n=====================================")
        print(f"Longitud: {longitud}")
        print(f"Nivel de seguridad: {seguridad}")
        print("\n--------------------------------------")
        print(f"Contraseña: {contrasena}")
        print("\n••••••••••••••••••••••••••••••••••••••")

        
        while True:

            opcion = input("\n¿Desea generar otra contraseña? (SI/NO): ").upper()

            if opcion == "SI":
                break

            elif opcion == "NO":
                return

            else:
                print("Opción inválida. Escriba SI o NO.")
    
    
