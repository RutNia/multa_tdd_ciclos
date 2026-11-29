from multa import calcular_multa

def test_sin_retraso_no_hay_multa():
    assert calcular_multa(0) == 0