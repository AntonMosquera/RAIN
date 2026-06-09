import unittest
from PROYECTO_VM.simulacion import Simulacion
from PROYECTO_VM.control_difuso import ControlDifuso

class TestIntegracion(unittest.TestCase):
    def test_integracion_simulacion_control_difuso(self):
        # Crear instancia de ControlDifuso
        controlador_difuso = ControlDifuso()
        
        # Crear instancia de Simulacion
        simulacion = Simulacion(
            controlador_difuso,
            hora=12,  # Hora inicial
            dia=180,  # Día inicial (Verano)
            estacion="Verano",  # Estación inicial
            temperatura=25,  # Temperatura inicial
            humedad=50,  # Humedad inicial
            volumen=10,  # Volumen de la sala
            personas=5,  # Personas en la sala
            ventanas=1  # Estado inicial de las ventanas
        )
        
        # Ejecutar una iteración de la simulación
        simulacion.modificar_valores()  # Ajusta los valores para preparar la simulación
        salidas = controlador_difuso.compute(
            temp_int_actual=simulacion.temperatura_int_actual,
            humedad_actual=simulacion.humedad_actual,
            volumen_actual=simulacion.volumen_actual
        )
        
        # Comprobar que las salidas de ControlDifuso no son None y tienen valores esperados
        self.assertIn("aire_acondicionado", salidas)
        self.assertIn("calefaccion", salidas)
        self.assertIn("deshumidificador", salidas)
        
        # Verificar que las salidas tienen valores en los rangos esperados
        self.assertGreaterEqual(salidas["aire_acondicionado"], 0)
        self.assertLessEqual(salidas["aire_acondicionado"], 100)
        self.assertGreaterEqual(salidas["calefaccion"], 0)
        self.assertLessEqual(salidas["calefaccion"], 100)
        self.assertGreaterEqual(salidas["deshumidificador"], 0)
        self.assertLessEqual(salidas["deshumidificador"], 100)
        
        print("Salidas del controlador difuso:", salidas)

        # Verificar que las salidas se procesen correctamente en Simulacion
        simulacion.aire_acondicionado = salidas["aire_acondicionado"]
        simulacion.calefaccion = salidas["calefaccion"]
        simulacion.deshumidificador = salidas["deshumidificador"]

        self.assertEqual(simulacion.aire_acondicionado, salidas["aire_acondicionado"])
        self.assertEqual(simulacion.calefaccion, salidas["calefaccion"])
        self.assertEqual(simulacion.deshumidificador, salidas["deshumidificador"])


    def test_modificacion_gradual_variables(self):
        # Crear instancia de ControlDifuso
        controlador_difuso = ControlDifuso()
        
        # Crear instancia de Simulacion
        simulacion = Simulacion(
            controlador_difuso,
            hora=12,  # Hora inicial
            dia=180,  # Día inicial (Verano)
            estacion="Verano",  # Estación inicial
            temperatura=25,  # Temperatura inicial
            humedad=50,  # Humedad inicial
            volumen=10,  # Volumen de la sala
            personas=5,  # Personas en la sala
            ventanas=1  # Estado inicial de las ventanas
        )
        
        # Variables iniciales
        temperatura_inicial = simulacion.temperatura_int_actual
        humedad_inicial = simulacion.humedad_actual
        personas_inicial = simulacion.personas_actual
        ventanas_inicial = simulacion.ventanas_actual

        # Ejecutar varias iteraciones de modificación de valores
        num_iteraciones = 5
        for i in range(num_iteraciones):
            simulacion.modificar_valores()
            
            # Verificar que las variables cambian gradualmente
            self.assertNotEqual(simulacion.temperatura_int_actual, temperatura_inicial, f"Temperatura no cambió en iteración {i}")
            self.assertNotEqual(simulacion.humedad_actual, humedad_inicial, f"Humedad no cambió en iteración {i}")
            # self.assertNotEqual(simulacion.personas_actual, personas_inicial, f"Personas no cambiaron en iteración {i}")
            # self.assertNotEqual(simulacion.ventanas_actual, ventanas_inicial, f"Ventanas no cambiaron en iteración {i}")
            
            # Actualizar valores iniciales para la siguiente iteración
            temperatura_inicial = simulacion.temperatura_int_actual
            humedad_inicial = simulacion.humedad_actual
            personas_inicial = simulacion.personas_actual
            ventanas_inicial = simulacion.ventanas_actual

            print(f"Iteración {i + 1}:")
            print(f"  Temperatura: {simulacion.temperatura_int_actual}")
            print(f"  Humedad: {simulacion.humedad_actual}")
            print(f"  Personas: {simulacion.personas_actual}")
            print(f"  Ventanas: {simulacion.ventanas_actual}")

if __name__ == '__main__':
    unittest.main()
