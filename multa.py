TARIFA_HASTA_QUINTO_DIA = 0.25
TARIFA_DESDE_SEXTO_DIA = 0.50
DIAS_CON_TARIFA_BASICA = 5

def calcular_multa(dias_retraso):
    if dias_retraso < 0:
        raise ValueError("Los días de retraso no pueden ser negativos")
    if dias_retraso <= DIAS_CON_TARIFA_BASICA:
        return dias_retraso * TARIFA_HASTA_QUINTO_DIA
    multa_basica = DIAS_CON_TARIFA_BASICA * TARIFA_HASTA_QUINTO_DIA
    dias_adicionales = dias_retraso - DIAS_CON_TARIFA_BASICA
    return multa_basica + dias_adicionales * TARIFA_DESDE_SEXTO_DIA