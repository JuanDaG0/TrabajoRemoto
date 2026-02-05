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
    """Calcula el porcentaje de grasa corporal"""
    


def calcular_tmb(peso, altura, edad, sexo):
    """Calcula la tasa metabólica basal"""
    


def calcular_calorias_adelgazar(tmb, actividad):
    """Calcula calorías diarias para adelgazar"""
    