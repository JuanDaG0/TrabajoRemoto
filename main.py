"""
Calculadora de Salud - Equipo
"""

def calcular_imc(peso, altura):
    imc = peso / (altura * altura)
    return imc


print("CALCULADORA DE IMC")

peso = float(input("Ingresa tu peso en kilogramos: "))
altura = float(input("Ingresa tu altura en metros: "))

imc = calcular_imc(peso, altura)

print("Tu IMC es:", round(imc, 2))

if imc < 18.5:
    print("Clasificación: Bajo peso")
elif imc < 25:
    print("Clasificación: Peso normal")
elif imc < 30:
    print("Clasificación: Sobrepeso")
else:
    print("Clasificación: Obesidad")

def calcular_grasa_corporal(imc, edad): 
    """Calcula el Índice de Masa Corporal"""
    return peso / (altura ** 2)


def calcular_grasa_corporal(imc, edad, genero):
    """Calcula el porcentaje de grasa corporal"""
    if genero == "masculino":
        valor_genero = 10.8
    else:
        valor_genero = 0

    porcentaje_grasa = (1.2 * imc) + (0.23 * edad) - 5.4 - valor_genero
    return porcentaje_grasa


def calcular_tmb(peso, altura, edad, sexo):
    """Calcula la tasa metabólica basal"""
    altura_cm = altura * 100

    tmb = (10 * peso) + (6.25 * altura_cm) - (5 * edad) + sexo

    return float(tmb)

def calcular_tmb_segun_actvadad_fisica (sexo, peso, edad, altura, fator_activadad):
    """Calcula la tasa metabólica basal según el nivel de actividad física"""
    tmb = calcular_tmb(peso, altura, edad, sexo)
    calorias_diarias = tmb * fator_activadad
    return calorias_diarias

def calcular_calorias_adelgazar(tmb, actividad):
    """Calcula calorías diarias para adelgazar"""
    pass
