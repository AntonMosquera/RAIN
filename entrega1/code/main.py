import simulacion as sm
import control_difuso as cd

if __name__ == "__main__":
    controlador_difuso = cd.ControlDifuso()
    simulacion = sm.Simulacion(controlador_difuso)
    simulacion.simular()