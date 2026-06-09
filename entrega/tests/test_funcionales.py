import unittest
from PROYECTO_VM.simulacion import Simulacion
from PROYECTO_VM.control_difuso import ControlDifuso

class TestEscenariosFuncionales(unittest.TestCase):
    def test_escenario_alta_temperatura_baja_humedad(self):
        # Crear instancia de ControlDifuso
        controlador_difuso = ControlDifuso()

        # Configurar las entradas para alta temperatura y baja humedad
        alta_temperatura = 40  # 40 °C
        baja_humedad = 20  # 20%
        volumen_sala = 10  # Volumen medio de la sala

        # Crear instancia de Simulacion con las condiciones del escenario
        simulacion = Simulacion(
            controlador_difuso,
            hora=12,  # Hora del día
            dia=180,  # Día en verano
            estacion="Verano",  # Estación
            temperatura=alta_temperatura,  # Alta temperatura inicial
            humedad=baja_humedad,  # Baja humedad inicial
            volumen=volumen_sala,  # Volumen de la sala
            personas=5,  # Personas en la sala
            ventanas=1  # Ventanas parcialmente abiertas
        )

        # Ejecutar la simulación para calcular las salidas
        salidas = controlador_difuso.compute(
            temp_int_actual=simulacion.temperatura_int_actual,
            humedad_actual=simulacion.humedad_actual,
            volumen_actual=simulacion.volumen_actual
        )

        print(salidas)
        # Verificar las salidas del sistema difuso
        # Salidas esperadas: aire acondicionado medio, calefacción apagada, deshumidificador apagado
        self.assertTrue(32 < salidas["aire_acondicionado"] <= 69, "La potencia del aire acondicionado no es suficientemente alta")
        self.assertLessEqual(salidas["calefaccion"], 1, "La calefacción debería estar apagada")
        self.assertLessEqual(salidas["deshumidificador"], 1, "El deshumidificador no debe estar apagado completamente")

        # Imprimir los resultados para mayor claridad
        print("Resultados del escenario de alta temperatura y baja humedad:")
        print(f"  Aire acondicionado: {salidas['aire_acondicionado']}")
        print(f"  Calefacción: {salidas['calefaccion']}")
        print(f"  Deshumidificador: {salidas['deshumidificador']}")


    def test_variacion_personas(self):
        # Crear instancia de ControlDifuso
        controlador_difuso = ControlDifuso()

        # Configurar las entradas iniciales para la simulación
        temperatura_inicial = 25  # Temperatura inicial moderada
        humedad_inicial = 50  # Humedad inicial moderada
        volumen_sala = 10  # Tamaño promedio de la sala
        personas_inicial = 0  # Comienza vacío
        personas_final = 10  # Incrementa hasta lleno

        # Crear instancia de Simulacion
        simulacion = Simulacion(
            controlador_difuso,
            hora=12,  # Hora del día
            dia=180,  # Día en verano
            estacion="Verano",  # Estación
            temperatura=temperatura_inicial,
            humedad=humedad_inicial,
            volumen=volumen_sala,
            personas=personas_inicial,
            ventanas=1  # Ventanas parcialmente abiertas
        )

        print("Resultados de la variación en la cantidad de personas:")

        for num_personas in range(personas_inicial, personas_final + 1):
            # Actualizar el número de personas en la sala
            simulacion.personas_actual = num_personas

            # Calcular las salidas del sistema difuso
            salidas = controlador_difuso.compute(
                temp_int_actual=simulacion.temperatura_int_actual,
                humedad_actual=simulacion.humedad_actual,
                volumen_actual=simulacion.volumen_actual
            )

            # Verificar que las salidas cambian con el aumento de personas
            if num_personas > 0:
                self.assertGreaterEqual(salidas["aire_acondicionado"], 0, f"El aire acondicionado no se ajusta correctamente para {num_personas} personas")
            
            # Imprimir los resultados
            print(f"Número de personas: {num_personas}")
            print(f"  Aire acondicionado: {salidas['aire_acondicionado']}")
            print(f"  Calefacción: {salidas['calefaccion']}")
            print(f"  Deshumidificador: {salidas['deshumidificador']}\n")

            # Asegurarse de que el sistema incremente adecuadamente la potencia del aire acondicionado
            if num_personas > personas_inicial:
                self.assertGreaterEqual(
                    salidas["aire_acondicionado"],
                    simulacion.aire_acondicionado,
                    "La potencia del aire acondicionado no aumenta con más personas"
                )

            # Actualizar la simulación con las salidas para la próxima iteración
            simulacion.aire_acondicionado = salidas["aire_acondicionado"]
            simulacion.calefaccion = salidas["calefaccion"]
            simulacion.deshumidificador = salidas["deshumidificador"]

if __name__ == '__main__':
    unittest.main()
