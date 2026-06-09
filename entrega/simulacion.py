
import random
import time
from pynput import keyboard
import threading

class Simulacion:
    def __init__(self, controlador_difuso, hora, dia, estacion, temperatura, humedad, volumen, personas, ventanas):

        self.paused_event = threading.Event()  # Evento para controlar la pausa
        self.paused_event.set()
        self.terminar_event = threading.Event()  # Evento para controlar la finalización
        self.terminarBucle = False
        self.pausado = False

        self.controlador_difuso = controlador_difuso
        self.horaActual = hora
        self.diaActual = dia
        self.estacion = estacion

        # VARIABLES DE ENTRADA PRIMERA ITERACIÓN
        self.temperatura_int_actual = temperatura
        self.humedad_actual = humedad
        self.volumen_actual = volumen
        self.personas_actual = personas
        self.ventanas_actual = ventanas

        # VARIABLES DE SALIDA
        self.aire_acondicionado = 0
        self.calefaccion = 0
        self.deshumidificador = 0

        print("Simulación inicializada")


    # Funciones para escuchar las teclas y realizar acciones
    def on_press(self, tecla):
        try:
            if tecla.char == 'p':
                time.sleep(0.1)
                print("Tecla 'p' presionada: Pausando simulación")
                self.pausado = True
                if self.paused_event.is_set():
                    self.paused_event.clear()
                else:
                    self.paused_event.set()
                time.sleep(1)

            elif tecla.char == 'c':
                time.sleep(0.1)
                print("Tecla 'c' presionada: Continuando simulación")
                if self.paused_event.is_set():
                    print("Continuando simulación...")
                    time.sleep(1)
                else:
                    self.paused_event.set()

            elif tecla.char == 'm':
                time.sleep(0.1)
                print("Tecla 'm' presionada: Menu")
                self.paused_event.clear()
                self.menu()
                self.paused_event.set()

            elif tecla.char == 'e':
                time.sleep(0.1)
                print("Tecla 'e' presionada: Saliendo de la simulación")
                if self.pausado:
                    self.terminarBucle = True
                    self.paused_event.set()
                    self.terminar_event.set()
                else:
                    self.terminar_event.set()
                    self.terminarBucle = True


        except AttributeError:
            pass  # Si la tecla no es una tecla normal (como Shift o Ctrl)

    def escuchar_teclas(self):
        # El listener ejecutará este bloque mientras no se haya activado el 'terminar_event'
        with keyboard.Listener(on_press=self.on_press) as listener:
            while not self.terminar_event.is_set():  # Si el evento de terminar no está activado
                time.sleep(0.1) 
            listener.stop()  # Detenemos el listener manualmente cuando el evento de terminación se activa


    # Modifición de las variables del sistema
    def modificar_valores(self):

        volumen = 0
        if self.volumen_actual <=7:
            volumen = 0.25
        elif self.volumen_actual > 7 and self.volumen_actual <= 12:
            volumen = 0
        else:
            volumen = -0.25

        # Modificación de la apertura de las ventanas según la temperatura
        if self.temperatura_int_actual < 17:
                self.ventanas_actual = 0
        elif self.temperatura_int_actual >= 17 and self.temperatura_int_actual < 26:
            self.ventanas_actual = 1
        elif self.temperatura_int_actual >= 26:
                self.ventanas_actual = 2


        # Cambio de temperatura según el valor devuelto de aire acondicionado y calefacción teniendo en cuenta el volumen
        print(f'    ----------ACCIONES----------')
        if self.aire_acondicionado >= 1 and self.calefaccion >= 1:
            if self.aire_acondicionado >= self.calefaccion:
                nuevoAire = round(self.aire_acondicionado-self.calefaccion)
                self.aire_acondicionado = nuevoAire
                self.calefaccion = 0
                if nuevoAire <= 35:
                    self.temperatura_int_actual = self.temperatura_int_actual - 1 - volumen
                    print(f'    Temperatura aire acondicionado:  -1')
                    print(f"    Volumen:  {-volumen}")
                elif nuevoAire > 35 and nuevoAire <= 70:
                    self.temperatura_int_actual = self.temperatura_int_actual - 2 - volumen
                    print(f'    Temperatura aire acondicionado:  -2')
                    print(f"    Volumen:  {-volumen}")
                elif nuevoAire > 70:
                    self.temperatura_int_actual = self.temperatura_int_actual - 3 - volumen
                    print(f'    Temperatura aire acondicionado:  -3')
                    print(f"    Volumen:  {-volumen}")

            elif self.calefaccion >= self.aire_acondicionado:
                nuevaCalefaccion = round(self.calefaccion-self.aire_acondicionado)
                self.calefaccion = nuevaCalefaccion
                self.aire_acondicionado = 0
                if nuevaCalefaccion <= 35:
                    self.temperatura_int_actual = self.temperatura_int_actual + 1 + volumen
                    print(f'    Temperatura calefaccion:  +1')
                    print(f"    Volumen:  +{volumen}")
                elif nuevaCalefaccion > 35 and nuevaCalefaccion <= 70:
                    self.temperatura_int_actual = self.temperatura_int_actual + 2 + volumen
                    print(f'    Temperatura calefaccion:  +2')
                    print(f"    Volumen:  +{volumen}")
                elif nuevaCalefaccion > 70:
                    self.temperatura_int_actual = self.temperatura_int_actual + 3 + volumen
                    print(f'    Temperatura calefaccion:  +3')
                    print(f"    Volumen:  +{volumen}")


        else:
            if self.aire_acondicionado >= 1:
                if self.aire_acondicionado <= 35:
                    self.temperatura_int_actual = self.temperatura_int_actual - 1 - volumen
                    print(f'    Temperatura aire acondicionado:  -1')
                    print(f"    Volumen:  {-volumen}")
                elif self.aire_acondicionado > 35 and self.aire_acondicionado <= 70:
                    self.temperatura_int_actual = self.temperatura_int_actual - 2 - volumen
                    print(f'    Temperatura aire acondicionado:  -2')
                    print(f"    Volumen:  {-volumen}")
                elif self.aire_acondicionado > 70:
                    self.temperatura_int_actual = self.temperatura_int_actual - 3 - volumen
                    print(f'    Temperatura aire acondicionado:  -3')
                    print(f"    Volumen:  {-volumen}")

            if self.calefaccion >= 1:
                if self.calefaccion <= 35:
                    self.temperatura_int_actual = self.temperatura_int_actual + 1 + volumen
                    print(f'    Temperatura calefaccion:  +1')
                    print(f"    Volumen:  +{volumen}")

                elif self.calefaccion > 35 and self.calefaccion <= 70:
                    self.temperatura_int_actual = self.temperatura_int_actual + 2 + volumen
                    print(f'    Temperatura calefaccion:  +2')
                    print(f"    Volumen:  +{volumen}")
                elif self.calefaccion > 70:
                    self.temperatura_int_actual = self.temperatura_int_actual + 3 + volumen
                    print(f'    Temperatura calefaccion:  +3')
                    print(f"    Volumen:  +{volumen}")

        # Cambio de humedad según el valor devuelto de deshumidificador
        if self.deshumidificador >= 1:
            nuevoDeshumidificador = self.deshumidificador
            if nuevoDeshumidificador <= 35:
                self.humedad_actual -= 1
                print(f'    Humedad deshumidificador:  -1')
            elif nuevoDeshumidificador > 35 and nuevoDeshumidificador <= 70:
                self.humedad_actual -= 3
                print(f'    Humedad deshumidificador:  -3')
            elif nuevoDeshumidificador > 70:
                self.humedad_actual -= 5
                print(f'    Humedad deshumidificador:  -5')


        # Cambio de temperatura según la hora del día
        tempDia = 0
        tempNoche = 0
        humedadDia = 0
        humedadNoche = 0

        # Primavera (80-171): 21 de marzo - 20 de junio
        if self.diaActual >= 80 and self.diaActual <= 171:
            tempDia = 1
            tempNoche = -0.5
            humedadDia = -2
            humedadNoche = 4
            if self.estacion != "Primavera":
                self.estacion = "Primavera"

        # Verano (172-265): 21 de junio - 22 de septiembre
        elif self.diaActual >= 172 and self.diaActual <= 265:
            tempDia = 2
            tempNoche = -0.5
            humedadDia = -2
            humedadNoche = 3
            if self.estacion != "Verano":
                self.estacion = "Verano"

        # Otoño (266-354): 23 de septiembre - 20 de diciembre
        elif self.diaActual >= 266 and self.diaActual <= 354:
            tempDia = 0.5
            tempNoche = -1.5
            humedadDia = -1
            humedadNoche = 3
            if self.estacion != "Otoño":
                self.estacion = "Otoño"

        # Invierno (355-79): 21 de diciembre - 20 de marzo
        else:
            tempDia = 0.5
            tempNoche = -2
            humedadDia = -1
            humedadNoche = 4
            if self.estacion != "Invierno":
                self.estacion = "Invierno"

        # Modificiación de la temperatura/humedad de noche
        if self.horaActual >= 20 or self.horaActual <= 8:
            self.temperatura_int_actual += tempNoche
            self.humedad_actual += humedadNoche
            print(f"    Temperatura noche:  {tempNoche}")
            print(f"    Humedad noche:  {humedadNoche}")
        # Modificiación de la temperatura/humedad de día
        else:
            self.temperatura_int_actual += tempDia
            self.humedad_actual += humedadDia
            print(f"    Temperatura dia:  {tempDia}")
            print(f"    Humedad dia:  {humedadDia}")

        # Modificación de la temperatura según el número de personas y el volumen
        # Si hay mucha gente y la habitación es grande, la temperatura sube menos
        if self.personas_actual >= 5 and self.volumen_actual >= 10:
            self.temperatura_int_actual += 0.25
            print(f"    Personas:  +0.25")
        # Si hay mucha gente y la habitación es pequeña, la temperatura sube más
        elif self.personas_actual >= 5 and self.volumen_actual < 10:
            self.temperatura_int_actual += 0.5
            print(f"    Personas:  +0.5")


        # Modificación del número de personas_actual en la siguiente iteración
        # Escojemos el número de personas_actual que se van a mover
        numpersonas_actual = random.choices([0,1,2,3], weights=[0.5, 0.3, 0.15, 0.05], k=1)[0]
        # Si es de noche, lo más probable es que haya menos personas
        if self.horaActual >= 20 or self.horaActual <= 8:
            # Decidimos si entran o salen de la sala (0 salen / 1 entran)
            entranSalen = random.choices([0,1], weights=[0.8, 0.2], k=1)[0]
            # Nos aseguramos que haya por lo menos una persona y que la resta en caso de salir no de negativo y la suma no de más de 10
            if self.personas_actual >= 0:
                if entranSalen == 0 or numpersonas_actual == 0:
                    if self.personas_actual - numpersonas_actual >= 0:
                        self.personas_actual -= numpersonas_actual
                        print(f"    Abandonaron la sala: {numpersonas_actual} personas")
                    else:
                        self.personas_actual = 0
                else:
                    if self.personas_actual + numpersonas_actual <= 10:
                        self.personas_actual += numpersonas_actual
                        print(f"    Entraron a la sala: {numpersonas_actual} personas")
                    else:
                        self.personas_actual = 10
            else:
                self.personas_actual +=1

        # Si es de día, lo más probable es que haya más personas
        else:
            entranSalen = random.choices([0,1], weights=[0.2, 0.8], k=1)[0]
            if self.personas_actual >= 0:
                if entranSalen == 0 or numpersonas_actual == 0:
                    if self.personas_actual - numpersonas_actual >= 0:
                        self.personas_actual -= numpersonas_actual
                        print(f"    Abandonaron la sala: {numpersonas_actual} personas")
                    else:
                        self.personas_actual = 0
                else:
                    if self.personas_actual + numpersonas_actual <= 10:
                        self.personas_actual += numpersonas_actual
                        print(f"    Entraron a la sala: {numpersonas_actual} personas")
                    else:
                        self.personas_actual = 10
            else:
                self.personas_actual +=1

        # Modificación de la temperatura según la posición de las ventanas
        if self.ventanas_actual == 0:
            self.temperatura_int_actual += 0.5
            print(f"    Ventanas cerradas:  +0.5")
        elif self.ventanas_actual == 2:
            self.temperatura_int_actual -= 0.5
            print(f"    Ventanas abiertas:  -0.5")

        # Modificación de la hora y el del día
        if self.horaActual != 24:
            self.horaActual += 1
        else:
            self.horaActual = 0
            self.diaActual += 1

        if self.diaActual == 365:
            self.diaActual = 1

        if self.temperatura_int_actual < 0:
            self.temperatura_int_actual = 0
        elif self.temperatura_int_actual > 40:
            self.temperatura_int_actual = 40

        if self.humedad_actual < 0:
            self.humedad_actual = 0
        elif self.humedad_actual > 100:
            self.humedad_actual = 100

        if self.volumen_actual < 0:
            self.volumen_actual = 0
        elif self.volumen_actual > 16:
            self.volumen_actual = 16
            


    def menu(self):
        

        comandos = input("1. ¿Desea ver los comandos disponibles? (s/n) ")
        comandosDisponibles = ["(m): Menu", "(p): Pausar", "(c): Continuar", "(e): salir"]
        if comandos == 's':
            print("Comandos disponibles:")
            for comando in comandosDisponibles:
                print(comando)

        modificarValores = input("2. ¿Desea modificar los valores de las variables de entrada? (s/n) ")
        if modificarValores == 's':
            valores = input("    ¿Desea modificar todos los valores de las variables de entrada? (s/n) ")

            if valores == 's':
                while True:
                    try:
                        newHora = int(input(f"    Hora (Actual: {self.horaActual}): "))
                    except:
                        print("    La hora debe ser un número entero")
                        continue

                    if int(newHora) > 24 or int(newHora) < 0:
                        print("    La hora debe estar entre 0 y 24")
                    else:
                        self.horaActual = newHora
                        break

                while True:
                    try:
                        newDia = int(input(f"    Día (Actual: {self.diaActual}): "))
                    except:
                        print("    El día debe ser un número entero")
                        continue

                    if newDia > 365 or newDia < 0:
                        print("    El día debe estar entre 0 y 365")
                    else:
                        self.diaActual = newDia
                        break

                while True:
                    try:
                        newTemperatura = int(input(f"    Temperatura interior (Actual: {self.temperatura_int_actual}): "))
                    except:
                        print("    La temperatura debe ser un número entero")
                        continue

                    if newTemperatura > 40 or newTemperatura < 0:
                        print("    La temperatura debe estar entre 0 y 40")
                    else:
                        self.temperatura_int_actual = newTemperatura
                        break

                while True:
                    try:
                        newHumedad = int(input(f"    Humedad (Actual: {self.humedad_actual}): "))
                    except:
                        print("    La humedad debe ser un número entero")
                        continue

                    if newHumedad > 100 or newHumedad < 0:
                        print("    La humedad debe estar entre 0 y 100")
                    else:
                        self.humedad_actual = newHumedad
                        break

                while True:
                    try:
                        newVolumen = int(input(f"    Volumen (Actual: {self.volumen_actual}): "))
                    except:
                        print("    El volumen debe ser un número entero")
                        continue

                    if newVolumen > 16 or newVolumen < 0:
                        print("    El volumen debe estar entre 0 y 16")
                    else:
                        self.volumen_actual = newVolumen
                        break

                while True:
                    try:
                        newPersonas = int(input(f"    Personas (Actual: {self.personas_actual}): "))
                    except:
                        print("    El número de personas debe ser un número entero")
                        continue

                    if newPersonas > 10 or newPersonas < 0:
                        print("    El número de personas debe estar entre 0 y 10")
                    else:
                        self.personas_actual = newPersonas
                        break

                while True:
                    try:
                        newVentanas = int(input(f"    Ventanas (Actual: {self.ventanas_actual}): "))
                    except:
                        print("    El número de ventanas debe ser un número entero")
                        continue

                    if newVentanas > 2 or newVentanas < 0:
                        print("    El número de ventanas debe estar entre 0 y 2")
                    else:
                        self.ventanas_actual = newVentanas
                        break

            else:
                valoresElejidos = input("   Menu de opciones a modificar: \n    1. Hora\n    2. Día\n    3. Temperatura interior\n    4. Humedad\n    5. Volumen\n    6. Personas\n    7. Ventanas\n    ¿Que valores desea modificar (introduzca el número)?")

                if valoresElejidos == '1':
                    while True:
                        try:
                            newHora = int(input(f"    Hora (Actual: {self.horaActual}): "))
                        except:
                            print("    La hora debe ser un número entero")
                            continue

                        if int(newHora) > 24 or int(newHora) < 0:
                            print("    La hora debe estar entre 0 y 24")
                        else:
                            self.horaActual = newHora
                            break

                elif valoresElejidos == '2':
                    while True:
                        try:
                            newDia = int(input(f"    Día (Actual: {self.diaActual}): "))
                        except:
                            print("    El día debe ser un número entero")
                            continue

                        if newDia > 365 or newDia < 0:
                            print("    El día debe estar entre 0 y 365")
                        else:
                            self.diaActual = newDia
                            break

                elif valoresElejidos == '3':
                    while True:
                        try:
                            newTemperatura = int(input(f"    Temperatura interior (Actual: {self.temperatura_int_actual}): "))
                        except:
                            print("    La temperatura debe ser un número entero")
                            continue

                        if newTemperatura > 40 or newTemperatura < 0:
                            print("    La temperatura debe estar entre 0 y 40")
                        else:
                            self.temperatura_int_actual = newTemperatura
                            break

                elif valoresElejidos == '4':
                    while True:
                        try:
                            newHumedad = int(input(f"    Humedad (Actual: {self.humedad_actual}): "))
                        except:
                            print("    La humedad debe ser un número entero")
                            continue

                        if newHumedad > 100 or newHumedad < 0:
                            print("    La humedad debe estar entre 0 y 100")
                        else:
                            self.humedad_actual = newHumedad
                            break

                elif valoresElejidos == '5':
                    while True:
                        try:
                            newVolumen = int(input(f"    Volumen (Actual: {self.volumen_actual}): "))
                        except:
                            print("    El volumen debe ser un número entero")
                            continue

                        if newVolumen > 16 or newVolumen < 0:
                            print("    El volumen debe estar entre 0 y 16")
                        else:
                            self.volumen_actual = newVolumen
                            break

                elif valoresElejidos == '6':
                    while True:
                        try:
                            newPersonas = int(input(f"    Personas (Actual: {self.personas_actual}): "))
                        except:
                            print("    El número de personas debe ser un número entero")
                            continue

                        if newPersonas > 10 or newPersonas < 0:
                            print("    El número de personas debe estar entre 0 y 10")
                        else:
                            self.personas_actual = newPersonas
                            break

                elif valoresElejidos == '7':
                    while True:
                        try:
                            newVentanas = int(input(f"    Ventanas (Actual: {self.ventanas_actual}): "))
                        except:
                            print("    El número de ventanas debe ser un número entero")
                            continue

                        if newVentanas > 2 or newVentanas < 0:
                            print("    El número de ventanas debe estar entre 0 y 2")
                        else:
                            self.ventanas_actual = newVentanas
                            break

                else:
                    print("    No se ha modificado ningún valor")






    # Simulación del sistema de control difuso
    def simular(self):

        while True:
            iteracciones = input("¿Cuantas iteraciones desea realizar (introduzca 'infinito' o 'inf' para realizar infinitas iteraciones)? ")
            if iteracciones == "infinito" or iteracciones == "inf":
                break
            else:
                try:
                    iteracciones = int(iteracciones)
                    break
                except:
                    print("Introduzca un número entero válido o 'infinito'/'inf' para realizar infinitas iteraciones")


        if iteracciones == "infinito" or iteracciones == "inf":
            inf = True
        else:
            inf = False
            iteracciones = int(iteracciones)

        self.menu()


        i = 1
        while not self.terminarBucle:
            self.paused_event.wait()
            


            print(f'\r##############  ITERACION: {i} ###################')
            print(f'    ----------ENTRADAS----------')
            print(f'    Hora: {self.horaActual}')
            print(f'    Día: {self.diaActual}')
            print(f'    Estación: {self.estacion}')
            print()
            print(f'    Temperatura interior: {self.temperatura_int_actual}')
            print(f'    Humedad: {self.humedad_actual}')
            print(f'    Volumen: {self.volumen_actual}')
            print(f'    Personas: {self.personas_actual}')
            print(f'    Ventanas: {self.ventanas_actual}')

            aireAcondicionadoAnterior = self.aire_acondicionado
            calefaccionAnterior = self.calefaccion
            deshumidificadorAnterior = self.deshumidificador

            salidas = self.controlador_difuso.compute(self.temperatura_int_actual, self.humedad_actual, self.volumen_actual)

            self.aire_acondicionado = salidas['aire_acondicionado']
            self.calefaccion = salidas['calefaccion']
            self.deshumidificador = salidas['deshumidificador']

            self.modificar_valores()

            print(f'    -----------NUEVAS ENTRADAS-----------')
            print(f'    Temperatura interior: {self.temperatura_int_actual}')
            print(f'    Humedad: {self.humedad_actual}')
            print(f'    Volumen: {self.volumen_actual}')
            print(f'    Personas: {self.personas_actual}')
            print(f'    Ventanas: {self.ventanas_actual}')
            print()

            print(f'    ----------SALIDAS----------')
            if aireAcondicionadoAnterior <= 1 and self.aire_acondicionado > 1:
                print(f'    Encender aire acondicionado. Potencia: \033[32m{self.aire_acondicionado}\033[0m')
            elif aireAcondicionadoAnterior > 1 and self.aire_acondicionado <= 1:
                print(f'    Apagar aire acondicionado. Potencia: \033[31m{self.aire_acondicionado}\033[0m')
            elif aireAcondicionadoAnterior <= 1 and self.aire_acondicionado <= 1:
                print(f'    Apagado aire acondicionado. Potencia: \033[31m{self.aire_acondicionado}\033[0m')
            elif aireAcondicionadoAnterior > 1 and self.aire_acondicionado > 1 and aireAcondicionadoAnterior > self.aire_acondicionado:
                print(f'    Bajar potencia aire acondicionado. Potencia: \033[32m{self.aire_acondicionado}\033[0m')
            elif aireAcondicionadoAnterior > 1 and self.aire_acondicionado > 1 and aireAcondicionadoAnterior < self.aire_acondicionado:
                print(f'    Subir potencia aire acondicionado. Potencia: \033[32m{self.aire_acondicionado}\033[0m')
            elif aireAcondicionadoAnterior == self.aire_acondicionado and self.aire_acondicionado > 1:
                print(f'    Encendido aire acondicionado. Potencia: \033[32m{self.aire_acondicionado}\033[0m')
            elif aireAcondicionadoAnterior == self.aire_acondicionado and self.aire_acondicionado <= 1:
                print(f'    Apagado. Potencia: \033[31m{self.aire_acondicionado}\033[0m')
            else:
                print(f'    Potencia aire acondicionado: {self.aire_acondicionado}')



            if calefaccionAnterior <= 1 and self.calefaccion > 1:
                print(f'    Encender calefacción. Potencia: \033[32m{self.calefaccion}\033[0m')
            elif calefaccionAnterior > 1 and self.calefaccion <= 1:
                print(f'    Apagar calefacción. Potencia: \033[31m{self.calefaccion}\033[0m')
            elif calefaccionAnterior <= 1 and self.calefaccion <= 1:
                print(f'    Apagado calefacción. Potencia: \033[31m{self.calefaccion}\033[0m')
            elif calefaccionAnterior > 1 and self.calefaccion > 1 and calefaccionAnterior > self.calefaccion:
                print(f'    Bajar potencia calefacción. Potencia: \033[32m{self.calefaccion}\033[0m')
            elif calefaccionAnterior > 1 and self.calefaccion > 1 and calefaccionAnterior < self.calefaccion:
                print(f'    Subir potencia calefacción. Potencia: \033[32m{self.calefaccion}\033[0m')
            elif calefaccionAnterior == self.calefaccion and self.calefaccion > 1:
                print(f'    Encendido calefacción. Potencia: \033[32m{self.calefaccion}\033[0m')
            elif calefaccionAnterior == self.calefaccion and self.calefaccion <= 1:
                print(f'    Apagado. Potencia: \033[31m{self.calefaccion}\033[0m')
            else:
                print(f'    Potencia calefacción: {self.calefaccion}')


            if deshumidificadorAnterior <= 1 and self.deshumidificador > 1:
                print(f'    Encender self.deshumidificador. Potencia: \033[32m{self.deshumidificador}\033[0m')
            elif deshumidificadorAnterior > 1 and self.deshumidificador <= 1:
                print(f'    Apagar self.deshumidificador. Potencia: \033[31m{self.deshumidificador}\033[0m')
            elif deshumidificadorAnterior <= 1 and self.deshumidificador <= 1:
                print(f'    Apagado deshumificador. Potencia: \033[31m{self.deshumidificador}\033[0m')
            elif deshumidificadorAnterior > 1 and self.deshumidificador > 1 and deshumidificadorAnterior > self.deshumidificador:
                print(f'    Bajar potencia self.deshumidificador. Potencia: \033[32m{self.deshumidificador}\033[0m')
            elif deshumidificadorAnterior > 1 and self.deshumidificador > 1 and deshumidificadorAnterior < self.deshumidificador:
                print(f'    Subir potencia self.deshumidificador. Potencia: \033[32m{self.deshumidificador}\033[0m')
            elif deshumidificadorAnterior == self.deshumidificador and self.deshumidificador > 1:
                print(f'    Encendido self.deshumidificador. Potencia: \033[32m{self.deshumidificador}\033[0m')
            elif deshumidificadorAnterior == self.deshumidificador and self.deshumidificador <= 1:
                print(f'    Apagado. Potencia: \033[31m{self.deshumidificador}\033[0m')
            else:
                print(f'    Potencia self.deshumidificador: {self.deshumidificador}')


            i += 1


            if inf == False and i > iteracciones:
                break




            time.sleep(4)

        print("Simulación finalizada")
        # self.terminar_event.set()


