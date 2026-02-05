"""
Calculadora de Salud - Equipo
"""

def calcular_imc(peso, altura):
    """Calcula el Índice de Masa Corporal"""
    


def calcular_grasa_corporal(imc, edad):
    """Calcula el porcentaje de grasa corporal"""

   def calcular_porcentaje_grasa(imc, edad, genero):
    if genero == "masculino":
        valor_genero = 10.8
    else:
        valor_genero = 0

    porcentaje_grasa = (1.2 * imc) + (0.23 * edad) - 5.4 - valor_genero
    return porcentaje_grasa

def calcular_tmb(peso, altura, edad, sexo):
    """Calcula la tasa metabólica basal"""
    


def calcular_calorias_adelgazar(tmb, actividad):
    """Calcula calorías diarias para adelgazar"""
    