import pytest
from multa import calcular_multa

def test_sin_retraso_no_hay_multa():
    assert calcular_multa(0) == 0

def test_cinco_dias_cobra_025_por_dia():
    assert calcular_multa(5) == 1.25

def test_seis_dias_cobra_050_desde_el_sexto():
    assert calcular_multa(6) == 1.75

def test_diez_dias_combina_ambas_tarifas():
    assert calcular_multa(10) == 3.75

def test_dias_negativos_lanzan_error():
    with pytest.raises(ValueError):
        calcular_multa(-1)