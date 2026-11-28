import pytest
from apartalo.reglas import puede_reprogramar_paquete


@pytest.mark.aceptacion
@pytest.mark.parametrize("hechas, permitido", [
    (0, True),
    (2, True),    # valor límite: la 3.ª reprogramación todavía se permite
    (3, False),   # valor límite: ya usó sus 3 reprogramaciones
    (4, False),
])
def test_limite_de_reprogramaciones_del_paquete(hechas, permitido):
    # Dado que un alumno ya reprogramó <hechas> veces sesiones de su paquete
    reprogramaciones = hechas
    # Cuando pide reprogramar otra sesión del paquete
    respuesta = puede_reprogramar_paquete(reprogramaciones)
    # Entonces la app responde que <permitido> se puede reprogramar
    assert respuesta is permitido
