def cambio_de_sesion(horas_anticipacion):
    """R2: decide qué pasa si el alumno cambia o cancela una sesión.

    Regresa una tupla (resultado, cargo):
    - 24 horas o más: ("reprograma", 0)
    - 4 horas o más, pero menos de 24: ("reprograma", 80)
    - menos de 4 horas: ("pierde", 0)
    Lanza ValueError si las horas son negativas.
    """
    if horas_anticipacion < 0:
        raise ValueError("Las horas de anticipación no pueden ser negativas")
    if horas_anticipacion >= 24:
        return ("reprograma", 0)
    if horas_anticipacion < 4:
        return ("pierde", 0)
    return ("reprograma", 80)

def total_compra(sueltas, grupales, personas, paquetes, paquetes5=0):
    """R1: total de una compra en Lingo (cambio del Sprint 2, historia #24).

    total = sueltas × 320 + grupales × 190 × personas + paquetes × 2700 + paquetes5 × 1450
    Lanza ValueError si hay cantidades negativas o si una sesión
    grupal no tiene de 2 a 6 personas.
    """
    if sueltas < 0 or grupales < 0 or paquetes < 0 or paquetes5 < 0:
        raise ValueError("Las cantidades no pueden ser negativas")
    if grupales > 0:
        if personas < 2 or personas > 6:
            raise ValueError("Una sesión grupal debe tener de 2 a 6 personas")
    return 320 * sueltas + 190 * grupales * personas + 2700 * paquetes + 1450 * paquetes5


MAX_REPROGRAMACIONES_PAQUETE = 3


def puede_reprogramar_paquete(reprogramaciones_hechas):
    """R3: dice si un paquete (de 10 o de 5 sesiones) se puede reprogramar otra vez.

    Un paquete se puede reprogramar como máximo 3 veces (historia #6):
    - 0, 1 o 2 reprogramaciones hechas: True (se permite la siguiente)
    - 3 o más reprogramaciones hechas: False
    El cargo de cada reprogramación lo sigue decidiendo R2 (cambio_de_sesion).
    Lanza ValueError si el número no es un entero o es negativo.
    """
    es_entero = isinstance(reprogramaciones_hechas, int) and not isinstance(reprogramaciones_hechas, bool)
    if not es_entero or reprogramaciones_hechas < 0:
        raise ValueError("Las reprogramaciones deben ser un entero de 0 o más")
    return reprogramaciones_hechas < MAX_REPROGRAMACIONES_PAQUETE
