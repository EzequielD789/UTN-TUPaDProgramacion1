# Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”

nombre_operador = input("Ingrese su nombre: ")
while not nombre_operador.isalpha():
    nombre_operador = input("Error. Ingrese solo letras: ")

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

opcion = ""
while opcion != "5":

    print("\n--- MENÚ ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion = input(f"{nombre_operador} ¿Que deseas hacer?: ")

    if opcion == "1":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")

        if dia == "1":
            paciente = input("Nombre del paciente: ")
            while not paciente.isalpha():
                paciente = input("Error. Solo letras: ")

            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Paciente ya registrado en lunes")
            elif lunes1 == "":
                lunes1 = paciente
            elif lunes2 == "":
                lunes2 = paciente
            elif lunes3 == "":
                lunes3 = paciente
            elif lunes4 == "":
                lunes4 = paciente
            else:
                print("No hay turnos disponibles el lunes")

        elif dia == "2":
            paciente = input("Nombre del paciente: ")
            while not paciente.isalpha():
                paciente = input("Error. Solo letras: ")

            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Paciente ya registrado en martes")
            elif martes1 == "":
                martes1 = paciente
            elif martes2 == "":
                martes2 = paciente
            elif martes3 == "":
                martes3 = paciente
            else:
                print("No hay turnos disponibles el martes")

    elif opcion == "2":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")
        paciente = input("Nombre del paciente: ")

        if dia == "1":
            if paciente == lunes1:
                lunes1 = ""
            elif paciente == lunes2:
                lunes2 = ""
            elif paciente == lunes3:
                lunes3 = ""
            elif paciente == lunes4:
                lunes4 = ""
            else:
                print("Paciente no encontrado")

        elif dia == "2":
            if paciente == martes1:
                martes1 = ""
            elif paciente == martes2:
                martes2 = ""
            elif paciente == martes3:
                martes3 = ""
            else:
                print("Paciente no encontrado")

    elif opcion == "3":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")

        if dia == "1":
            print("Lunes:")
            print("1:", lunes1 if lunes1 != "" else "(libre)")
            print("2:", lunes2 if lunes2 != "" else "(libre)")
            print("3:", lunes3 if lunes3 != "" else "(libre)")
            print("4:", lunes4 if lunes4 != "" else "(libre)")

        elif dia == "2":
            print("Martes:")
            print("1:", martes1 if martes1 != "" else "(libre)")
            print("2:", martes2 if martes2 != "" else "(libre)")
            print("3:", martes3 if martes3 != "" else "(libre)")

    elif opcion == "4":

        ocupados_lunes = 0
        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1

        ocupados_martes = 0
        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1

        print("Lunes ocupados:", ocupados_lunes, "disponibles:", 4 - ocupados_lunes)
        print("Martes ocupados:", ocupados_martes, "disponibles:", 3 - ocupados_martes)

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Hay empate de turnos")

    else:
        print("Opción inválida")
