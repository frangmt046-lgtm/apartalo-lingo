import pytest
from apartalo.reglas import total_compra


# Sprint 2 (#24): el cliente pidió un paquete de 5 sesiones ($1 450) y grupales de 2 a 6 personas.
@pytest.mark.aceptacion
@pytest.mark.parametrize("sueltas, grupales, personas, paquetes, paquetes5, total", [
    (1, 0, 0, 0, 0, 320),
    (0, 1, 2, 0, 0, 380),
    (0, 1, 4, 0, 0, 760),
    (0, 1, 5, 0, 0, 950),     # valor límite nuevo: antes era inválido
    (0, 1, 6, 0, 0, 1140),    # valor límite nuevo: máximo de personas
    (0, 0, 0, 1, 0, 2700),
    (0, 0, 0, 0, 1, 1450),    # paquete de 5 sesiones
    (1, 1, 2, 1, 1, 4850),    # compra combinada con paquete de 5
])
def test_total_de_la_compra(sueltas, grupales, personas, paquetes, paquetes5, total):
    # Dado que un alumno compra <sueltas> sesiones sueltas, <grupales> sesiones grupales de <personas> personas,
    # <paquetes> paquetes de 10 y <paquetes5> paquetes de 5 (los datos vienen de la tabla)
    # Cuando paga su compra
    obtenido = total_compra(sueltas, grupales, personas, paquetes, paquetes5)
    # Entonces el total es de <total> pesos
    assert obtenido == total


@pytest.mark.aceptacion
@pytest.mark.parametrize("personas", [1, 7])
def test_grupal_fuera_de_rango_se_rechaza(personas):
    # Dado que un alumno compra 1 sesión grupal de <personas> personas
    grupales = 1
    # Cuando paga su compra
    # Entonces la app rechaza la compra con un error
    with pytest.raises(ValueError):
        total_compra(sueltas=0, grupales=grupales, personas=personas, paquetes=0)
