import pytest
from apartalo.reglas import puede_reprogramar_paquete


@pytest.mark.unitaria
def test_paquete_sin_reprogramaciones_se_puede_reprogramar():
    assert puede_reprogramar_paquete(reprogramaciones_hechas=0) is True


@pytest.mark.unitaria
def test_paquete_con_3_reprogramaciones_ya_no_se_reprograma():
    assert puede_reprogramar_paquete(reprogramaciones_hechas=3) is False


@pytest.mark.unitaria
def test_reprogramaciones_negativas_lanzan_error():
    with pytest.raises(ValueError):
        puede_reprogramar_paquete(reprogramaciones_hechas=-1)
