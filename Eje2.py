# Ejercicio 2 — “Acceso al Campus y Menú Seguro”

usuario_correcto = "alumno"
clave_correcta = "python123"
login_exitoso = False

for i in range(1, 4):
    usuario_ingresado = input("Ingrese usuario: ")
    clave_ingresada = input("Ingrese clave: ")

    if usuario_ingresado == usuario_correcto and clave_ingresada == clave_correcta:
        print("Bienvenido alumno")
        login_exitoso = True
        break
    else:
        print("Datos incorrectos")
else:
    print("Cuenta bloqueada")

if login_exitoso == True:
    opcion = ""

    while opcion != "4":
        print("\n--- MENÚ ---")
        print("1. Ver estado de inscripción")
        print("2. Cambiar clave")
        print("3. Mostrar mensaje motivacional")
        print("4. Salir")

        opcion = input("Elegí una opción: ")

        if opcion == "1":
            print("Inscripto")

        elif opcion == "2":
            clave_nueva = input("Ingrese su nueva clave: ")
            confirmar = input("Confirme su nueva clave: ")

            while clave_nueva != confirmar:
                print("Error: las claves no coinciden")
                clave_nueva = input("Ingrese su nueva clave: ")
                confirmar = input("Confirme su nueva clave: ")

            clave_correcta = clave_nueva
            print("Clave actualizada correctamente")

        elif opcion == "3":
            print("El trabajo duro tiene su recompensa")

        elif opcion == "4":
            print("Saliendo...")

        else:
            print("Opción inválida")
