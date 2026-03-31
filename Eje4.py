# Ejercicio 4 — “Escape Room: La Bóveda”

# -------- DATOS INICIALES --------
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

racha_forzar = 0  # para regla anti-spam

# -------- NOMBRE --------
agente = input("Nombre del agente: ")
while not agente.isalpha():
    agente = input("Error. Solo letras: ")

# -------- JUEGO --------
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    # bloqueo por alarma
    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("🚨 Sistema bloqueado por alarma. PERDISTE")
        break

    print("\n--- ESTADO ---")
    print("Energía:", energia)
    print("Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras_abiertas)
    print("Alarma:", "ON" if alarma else "OFF")

    print("\n1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    opcion = input("Elegí una opción: ")
    while not opcion.isdigit() or opcion not in ["1", "2", "3"]:
        opcion = input("Opción inválida. Elegí 1, 2 o 3: ")

    # -------- OPCIÓN 1: FORZAR --------
    if opcion == "1":
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        # anti-spam
        if racha_forzar == 3:
            alarma = True
            print("⚠️ Forzaste demasiado seguido. La cerradura se trabó. ALARMA ACTIVADA")
            continue

        # riesgo de alarma
        if energia < 40:
            num = input("Riesgo de alarma. Elegí número 1-3: ")
            while not num.isdigit() or num not in ["1", "2", "3"]:
                num = input("Error. Elegí 1, 2 o 3: ")
            if num == "3":
                alarma = True
                print("🚨 Se activó la alarma")

        if not alarma:
            cerraduras_abiertas += 1
            print("🔓 Abriste una cerradura")

    # -------- OPCIÓN 2: HACKEAR --------
    elif opcion == "2":
        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        print("Hackeando...")
        for i in range(4):
            print(f"Paso {i+1}/4")
            codigo_parcial += "A"

        print("Código parcial:", codigo_parcial)

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("🔓 Cerradura abierta automáticamente por hackeo")

    # -------- OPCIÓN 3: DESCANSAR --------
    elif opcion == "3":
        tiempo -= 1
        energia += 15
        if energia > 100:
            energia = 100

        if alarma:
            energia -= 10

        racha_forzar = 0
        print("😴 Descansaste")

# -------- RESULTADO FINAL --------
if cerraduras_abiertas == 3:
    print("🏆 VICTORIA: Abriste la bóveda")
elif energia <= 0 or tiempo <= 0:
    print("💀 DERROTA: Te quedaste sin recursos")