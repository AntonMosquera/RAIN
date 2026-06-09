import skfuzzy.control as ctrl
import numpy as np
import skfuzzy as fuzz
from control_difuso import ControlDifuso
import random

class Simulacion:
    def __init__(self, controlador_difuso):
        self.controlador_difuso = controlador_difuso

        # VARIABLES DE ENTRADA PRIMERA ITERACIÓN

        self.tempInterior = random.randint(0, 40)
        self.humedad = random.randint(0, 100)
        self.numPersonas = random.randint(0, 10)
        self.volumen = random.randint(0, 16)
        self.ventanas = random.randint(0, 10)


        self.aire_acondicionado = 0
        self.calefaccion = 0
        self.deshumidificador = 0


    def modificar_valores(self, aire_acondicionado, calefaccion, deshumidificador):
        
        if aire_acondicionado > 1 and calefaccion > 1:
            if aire_acondicionado > calefaccion:
                nuevoAire = round(aire_acondicionado-calefaccion)
                self.aire_acondicionado = aire_acondicionado - calefaccion
                self.calefaccion = 0

                if self.tempInterior > 1:
                    if nuevoAire <= 25:
                        self.tempInterior -= 1
                        # print(f'                T:  - 1')             Descomentar para ver el cambio de temperatura
                    elif nuevoAire > 25 and nuevoAire <= 50:
                        self.tempInterior -= 2
                        # print(f'                T:  - 2') 
                    elif nuevoAire > 50 and nuevoAire <= 75:
                        self.tempInterior -= 3
                        # print(f'                T:  - 3')
                    elif nuevoAire > 75 and nuevoAire <= 100:
                        self.tempInterior -= 4
                        # print(f'                T:  - 4')
                else:
                    self.tempInterior = 0 
                
            
            elif calefaccion > aire_acondicionado:
                nuevaCalefaccion = round(calefaccion-aire_acondicionado)
                self.calefaccion = calefaccion - aire_acondicionado
                self.aire_acondicionado = 0

                if self.tempInterior < 40:
                    if nuevaCalefaccion <= 25:
                        self.tempInterior += 1
                        # print(f'                T:  + 1')
                    elif nuevaCalefaccion > 25 and nuevaCalefaccion <= 50:
                        self.tempInterior += 2
                        # print(f'                T:  + 2')
                    elif nuevaCalefaccion > 50 and nuevaCalefaccion <= 75:
                        self.tempInterior += 3
                        # print(f'                T:  + 3')
                    elif nuevaCalefaccion > 75 and nuevaCalefaccion <= 100:
                        self.tempInterior += 4
                        # print(f'                T:  + 4')
                else:
                    self.tempInterior = 40

                self.aire_acondicionado = 0

        else:
            if aire_acondicionado > 1 and aire_acondicionado <= 100:
                nuevoAire = round(aire_acondicionado)
                self.aire_acondicionado = aire_acondicionado

                if self.tempInterior > 1:
                    if nuevoAire <= 25:
                        self.tempInterior -= 1
                        # print(f'                T:  - 1')
                    elif nuevoAire > 25 and nuevoAire <= 50:
                        self.tempInterior -= 2
                        # print(f'                T:  - 2')
                    elif nuevoAire > 50 and nuevoAire <= 75:
                        self.tempInterior -= 3
                        # print(f'                T:  - 3')
                    elif nuevoAire > 75 and nuevoAire <= 100:
                        self.tempInterior -= 4
                        # print(f'                T:  - 4')
                else:
                    self.tempInterior = 0
        

            if calefaccion > 1 and calefaccion <= 100:
                nuevaCalefaccion = round(calefaccion)
                self.calefaccion = calefaccion

                if self.tempInterior > 1:
                    if nuevaCalefaccion <= 25:
                        self.tempInterior += 1
                        # print(f'                T:  + 1')
                    elif nuevaCalefaccion > 25 and nuevaCalefaccion <= 50:
                        self.tempInterior += 2
                        # print(f'                T:  + 2')
                    elif nuevaCalefaccion > 50 and nuevaCalefaccion <= 75:
                        self.tempInterior += 3
                        # print(f'                T:  + 3')
                    elif nuevaCalefaccion > 75 and nuevaCalefaccion <= 100:
                        self.tempInterior += 4
                        # print(f'                T:  + 4')
                else:
                    self.tempInterior = 0


        if deshumidificador > 1 and deshumidificador <= 100:
            nuevoDeshumidificador = round(deshumidificador)
            self.deshumidificador = deshumidificador

            if self.humedad > 1:
                if nuevoDeshumidificador <= 25:
                    self.humedad -= 1
                    # print(f'                H:  - 1')
                elif nuevoDeshumidificador > 25 and nuevoDeshumidificador <= 50:
                    self.humedad -= 2
                    # print(f'                H:  - 2')
                elif nuevoDeshumidificador > 50 and nuevoDeshumidificador <= 75:
                    self.humedad -= 3
                    # print(f'                H:  - 3')
                elif nuevoDeshumidificador > 75 and nuevoDeshumidificador <= 100:
                    self.humedad -= 4
                    # print(f'                H:  - 4')
            else:
                self.humedad = 0




    # Simulación del sistema de control difuso
    def simular(self):

        for i in range(1,4):
            print(f'\rITERACION: {i}')



            aireAcondicionadoAnterior = self.aire_acondicionado
            calefaccionAnterior = self.calefaccion
            deshumidificadorAnterior = self.deshumidificador

            salidas = self.controlador_difuso.compute(self.tempInterior, self.humedad, self.numPersonas, self.volumen, self.ventanas)


            self.modificar_valores(salidas['aire_acondicionado'], salidas['calefaccion'], salidas['deshumidificador'])

            print(f'    Temperatura interior: {self.tempInterior}')
            print(f'    Humedad: {self.humedad}')
            print(f'    Número de personas: {self.numPersonas}')
            print(f'    Volumen: {self.volumen}')
            print(f'    Ventanas: {self.ventanas}')

            print()

            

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
                print(f'    Encender deshumidificador. Potencia: \033[32m{self.deshumidificador}\033[0m')
            elif deshumidificadorAnterior > 1 and self.deshumidificador <= 1:
                print(f'    Apagar deshumidificador. Potencia: \033[31m{self.deshumidificador}\033[0m')
            elif deshumidificadorAnterior <= 1 and self.deshumidificador <= 1:
                print(f'    Apagado deshumificador. Potencia: \033[31m{self.deshumidificador}\033[0m')
            elif deshumidificadorAnterior > 1 and self.deshumidificador > 1 and deshumidificadorAnterior > self.deshumidificador:
                print(f'    Bajar potencia deshumidificador. Potencia: \033[32m{self.deshumidificador}\033[0m')
            elif deshumidificadorAnterior > 1 and self.deshumidificador > 1 and deshumidificadorAnterior < self.deshumidificador:
                print(f'    Subir potencia deshumidificador. Potencia: \033[32m{self.deshumidificador}\033[0m')
            elif deshumidificadorAnterior == self.deshumidificador and self.deshumidificador > 1:
                print(f'    Encendido deshumidificador. Potencia: \033[32m{self.deshumidificador}\033[0m')
            elif deshumidificadorAnterior == self.deshumidificador and self.deshumidificador <= 1:
                print(f'    Apagado. Potencia: \033[31m{self.deshumidificador}\033[0m')
            else:
                print(f'    Potencia deshumidificador: {self.deshumidificador}')
