from multa import calcular_multa

def test_sin_retraso_no_hay_multa():
    assert calcular_multa(0) == 0

def test_cinco_dias_cobra_025_por_dia():
    assert calcular_multa(5) == 1.25