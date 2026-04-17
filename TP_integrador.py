# 1 Caja de Kiosco.
while True:
    nombre = input("Ingrese nombre del cliente: ").strip()
    if nombre != "" and nombre.isalpha():
        break
    print("Error. Ingrese solo letras y no deje vacío.")


while True:
    cantidad = input("Ingrese cantidad de productos: ")
    if cantidad.isdigit() and int(cantidad) > 0:
        cantidad = int(cantidad)
        break
    print("Error. Ingrese un número entero mayor a 0.")

total_sin_descuento = 0
total_con_descuento = 0


for i in range(1, cantidad + 1):
    

    while True:
        precio = input(f"Producto {i} - Ingrese precio: ")
        if precio.isdigit():
            precio = int(precio)
            break
        print("Error. Ingrese un número válido.")

    total_sin_descuento += precio


    while True:
        descuento = input(f"Producto {i} - ¿Tiene descuento? (S/N): ").lower()
        if descuento == "s" or descuento == "n":
            break
        print("Error. Ingrese S o N.")


    if descuento == "s":
        precio_final = precio * 0.9
    else:
        precio_final = precio

    total_con_descuento += precio_final


ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print("\n--- RESUMEN ---")
print(f"Cliente: {nombre}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")


# 2 Acceso al campus y menu seguro.

usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False


while intentos < 3:
    print(f"\nIntento {intentos + 1}/3")
    
    usuario = input("Usuario: ")
    clave = input("Clave: ")
    
    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso = True
        break
    else:
        print("Error: credenciales inválidas.")
        intentos += 1


if not acceso:
    print("Cuenta bloqueada.")
