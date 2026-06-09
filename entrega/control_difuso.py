import numpy as np
import skfuzzy as fuzz
import skfuzzy.control as ctrl

class ControlDifuso:
    def __init__(self):
        # Definir las variables de entrada
        self.temperatura_interior = ctrl.Antecedent(np.arange(0, 40, 1), 'temperatura_interior')
        self.humedad = ctrl.Antecedent(np.arange(0, 100, 1), 'humedad')
        self.volumen = ctrl.Antecedent(np.arange(0, 16, 1), 'volumen')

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
        print("Control difuso inicializado")

    def definir_funciones(self):
        # Conjuntos difusos para la temperatura interior
        self.temperatura_interior['muy_fría'] = fuzz.trimf(self.temperatura_interior.universe, [0, 0, 14])
        self.temperatura_interior['fría'] = fuzz.trimf(self.temperatura_interior.universe, [12, 16, 22])
        self.temperatura_interior['caliente'] = fuzz.trimf(self.temperatura_interior.universe, [20, 26, 32])
        self.temperatura_interior['muy_caliente'] = fuzz.trimf(self.temperatura_interior.universe, [30, 40, 40])

        # Conjuntos difusos para la humedad
        self.humedad['muy_baja'] = fuzz.trimf(self.humedad.universe, [0, 0, 25])
        self.humedad['baja'] = fuzz.trimf(self.humedad.universe, [20, 35, 50])
        self.humedad['alta'] = fuzz.trimf(self.humedad.universe, [45, 60, 75])
        self.humedad['muy_alta'] = fuzz.trimf(self.humedad.universe, [70, 100, 100])

        # Conjuntos difusos para el volumen
        self.volumen['pequeño'] = fuzz.trimf(self.volumen.universe, [0, 6, 8])
        self.volumen['grande'] = fuzz.trimf(self.volumen.universe, [7, 12, 12])

        # Conjuntos difusos para el aire acondicionado
        self.aire_acondicionado['apagado'] = fuzz.trimf(self.aire_acondicionado.universe, [0, 0, 1])
        self.aire_acondicionado['bajo'] = fuzz.trimf(self.aire_acondicionado.universe, [1, 15, 37])
        self.aire_acondicionado['medio'] = fuzz.trimf(self.aire_acondicionado.universe, [32, 50, 69])
        self.aire_acondicionado['alto'] = fuzz.trimf(self.aire_acondicionado.universe, [63, 100, 100])

        # Conjuntos difusos para la calefaccion
        self.calefaccion['apagado'] = fuzz.trimf(self.calefaccion.universe, [0, 0, 1])
        self.calefaccion['bajo'] = fuzz.trimf(self.calefaccion.universe, [1, 15, 37])
        self.calefaccion['medio'] = fuzz.trimf(self.calefaccion.universe, [32, 50, 69])
        self.calefaccion['alto'] = fuzz.trimf(self.calefaccion.universe, [63, 100, 100])

        # Conjuntos difusos para el deshumidificador
        self.deshumidificador['apagado'] = fuzz.trimf(self.deshumidificador.universe, [0, 0, 1])
        self.deshumidificador['bajo'] = fuzz.trimf(self.deshumidificador.universe, [1, 15, 37])
        self.deshumidificador['medio'] = fuzz.trimf(self.deshumidificador.universe, [32, 50, 69])
        self.deshumidificador['alto'] = fuzz.trimf(self.deshumidificador.universe, [63, 100, 100])
        
    def definir_reglas(self):
        # Reglas para el aire acondicionado
        # Aire apagado
        regla1 = ctrl.Rule(self.temperatura_interior['muy_fría'] | self.temperatura_interior['fría'], self.aire_acondicionado['apagado'])
        # Aire bajo
        regla2 = ctrl.Rule(self.temperatura_interior['caliente'] & self.humedad['muy_baja'], self.aire_acondicionado['bajo'])
        # Aire medio
        regla3 = ctrl.Rule(self.temperatura_interior['caliente'] & (self.humedad['alta'] | self.humedad['baja']), self.aire_acondicionado['medio'])
        regla4 = ctrl.Rule(self.temperatura_interior['muy_caliente'] & ( self.humedad['muy_baja'] | self.humedad['baja']), self.aire_acondicionado['medio'])
        # Aire alto
        regla5 = ctrl.Rule(self.temperatura_interior['caliente'] & self.humedad['muy_alta'], self.aire_acondicionado['alto'])
        regla6 = ctrl.Rule(self.temperatura_interior['muy_caliente'] & (self.humedad['muy_alta'] | self.humedad['alta']), self.aire_acondicionado['alto'])
        
        # Reglas para la calefaccion
        # Calefaccion apagada
        regla7 = ctrl.Rule(self.temperatura_interior['muy_caliente'] | self.temperatura_interior['caliente'], self.calefaccion['apagado']) 
        # Calefaccion baja
        regla8 = ctrl.Rule(self.temperatura_interior['fría'] & self.humedad['muy_baja'], self.calefaccion['bajo'])
        # Calefaccion media
        regla9 = ctrl.Rule(self.temperatura_interior['fría'] & (self.humedad['alta'] | self.humedad['baja']), self.calefaccion['medio'])
        regla10 = ctrl.Rule(self.temperatura_interior['muy_fría'] & (self.humedad['muy_baja'] | self.humedad['baja']), self.calefaccion['medio'])
        # Calefaccion alta
        regla11 = ctrl.Rule(self.temperatura_interior['fría'] & self.humedad['muy_alta'], self.calefaccion['alto'])
        regla12 = ctrl.Rule(self.temperatura_interior['muy_fría'] & (self.humedad['muy_alta'] | self.humedad['alta']), self.calefaccion['alto'])
        
        # Reglas para el deshumidificador
        # Deshumidificador apagado
        regla13 = ctrl.Rule(self.humedad['muy_baja'], self.deshumidificador['apagado'])
        # Deshumidificador bajo
        regla14 = ctrl.Rule(self.humedad['baja'], self.deshumidificador['bajo'])
        # Deshumidificador medio
        regla15 = ctrl.Rule(self.humedad['alta'], self.deshumidificador['medio'])
        regla16 = ctrl.Rule(self.humedad['muy_alta'] & self.volumen['pequeño'], self.deshumidificador['medio'])
        # Deshumidificador alto
        regla17 = ctrl.Rule(self.humedad['muy_alta'] & self.volumen['grande'], self.deshumidificador['alto'])

        return [regla1, regla2, regla4, regla5, regla6, regla9, regla7, regla3, regla8, regla11, regla10, regla12, regla13, regla14, regla15, regla16, regla17]

    def compute(self, temp_int_actual, humedad_actual, volumen_actual):

        # Introducir entradas en el sistema de control difuso
        self.simulacion.input['temperatura_interior'] = temp_int_actual
        self.simulacion.input['humedad'] = humedad_actual
        self.simulacion.input['volumen'] = volumen_actual

        # Calcular el grado de pertenencia de 'temp_int_actual' en el conjunto 'caliente'
        def grado_pertenencia(variable, valor, actual):
            return fuzz.interp_membership(variable.universe, variable[valor].mf, actual)

        # Computar el sistema de control difuso
        self.simulacion.compute()
        # Obtener las salidas
        salidas = {
            'aire_acondicionado': self.simulacion.output['aire_acondicionado'],
            'calefaccion': self.simulacion.output['calefaccion'],
            'deshumidificador': self.simulacion.output['deshumidificador']
        }

        return salidas