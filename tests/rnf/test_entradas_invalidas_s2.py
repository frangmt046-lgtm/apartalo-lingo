"""RNF #22 (Robustez), agregado a la DoD del Sprint 2:
el 100 % de las entradas inválidas se rechaza con ValueError, sin que la app se cierre.
Cubre las entradas nuevas del Sprint 2: el paquete de 5, el rango de 2 a 6 personas y R3."""
import pytest
from apartalo.reglas import cambio_de_sesion, puede_reprogramar_paquete, total_compra

ENTRADAS_INVALIDAS = [
    (total_compra, dict(sueltas=0, grupales=1, personas=7, paquetes=0)),
    (total_compra, dict(sueltas=0, grupales=1, personas=1, paquetes=0)),
    (total_compra, dict(sueltas=0, grupales=0, personas=0, paquetes=0, paquetes5=-1)),
    (cambio_de_sesion, dict(horas_anticipacion=-0.5)),
    (puede_reprogramar_paquete, dict(reprogramaciones_hechas=-3)),
    (puede_reprogramar_paquete, dict(reprogramaciones_hechas=2.5)),
    (puede_reprogramar_paquete, dict(reprogramaciones_hechas="tres")),
    (puede_reprogramar_paquete, dict(reprogramaciones_hechas=True)),
]


@pytest.mark.rnf
@pytest.mark.parametrize("funcion, entrada", ENTRADAS_INVALIDAS)
def test_entrada_invalida_se_rechaza_con_mensaje(funcion, entrada):
    with pytest.raises(ValueError) as error:
        funcion(**entrada)
    assert str(error.value) != ""   # siempre hay un mensaje para el usuario


@pytest.mark.rnf
def test_la_app_sigue_funcionando_despues_de_entradas_invalidas():
    for funcion, entrada in ENTRADAS_INVALIDAS:
        try:
            funcion(**entrada)
        except ValueError:
            pass
    # después de rechazar todo lo inválido, una compra válida sigue funcionando
    assert total_compra(sueltas=1, grupales=0, personas=0, paquetes=0, paquetes5=1) == 1770
