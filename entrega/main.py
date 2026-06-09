import simulacion as sm
import control_difuso as cd
import threading

if __name__ == "__main__":
    controlador_difuso = cd.ControlDifuso()
    simulacion = sm.Simulacion(controlador_difuso, 6, 270, "Invierno", 1, 1, 10, 2, 6)

# Crear hilos para escuchar las teclas y ejecutar la simulación
    hilo_teclas = threading.Thread(target=simulacion.escuchar_teclas)
    hilo_simulacion = threading.Thread(target=simulacion.simular)

    # Iniciar los hilos
    hilo_teclas.start()
    hilo_simulacion.start()


    # Esperar a que los hilos terminen (esto asegura que el programa principal no termine antes)
    hilo_simulacion.join()
    print("Hilo simulación terminado")
    simulacion.terminar_event.set()

    hilo_teclas.join()
