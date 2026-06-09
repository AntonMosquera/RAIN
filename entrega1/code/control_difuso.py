import numpy as np
import skfuzzy as fuzz
import skfuzzy.control as ctrl

class ControlDifuso:
    def __init__(self):
        # Definir las variables de entrada
        self.temperatura_interior = ctrl.Antecedent(np.arange(0, 40, 1), 'temperatura_interior')
        self.humedad = ctrl.Antecedent(np.arange(0, 100, 1), 'humedad')
        self.personas = ctrl.Antecedent(np.arange(0, 10, 1), 'personas')
        self.volumen = ctrl.Antecedent(np.arange(0, 16, 1), 'volumen')
        self.ventanas = ctrl.Antecedent(np.arange(0, 10, 1), 'ventanas')

        # Definir las variables de salida
        self.aire_acondicionado = ctrl.Consequent(np.arange(0, 100, 1), 'aire_acondicionado')
        self.calefaccion = ctrl.Consequent(np.arange(0, 100, 1), 'calefaccion')
        self.deshumidificador = ctrl.Consequent(np.arange(0, 100, 1), 'deshumidificador')

        # Definir los conjuntos difusos
        self.definir_funciones()

        # Definir las reglas
        reglas = self.definir_reglas()

        # Crear el sistema de control difuso
        sistema = ctrl.ControlSystem(reglas)
        self.simulacion = ctrl.ControlSystemSimulation(sistema)
        

    def definir_funciones(self):
        # Conjuntos difusos para la temperatura interior
        self.temperatura_interior['muy_fría'] = fuzz.trimf(self.temperatura_interior.universe, [0, 0, 10])
        self.temperatura_interior['fría'] = fuzz.trimf(self.temperatura_interior.universe, [8, 15, 20])
        self.temperatura_interior['caliente'] = fuzz.trimf(self.temperatura_interior.universe, [18, 26, 30])
        self.temperatura_interior['muy_caliente'] = fuzz.trimf(self.temperatura_interior.universe, [28, 40, 40])

        # Conjuntos difusos para la humedad
        self.humedad['muy_baja'] = fuzz.trimf(self.humedad.universe, [0, 0, 25])
        self.humedad['baja'] = fuzz.trimf(self.humedad.universe, [20, 35, 50])
        self.humedad['alta'] = fuzz.trimf(self.humedad.universe, [45, 60, 75])
        self.humedad['muy_alta'] = fuzz.trimf(self.humedad.universe, [70, 100, 100])

        # Conjuntos difusos para la cantidad de personas
        self.personas['vacío'] = fuzz.trimf(self.personas.universe, [0, 0, 2])
        self.personas['pocas'] = fuzz.trimf(self.personas.universe, [1, 2, 5])
        self.personas['muchas'] = fuzz.trimf(self.personas.universe, [4, 10, 10])

        # Conjuntos difusos para el volumen
        self.volumen['pequeño'] = fuzz.trimf(self.volumen.universe, [0, 0, 8])
        self.volumen['grande'] = fuzz.trimf(self.volumen.universe, [7, 16, 16])

        # Conjuntos difusos para la posicion de las ventanas
        self.ventanas['cerradas'] = fuzz.trimf(self.ventanas.universe, [0, 0, 5])
        self.ventanas['abiertas'] = fuzz.trimf(self.ventanas.universe, [4, 10, 10])

        # Conjuntos difusos para el aire acondicionado
        self.aire_acondicionado['apagado'] = fuzz.trimf(self.aire_acondicionado.universe, [0, 0, 1])
        self.aire_acondicionado['bajo'] = fuzz.trimf(self.aire_acondicionado.universe, [1, 15, 30])
        self.aire_acondicionado['medio'] = fuzz.trimf(self.aire_acondicionado.universe, [25, 50, 80])
        self.aire_acondicionado['alto'] = fuzz.trimf(self.aire_acondicionado.universe, [75, 100, 100])

        # Conjuntos difusos para la calefaccion
        self.calefaccion['apagado'] = fuzz.trimf(self.calefaccion.universe, [0, 0, 1])
        self.calefaccion['bajo'] = fuzz.trimf(self.calefaccion.universe, [1, 15, 30])
        self.calefaccion['medio'] = fuzz.trimf(self.calefaccion.universe, [25, 50, 80])
        self.calefaccion['alto'] = fuzz.trimf(self.calefaccion.universe, [75, 100, 100])

        # Conjuntos difusos para el deshumidificador
        self.deshumidificador['apagado'] = fuzz.trimf(self.deshumidificador.universe, [0, 0, 1])
        self.deshumidificador['bajo'] = fuzz.trimf(self.deshumidificador.universe, [1, 15, 30])
        self.deshumidificador['medio'] = fuzz.trimf(self.deshumidificador.universe, [25, 50, 80])
        self.deshumidificador['alto'] = fuzz.trimf(self.deshumidificador.universe, [75, 100, 100])
        
    def definir_reglas(self):
        # Reglas para el aire acondicionado
        # Aire apagado
        regla1 = ctrl.Rule(self.temperatura_interior['muy_fría'] | self.temperatura_interior['fría'], self.aire_acondicionado['apagado'])
        regla2 = ctrl.Rule(self.temperatura_interior['caliente'] & self.humedad['muy_baja'], self.aire_acondicionado['apagado'])
        regla3 = ctrl.Rule(self.temperatura_interior['caliente'] & self.humedad['baja'], self.aire_acondicionado['apagado'])
        regla4 = ctrl.Rule(self.volumen['pequeño'] & self.ventanas['abiertas'] & self.personas['vacío'], self.aire_acondicionado['apagado'])
        # Aire bajo
        regla5 = ctrl.Rule(self.temperatura_interior['caliente'] & self.humedad['alta'], self.aire_acondicionado['bajo'])
        regla6= ctrl.Rule(self.temperatura_interior['muy_caliente'] & self.humedad['muy_baja'], self.aire_acondicionado['bajo'])
        regla7 = ctrl.Rule(self.volumen['pequeño'] & self.ventanas['abiertas'] & (self.personas['pocas'] | self.personas['muchas']), self.aire_acondicionado['bajo'])
        regla8 = ctrl.Rule(self.volumen['pequeño'] & self.ventanas['cerradas'] & self.personas['vacío'], self.aire_acondicionado['bajo'])
        regla9 = ctrl.Rule(self.volumen['grande'] & self.ventanas['abiertas'] & self.personas['vacío'], self.aire_acondicionado['bajo'])
        # Aire medio
        regla10 = ctrl.Rule(self.temperatura_interior['caliente'] & self.humedad['muy_alta'], self.aire_acondicionado['medio'])
        regla11 = ctrl.Rule(self.temperatura_interior['muy_caliente'] & self.humedad['baja'], self.aire_acondicionado['medio'])
        regla12 = ctrl.Rule(self.temperatura_interior['muy_caliente'] & self.humedad['alta'], self.aire_acondicionado['medio'])
        regla13 = ctrl.Rule(self.volumen['pequeño'] & self.ventanas['cerradas'] & (self.personas['pocas'] | self.personas['muchas']), self.aire_acondicionado['medio'])
        regla14 = ctrl.Rule(self.volumen['grande'] & self.ventanas['abiertas'] & (self.personas['pocas'] | self.personas['muchas']), self.aire_acondicionado['medio'])
        regla15 = ctrl.Rule(self.volumen['grande'] & self.ventanas['cerradas'] & self.personas['vacío'], self.aire_acondicionado['medio'])
        # Aire alto
        regla16 = ctrl.Rule(self.temperatura_interior['muy_caliente'] & (self.humedad['muy_alta'] | self.humedad['alta']), self.aire_acondicionado['alto'])
        regla17 = ctrl.Rule(self.volumen['grande'] & self.ventanas['cerradas'] & (self.personas['pocas'] | self.personas['muchas']), self.aire_acondicionado['alto'])

        # Reglas para la calefaccion
        # Calefaccion apagada
        regla18 = ctrl.Rule(self.temperatura_interior['muy_caliente'] | self.temperatura_interior['caliente'], self.calefaccion['apagado'])
        regla19 = ctrl.Rule(self.temperatura_interior['fría'] & self.humedad['muy_baja'], self.calefaccion['apagado'])
        regla20 = ctrl.Rule(self.temperatura_interior['fría'] & self.humedad['baja'], self.calefaccion['apagado'])
        regla21 = ctrl.Rule(self.volumen['pequeño'] & self.ventanas['cerradas'] & (self.personas['pocas'] | self.personas['muchas']), self.calefaccion['apagado'])
        # Calefaccion baja
        regla22 = ctrl.Rule(self.temperatura_interior['fría'] & self.humedad['alta'], self.calefaccion['bajo'])
        regla23 = ctrl.Rule(self.temperatura_interior['muy_fría'] & self.humedad['muy_baja'], self.calefaccion['bajo'])
        regla24 = ctrl.Rule(self.volumen['pequeño'] & self.ventanas['cerradas'] & self.personas['vacío'], self.calefaccion['bajo'])
        regla25 = ctrl.Rule(self.volumen['pequeño'] & self.ventanas['abiertas'] & (self.personas['pocas'] | self.personas['muchas']), self.calefaccion['bajo'])
        regla26 = ctrl.Rule(self.volumen['grande'] & self.ventanas['cerradas'] & (self.personas['pocas'] | self.personas['muchas']), self.calefaccion['bajo'])
        # Calefaccion media
        regla27 = ctrl.Rule(self.temperatura_interior['fría'] & self.humedad['muy_alta'], self.calefaccion['medio'])
        regla28 = ctrl.Rule(self.temperatura_interior['muy_fría'] & self.humedad['baja'], self.calefaccion['medio'])
        regla29 = ctrl.Rule(self.volumen['pequeño'] & self.ventanas['abiertas'] & self.personas['vacío'], self.calefaccion['medio'])
        regla30 = ctrl.Rule(self.volumen['grande'] & self.ventanas['cerradas'] & self.personas['vacío'], self.calefaccion['medio'])
        regla31 = ctrl.Rule(self.volumen['grande'] & self.ventanas['abiertas'] & (self.personas['pocas'] | self.personas['muchas']), self.calefaccion['medio'])
        # Calefaccion alta
        regla32 = ctrl.Rule(self.temperatura_interior['muy_fría'] & (self.humedad['muy_alta'] | self.humedad['alta']), self.calefaccion['alto'])
        regla33 = ctrl.Rule(self.volumen['grande'] & self.ventanas['abiertas'] & self.personas['vacío'], self.calefaccion['alto'])

        # Reglas para el deshumidificador
        # Deshumidificador apagado
        regla34 = ctrl.Rule(self.humedad['baja'] | self.humedad['muy_baja'], self.deshumidificador['apagado'])
        # Deshumidificador bajo
        regla35 = ctrl.Rule(self.humedad['alta'] & self.volumen['pequeño'], self.deshumidificador['bajo'])
        # Deshumidificador medio
        regla36 = ctrl.Rule(self.humedad['alta'] & self.volumen['grande'], self.deshumidificador['medio'])
        regla37 = ctrl.Rule(self.humedad['muy_alta'] & self.volumen['pequeño'], self.deshumidificador['medio'])
        # Deshumidificador alto
        regla38 = ctrl.Rule(self.humedad['muy_alta'] & self.volumen['grande'], self.deshumidificador['alto'])

        return [regla1, regla2, regla3, regla4, regla5, regla6, regla7, regla8, regla9, regla10, regla11, regla12, regla13, regla14, regla15, regla16, regla17, regla18, regla19, regla20, regla21, regla22, regla23, regla24, regla25, regla26, regla27, regla28, regla29, regla30, regla31, regla32, regla33, regla34, regla35, regla36, regla37, regla38]

    def compute(self, temp_int_actual, humedad_actual, personas_actual, volumen_actual, ventanas_actual):

        # Introducir entradas en el sistema de control difuso
        self.simulacion.input['temperatura_interior'] = temp_int_actual
        self.simulacion.input['humedad'] = humedad_actual
        self.simulacion.input['personas'] = personas_actual
        self.simulacion.input['volumen'] = volumen_actual
        self.simulacion.input['ventanas'] = ventanas_actual

        # Computar el sistema de control difuso
        self.simulacion.compute()

        # Obtener las salidas
        salidas = {
            'aire_acondicionado': self.simulacion.output['aire_acondicionado'],
            'calefaccion': self.simulacion.output['calefaccion'],
            'deshumidificador': self.simulacion.output['deshumidificador']
        }

        return salidas