import unittest
from PROYECTO_VM.simulacion import Simulacion
from PROYECTO_VM.control_difuso import ControlDifuso
import skfuzzy as fuzz

class TestInicializacionControlDifuso(unittest.TestCase):
    def test_inicializacion_variables(self):
        # Crear una instancia de ControlDifuso
        controlador_difuso = ControlDifuso()

        # Verificar que las variables de entrada están definidas y tienen un rango correcto
        self.assertIsNotNone(controlador_difuso.temperatura_interior, "La variable 'temperatura_interior' no está inicializada")
        self.assertIsNotNone(controlador_difuso.humedad, "La variable 'humedad' no está inicializada")
        self.assertIsNotNone(controlador_difuso.volumen, "La variable 'volumen' no está inicializada")

        self.assertEqual(controlador_difuso.temperatura_interior.universe[0], 0, "El rango inferior de 'temperatura_interior' no es correcto")
        self.assertEqual(controlador_difuso.temperatura_interior.universe[-1], 39, "El rango superior de 'temperatura_interior' no es correcto")
        self.assertEqual(controlador_difuso.humedad.universe[0], 0, "El rango inferior de 'humedad' no es correcto")
        self.assertEqual(controlador_difuso.humedad.universe[-1], 99, "El rango superior de 'humedad' no es correcto")
        self.assertEqual(controlador_difuso.volumen.universe[0], 0, "El rango inferior de 'volumen' no es correcto")
        self.assertEqual(controlador_difuso.volumen.universe[-1], 15, "El rango superior de 'volumen' no es correcto")

        # Verificar que las variables de salida están definidas y tienen un rango correcto
        self.assertIsNotNone(controlador_difuso.aire_acondicionado, "La variable 'aire_acondicionado' no está inicializada")
        self.assertIsNotNone(controlador_difuso.calefaccion, "La variable 'calefaccion' no está inicializada")
        self.assertIsNotNone(controlador_difuso.deshumidificador, "La variable 'deshumidificador' no está inicializada")

        self.assertEqual(controlador_difuso.aire_acondicionado.universe[0], 0, "El rango inferior de 'aire_acondicionado' no es correcto")
        self.assertEqual(controlador_difuso.aire_acondicionado.universe[-1], 99, "El rango superior de 'aire_acondicionado' no es correcto")
        self.assertEqual(controlador_difuso.calefaccion.universe[0], 0, "El rango inferior de 'calefaccion' no es correcto")
        self.assertEqual(controlador_difuso.calefaccion.universe[-1], 99, "El rango superior de 'calefaccion' no es correcto")
        self.assertEqual(controlador_difuso.deshumidificador.universe[0], 0, "El rango inferior de 'deshumidificador' no es correcto")
        self.assertEqual(controlador_difuso.deshumidificador.universe[-1], 99, "El rango superior de 'deshumidificador' no es correcto")

        print("Inicialización de variables correcta")



    def test_aplicacion_reglas_difusas(self):
        # Crear una instancia de ControlDifuso
        controlador_difuso = ControlDifuso()

        # Valores de entrada para probar
        temperatura_interior = 30  # Caliente o muy caliente
        humedad = 20  # Muy baja humedad
        volumen = 10  # Volumen grande

        # Calcular el grado de pertenencia de cada entrada a los conjuntos difusos
        grado_temp_caliente = fuzz.interp_membership(
            controlador_difuso.temperatura_interior.universe,
            controlador_difuso.temperatura_interior['caliente'].mf,
            temperatura_interior
        )

        grado_humedad_baja = fuzz.interp_membership(
            controlador_difuso.humedad.universe,
            controlador_difuso.humedad['baja'].mf,
            humedad
        )

        # Esperar que las reglas relacionadas con alta temperatura y baja humedad se activen
        esperado_aire_acondicionado_alto = max(grado_temp_caliente, grado_humedad_baja)

        # Calcular las salidas usando el sistema de control difuso
        salidas = controlador_difuso.compute(temperatura_interior, humedad, volumen)

        print(salidas)
        # Imprimir los resultados
        print("Resultados de la aplicación de reglas difusas:")
        print(f"  Entrada: Temperatura = {temperatura_interior}, Humedad = {humedad}, Volumen = {volumen}")
        print(f"  Salida Aire Acondicionado: {salidas['aire_acondicionado']}")
        print(f"  Salida Calefacción: {salidas['calefaccion']}")
        print(f"  Salida Deshumidificador: {salidas['deshumidificador']}")

        # Verificar que las salidas se correspondan con las reglas
        # Salidas esperadas: aire acondicionado bajo, calefacción apagada, deshumidificador apagado
        self.assertTrue(1 < salidas['aire_acondicionado'] <= 37, "La potencia del aire acondicionado no es suficientemente alta")
        self.assertLessEqual(salidas['calefaccion'], 1, "La calefacción debería estar apagada en este escenario")
        self.assertLessEqual(salidas['deshumidificador'], 1, "El deshumidificador debe estar ajustado correctamente")

    def test_modificar_valores(self):
        # Crear instancia de ControlDifuso
        controlador_difuso = ControlDifuso()

        # Crear instancia de Simulacion
        simulacion = Simulacion(
            controlador_difuso,
            hora=12,  # Hora inicial
            dia=180,  # Día en verano
            estacion="Verano",  # Estación inicial
            temperatura=25,  # Temperatura inicial
            humedad=50,  # Humedad inicial
            volumen=10,  # Volumen de la sala
            personas=5,  # Personas en la sala
            ventanas=1  # Ventanas parcialmente abiertas
        )

        # Guardar valores iniciales
        temperatura_anterior = simulacion.temperatura_int_actual
        humedad_anterior = simulacion.humedad_actual
        personas_anterior = simulacion.personas_actual
        ventanas_anterior = simulacion.ventanas_actual

        # Ejecutar varias iteraciones de modificar_valores
        for i in range(10):
            simulacion.modificar_valores()

            # Verificar que los valores están dentro de los rangos esperados
            self.assertGreaterEqual(simulacion.temperatura_int_actual, 0, "La temperatura está fuera del rango (menor a 0)")
            self.assertLessEqual(simulacion.temperatura_int_actual, 40, "La temperatura está fuera del rango (mayor a 40)")

            self.assertGreaterEqual(simulacion.humedad_actual, 0, "La humedad está fuera del rango (menor a 0)")
            self.assertLessEqual(simulacion.humedad_actual, 100, "La humedad está fuera del rango (mayor a 100)")

            self.assertGreaterEqual(simulacion.personas_actual, 0, "El número de personas está fuera del rango (menor a 0)")
            self.assertLessEqual(simulacion.personas_actual, 10, "El número de personas está fuera del rango (mayor a 10)")

            self.assertGreaterEqual(simulacion.ventanas_actual, 0, "El estado de las ventanas está fuera del rango (menor a 0)")
            self.assertLessEqual(simulacion.ventanas_actual, 2, "El estado de las ventanas está fuera del rango (mayor a 2)")

            # Verificar que los cambios son graduales (sin saltos bruscos)
            self.assertLessEqual(
                abs(simulacion.temperatura_int_actual - temperatura_anterior), 5,
                "El cambio de temperatura es demasiado brusco"
            )
            self.assertLessEqual(
                abs(simulacion.humedad_actual - humedad_anterior), 10,
                "El cambio de humedad es demasiado brusco"
            )
            self.assertLessEqual(
                abs(simulacion.personas_actual - personas_anterior), 3,
                "El cambio en el número de personas es demasiado brusco"
            )
            self.assertLessEqual(
                abs(simulacion.ventanas_actual - ventanas_anterior), 1,
                "El cambio en el estado de las ventanas es demasiado brusco"
            )

            # Actualizar valores para la siguiente iteración
            temperatura_anterior = simulacion.temperatura_int_actual
            humedad_anterior = simulacion.humedad_actual
            personas_anterior = simulacion.personas_actual
            ventanas_anterior = simulacion.ventanas_actual

            # Imprimir resultados para mayor claridad
            print(f"Iteración {i + 1}:")
            print(f"  Temperatura: {simulacion.temperatura_int_actual}")
            print(f"  Humedad: {simulacion.humedad_actual}")
            print(f"  Personas: {simulacion.personas_actual}")
            print(f"  Ventanas: {simulacion.ventanas_actual}")
            print()

    def test_calculo_difuso(self):
        # Crear instancia de ControlDifuso
        controlador_difuso = ControlDifuso()

        # Entradas para probar
        temperatura_interior = 30  # Temperatura alta
        humedad = 20  # Humedad baja
        volumen = 10  # Volumen medio

        # Configurar las entradas en el sistema difuso
        controlador_difuso.simulacion.input['temperatura_interior'] = temperatura_interior
        controlador_difuso.simulacion.input['humedad'] = humedad
        controlador_difuso.simulacion.input['volumen'] = volumen

        # Ejecutar el cálculo difuso
        controlador_difuso.simulacion.compute()

        # Obtener las salidas
        salida_aire_acondicionado = controlador_difuso.simulacion.output['aire_acondicionado']
        salida_calefaccion = controlador_difuso.simulacion.output['calefaccion']
        salida_deshumidificador = controlador_difuso.simulacion.output['deshumidificador']

        # Imprimir las salidas
        print("Resultados del cálculo difuso:")
        print(f"  Entrada: Temperatura = {temperatura_interior}, Humedad = {humedad}, Volumen = {volumen}")
        print(f"  Salida Aire Acondicionado: {salida_aire_acondicionado}")
        print(f"  Salida Calefacción: {salida_calefaccion}")
        print(f"  Salida Deshumidificador: {salida_deshumidificador}")

        # Verificar coherencia con reglas definidas
        # Para alta temperatura y baja humedad, esperamos que:
        # - Aire acondicionado esté en un nivel alto
        # - Calefacción apagada
        # - Deshumidificador ajustado según volumen y humedad
            #     # Salidas esperadas: aire acondicionado bajo, calefacción apagada, deshumidificador apagado

        self.assertLessEqual(salida_aire_acondicionado, 37, "El nivel del aire acondicionado no es suficientemente bajo")
        self.assertLessEqual(salida_calefaccion, 1, "La calefacción debería estar apagada en este escenario")
        self.assertLessEqual(salida_deshumidificador, 1, "El deshumidificador debe tener un valor coherente")


if __name__ == '__main__':
    unittest.main()
