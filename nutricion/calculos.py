"""Calculadoras de NutriFit. Python."""

FACTORES_ACTIVIDAD = {
    'sedentario': 1.2,
    'ligero': 1.375,
    'moderado': 1.55,
    'intenso': 1.725,
    'muy_intenso': 1.9,
}

AJUSTE_OBJETIVO = {
    'definicion': -500,
    'mantenimiento': 0,
    'volumen': 300,
}


def calcular_tmb(peso, altura, edad, sexo):
    """Calorías en reposo (Mifflin-St Jeor). peso en kg, altura en cm."""
    if peso <= 0 or altura <= 0 or edad <= 0:
        raise ValueError('Peso, altura y edad deben ser positivos')

    base = 10 * peso + 6.25 * altura - 5 * edad

    if sexo == 'H':
        return base + 5
    elif sexo == 'M':
        return base - 161
    else:
        raise ValueError("El sexo debe ser 'H' o 'M'")


def calcular_gasto_diario(tmb, actividad):
    """TMB multiplicada por el factor de actividad."""
    if actividad not in FACTORES_ACTIVIDAD:
        raise ValueError(f'Actividad no válida: {actividad}')
    return tmb * FACTORES_ACTIVIDAD[actividad]


def calcular_objetivo(gasto, objetivo):
    """Calorías diarias recomendadas según el objetivo, redondeadas."""
    if objetivo not in AJUSTE_OBJETIVO:
        raise ValueError(f'Objetivo no válido: {objetivo}')
    return round(gasto + AJUSTE_OBJETIVO[objetivo])


if __name__ == '__main__':
    try:
        peso = float(input('Peso (kg): '))
        altura = float(input('Altura (cm): '))
        edad = int(input('Edad: '))
        sexo = input('Sexo (H/M): ').upper()
        actividad = input(f'Actividad {list(FACTORES_ACTIVIDAD)}: ')
        objetivo = input(f'Objetivo {list(AJUSTE_OBJETIVO)}: ')

        tmb = calcular_tmb(peso, altura, edad, sexo)
        gasto = calcular_gasto_diario(tmb, actividad)
        kcal = calcular_objetivo(gasto, objetivo)

        print(f'TMB: {tmb:.0f} kcal')
        print(f'Gasto diario: {gasto:.0f} kcal')
        print(f'Para {objetivo}: {kcal} kcal/día')
    except ValueError as e:
        print(f'Error: {e}')