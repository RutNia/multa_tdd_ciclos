def calcular_multa(dias_retraso):
    if dias_retraso > 5:
        return 1.75
    return dias_retraso * 0.25