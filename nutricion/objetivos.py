"""Objetivos nutricionales con POO."""


class Objetivo:
    """Clase madre de los objetivos nutricionales: definición, mantenimiento y volumen."""
    nombre = 'Objetivo'          # atributos de CLASE: valores por defecto
    ajuste_kcal = 0
    proteina_por_kg = 1.6

    def __init__(self, peso):
        if peso <= 0:
            raise ValueError('El peso debe ser positivo')
        self.peso = peso         # atributo de INSTANCIA: propio de cada objeto

    def kcal_diarias(self, gasto):
        return round(gasto + self.ajuste_kcal)

    def macros(self, gasto):
        kcal = self.kcal_diarias(gasto)
        proteina = round(self.peso * self.proteina_por_kg)
        grasa = round(kcal * 0.25 / 9)                       # 25 % de las kcal
        carbohidratos = round((kcal - proteina * 4 - grasa * 9) / 4)
        return {
            'kcal': kcal,
            'proteina': proteina,
            'grasa': grasa,
            'carbohidratos': carbohidratos,
        }

    def consejo(self):
        raise NotImplementedError('Cada objetivo debe dar su consejo')

    def __str__(self):
        return f'{self.nombre} ({self.ajuste_kcal:+} kcal)'


class Definicion(Objetivo):
    nombre = 'Definición'
    ajuste_kcal = -500
    proteina_por_kg = 2.2

    def consejo(self):
        return 'Prioriza la proteína para no perder músculo.'


class Mantenimiento(Objetivo):
    nombre = 'Mantenimiento'

    def consejo(self):
        return 'Mantén la constancia: come lo que gastas.'


class Volumen(Objetivo):
    nombre = 'Volumen'
    proteina_por_kg = 1.8

    def __init__(self, peso, superavit=300):
        super().__init__(peso)          # reutiliza la validación del padre
        self.ajuste_kcal = superavit    # atributo de instancia que tapa al de clase

    def consejo(self):
        return 'Superávit moderado para ganar músculo y poca grasa.'


OBJETIVOS = {
    'definicion': Definicion,
    'mantenimiento': Mantenimiento,
    'volumen': Volumen,
}


def crear_objetivo(clave, peso):
    """Recibe un texto como 'volumen' y devuelve el objeto de la clase correcta."""
    if clave not in OBJETIVOS:
        raise ValueError(f'Objetivo no válido: {clave}')
    clase = OBJETIVOS[clave]
    return clase(peso)


if __name__ == '__main__':
    gasto = 2759
    for obj in [Definicion(80), Mantenimiento(80), Volumen(80, superavit=400)]:
        print(obj)
        print('  ', obj.macros(gasto))
        print('  ', obj.consejo())