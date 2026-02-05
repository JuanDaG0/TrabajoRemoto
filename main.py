"""
Calculadora de Salud - Equipo
"""

def calcular_imc(peso, altura):
    """Calcula el Índice de Masa Corporal"""
    


def calcular_grasa_corporal(imc, edad):
    """Calcula el porcentaje de grasa corporal"""
    


def calcular_tmb(peso, altura, edad, sexo):
    """Calcula la tasa metabólica basal"""

    altura_cm = altura*100

    tmb = (10 * peso) + (6.25 * altura_cm) - (5 * edad) + sexo

    return float(tmb)
    


def calcular_calorias_adelgazar(tmb, actividad):
    """Calcula calorías diarias para adelgazar"""
    