else:

    while True:
        print("\n1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
        
        opcion = input("Opción: ")
        

        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
            continue
        
        opcion = int(opcion)
        
        if opcion < 1 or opcion > 4:
            print("Error: opción fuera de rango.")
            continue
        
  
        if opcion == 1:
            print("Estado: Inscripto")
        
        elif opcion == 2:
            while True:
                nueva_clave = input("Ingrese nueva clave: ")
                
                if len(nueva_clave) < 6:
                    print("Error: la clave debe tener al menos 6 caracteres.")
                    continue
                
                confirmar = input("Confirme la nueva clave: ")
                
                if nueva_clave != confirmar:
                    print("Error: las claves no coinciden.")
                else:
                    clave_correcta = nueva_clave
                    print("Clave cambiada correctamente.")
                    break
        
        elif opcion == 3:
            print("¡Seguí así, estás cada vez más cerca de ser programador pro!")
        
        elif opcion == 4:
            print("Saliendo del sistema...")
            break


# 3 Agenda de turnos con nombres.

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""


while True:
    operador = input("Ingrese nombre del operador: ").strip()
    if operador != "" and operador.isalpha():
        break
    print("Error. Ingrese solo letras.")


while True:
    print("\n--- MENU ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion = input("Opción: ")

    if not opcion.isdigit():
        print("Error. Ingrese un número.")
        continue

    opcion = int(opcion)

    if opcion < 1 or opcion > 5:
        print("Error. Opción inválida.")
        continue


    if opcion == 1:
        dia = input("Día (1=Lunes, 2=Martes): ")

        if not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error. Día inválido.")
            continue

        dia = int(dia)

        while True:
            nombre = input("Nombre del paciente: ").strip()
            if nombre != "" and nombre.isalpha():
                break
            print("Error. Solo letras.")

        if dia == 1:

            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Error. Paciente ya tiene turno ese día.")
            elif lunes1 == "":
                lunes1 = nombre
                print("Turno asignado (Lunes 1).")
            elif lunes2 == "":
                lunes2 = nombre
                print("Turno asignado (Lunes 2).")
            elif lunes3 == "":
                lunes3 = nombre
                print("Turno asignado (Lunes 3).")
            elif lunes4 == "":
                lunes4 = nombre
                print("Turno asignado (Lunes 4).")
            else:
                print("No hay turnos disponibles en Lunes.")

        else:
            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Error. Paciente ya tiene turno ese día.")
            elif martes1 == "":
                martes1 = nombre
                print("Turno asignado (Martes 1).")
            elif martes2 == "":
                martes2 = nombre
                print("Turno asignado (Martes 2).")
            elif martes3 == "":
                martes3 = nombre
                print("Turno asignado (Martes 3).")
            else:
                print("No hay turnos disponibles en Martes.")


    elif opcion == 2:
        dia = input("Día (1=Lunes, 2=Martes): ")

        if not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error. Día inválido.")
            continue

        dia = int(dia)

        while True:
            nombre = input("Nombre del paciente a cancelar: ").strip()
            if nombre != "" and nombre.isalpha():
                break
            print("Error. Solo letras.")

        if dia == 1:
            if nombre == lunes1:
                lunes1 = ""
            elif nombre == lunes2:
                lunes2 = ""
            elif nombre == lunes3:
                lunes3 = ""
            elif nombre == lunes4:
                lunes4 = ""
            else:
                print("Paciente no encontrado.")
                continue
            print("Turno cancelado.")

        else:
            if nombre == martes1:
                martes1 = ""
            elif nombre == martes2:
                martes2 = ""
            elif nombre == martes3:
                martes3 = ""
            else:
                print("Paciente no encontrado.")
                continue
            print("Turno cancelado.")


    elif opcion == 3:
        dia = input("Día (1=Lunes, 2=Martes): ")

        if not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error. Día inválido.")
            continue

        dia = int(dia)

        if dia == 1:
            print("\n--- LUNES ---")
            print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
            print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
            print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
            print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")
        else:
            print("\n--- MARTES ---")
            print("Turno 1:", martes1 if martes1 != "" else "(libre)")
            print("Turno 2:", martes2 if martes2 != "" else "(libre)")
            print("Turno 3:", martes3 if martes3 != "" else "(libre)")


    elif opcion == 4:
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1

        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1

        print("\n--- RESUMEN ---")
        print(f"Lunes: {ocupados_lunes} ocupados / {4 - ocupados_lunes} libres")
        print(f"Martes: {ocupados_martes} ocupados / {3 - ocupados_martes} libres")

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate entre días")


    elif opcion == 5:
        print("Sistema cerrado.")
        break
    
# 4 Escape room "La boveda":

# Variables iniciales
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

racha_forzar = 0  # Para la regla anti-spam

# Validar nombre
nombre = input("Ingrese el nombre del agente: ")
while not nombre.isalpha():
    nombre = input("Error. Ingrese solo letras: ")

print(f"\nBienvenido agente {nombre}. Misión: abrir la bóveda.\n")

# Juego principal
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    # Regla de bloqueo por alarma
    if alarma and tiempo <= 3:
        print("\n La alarma bloqueó el sistema. DERROTA.")
        break

    # Estado actual
    print("\n--- ESTADO ---")
    print(f"Energía: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}")
    print(f"Alarma: {alarma}")
    print(f"Código parcial: {codigo_parcial}")

    # Menú
    print("\n1. Forzar cerradura (-20 energía, -2 tiempo)")
    print("2. Hackear panel (-10 energía, -3 tiempo)")
    print("3. Descansar (+15 energía, -1 tiempo)")

    opcion = input("Elegí una opción: ")
    while not opcion.isdigit() or int(opcion) not in [1, 2, 3]:
        opcion = input("Opción inválida. Elegí 1, 2 o 3: ")

    opcion = int(opcion)

    # OPCIÓN 1: Forzar cerradura
    if opcion == 1:
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        # Regla anti-spam
        if racha_forzar == 3:
            print("\n Forzaste demasiado seguido. La cerradura se trabó.")
            alarma = True
            racha_forzar = 0
        else:
            # Riesgo de alarma si energía < 40
            if energia < 40:
                numero = input("Riesgo de alarma! Elegí un número (1-3): ")
                while not numero.isdigit() or int(numero) not in [1, 2, 3]:
                    numero = input("Error. Elegí un número entre 1 y 3: ")
                
                if int(numero) == 3:
                    print(" Se activó la alarma.")
                    alarma = True

            # Si no hay alarma, abre cerradura
            if not alarma:
                cerraduras_abiertas += 1
                print(" Cerradura abierta!")

    # OPCIÓN 2: Hackear panel
    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0  # corta la racha

        print("\nHackeando...")
        for i in range(4):
            codigo_parcial += "A"
            print(f"Progreso: {codigo_parcial}")

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print(" Hackeo exitoso. Cerradura abierta!")

    # OPCIÓN 3: Descansar
    elif opcion == 3:
        tiempo -= 1
        racha_forzar = 0  # corta la racha

        energia += 15
        if energia > 100:
            energia = 100

        if alarma:
            energia -= 10
            print(" Descansar con alarma activa consume energía extra.")

        print(" Descansaste.")

if cerraduras_abiertas == 3:
    print("\n ¡VICTORIA! Abriste la bóveda.")
elif energia <= 0 or tiempo <= 0:
    print("\n DERROTA. Te quedaste sin recursos.")

# 5 Escape room "La arena del gladiador" :

# --- BIENVENIDA ---
print("--- BIENVENIDO A LA ARENA ---")

# Validar nombre
nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

# --- VARIABLES INICIALES ---
vida_jugador = 100
vida_enemigo = 100
pociones = 3

danio_pesado = 15
danio_enemigo = 12

turno_jugador = True

print("\n=== INICIO DEL COMBATE ===")

# --- CICLO DE COMBATE ---
while vida_jugador > 0 and vida_enemigo > 0:

    print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")

    # --- TURNO DEL JUGADOR ---
    if turno_jugador:

        print("\nElige acción:")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")

        opcion = input("Opción: ")

        # Validación
        while not opcion.isdigit() or int(opcion) not in [1, 2, 3]:
            print("Error: Ingrese un número válido.")
            opcion = input("Opción: ")

        opcion = int(opcion)

        # --- OPCIÓN 1: ATAQUE PESADO ---
        if opcion == 1:
            danio_final = danio_pesado

            if vida_enemigo < 20:
                danio_final = danio_pesado * 1.5
                print(" ¡Golpe crítico!")

            vida_enemigo -= danio_final
            print(f"¡Atacaste al enemigo por {danio_final} puntos de daño!")

        # --- OPCIÓN 2: RÁFAGA VELOZ ---
        elif opcion == 2:
            print(">> ¡Inicias una ráfaga de golpes!")

            for i in range(3):
                vida_enemigo -= 5
                print("> Golpe conectado por 5 de daño")

        # --- OPCIÓN 3: CURAR ---
        elif opcion == 3:
            if pociones > 0:
                vida_jugador += 30
                pociones -= 1

                if vida_jugador > 100:
                    vida_jugador = 100

                print(" Te curaste 30 puntos de vida.")
            else:
                print("¡No quedan pociones!")

        # Después de tu turno, ataca el enemigo SI sigue vivo
        if vida_enemigo > 0:
            vida_jugador -= danio_enemigo
            print(f">> ¡El enemigo contraataca por {danio_enemigo} puntos!")

    print("\n=== NUEVO TURNO ===")

# --- FIN DEL JUEGO ---
if vida_jugador > 0:
    print(f"\n ¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("\n DERROTA. Has caído en combate.")