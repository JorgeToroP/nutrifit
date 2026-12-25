from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone

from .calculos import calcular_tmb, calcular_gasto_diario
from .objetivos import crear_objetivo


class Perfil(models.Model):
    SEXO = [('H', 'Hombre'), ('M', 'Mujer')]
    ACTIVIDAD = [
        ('sedentario', 'Sedentario'),
        ('ligero', 'Ligero (1-3 días/semana)'),
        ('moderado', 'Moderado (3-5 días/semana)'),
        ('intenso', 'Intenso (6-7 días/semana)'),
        ('muy_intenso', 'Muy intenso (doble sesión)'),
    ]
    OBJETIVO = [
        ('definicion', 'Definición'),
        ('mantenimiento', 'Mantenimiento'),
        ('volumen', 'Volumen'),
    ]
    class Meta:
        verbose_name = 'perfil'
        verbose_name_plural = 'perfiles'

    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='perfil'
    )
    sexo = models.CharField(max_length=1, choices=SEXO)
    edad = models.PositiveSmallIntegerField(validators=[MinValueValidator(14)])
    altura = models.PositiveSmallIntegerField(help_text='En cm')
    peso = models.FloatField(validators=[MinValueValidator(30)], help_text='En kg')
    actividad = models.CharField(max_length=20, choices=ACTIVIDAD, default='moderado')
    objetivo = models.CharField(max_length=20, choices=OBJETIVO, default='mantenimiento')

    def __str__(self):
        return f'Perfil de {self.usuario}'

    # --- se unen Django y calculadoras ---
    def tmb(self):
        return calcular_tmb(self.peso, self.altura, self.edad, self.sexo)

    def gasto_diario(self):
        return calcular_gasto_diario(self.tmb(), self.actividad)

    def plan(self):
        return crear_objetivo(self.objetivo, self.peso).macros(self.gasto_diario())


class Alimento(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    kcal_100g = models.FloatField(validators=[MinValueValidator(0)])
    proteina_100g = models.FloatField(default=0, validators=[MinValueValidator(0)])
    grasa_100g = models.FloatField(default=0, validators=[MinValueValidator(0)])
    carbohidratos_100g = models.FloatField(default=0, validators=[MinValueValidator(0)])

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Registro(models.Model):
    MOMENTO = [
        ('desayuno', 'Desayuno'),
        ('comida', 'Comida'),
        ('merienda', 'Merienda'),
        ('cena', 'Cena'),
    ]

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='registros'
    )
    alimento = models.ForeignKey(Alimento, on_delete=models.PROTECT)
    fecha = models.DateField(default=timezone.localdate)
    momento = models.CharField(max_length=10, choices=MOMENTO)
    gramos = models.PositiveIntegerField(validators=[MinValueValidator(1)])

    class Meta:
        ordering = ['-fecha', 'momento']
            


    def __str__(self):
        return f'{self.fecha} · {self.momento} · {self.gramos} g de {self.alimento}'

    def kcal(self):
        return round(self.alimento.kcal_100g * self.gramos / 100, 1)