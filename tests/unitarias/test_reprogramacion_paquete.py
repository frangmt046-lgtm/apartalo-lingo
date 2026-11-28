import pytest
from apartalo.reglas import puede_reprogramar_paquete


@pytest.mark.unitaria
def test_paquete_sin_reprogramaciones_se_puede_reprogramar():
    assert puede_reprogramar_paquete(reprogramaciones_hechas=0) is True
