def calcular_multa(dias_retraso):
    if dias_retraso < 0:
        raise ValueError("Los días de retraso no pueden ser negativos")
    if dias_retraso > 5:
        return 5 * 0.25 + (dias_retraso - 5) * 0.50
    return dias_retraso * 0.25