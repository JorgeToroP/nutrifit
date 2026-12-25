from django.contrib import admin

from .models import Perfil, Alimento, Registro


@admin.register(Alimento)
class AlimentoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'kcal_100g', 'proteina_100g', 'grasa_100g', 'carbohidratos_100g')
    search_fields = ('nombre',)


@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'sexo', 'edad', 'peso', 'actividad', 'objetivo', 'kcal_objetivo')
    list_filter = ('objetivo', 'actividad', 'sexo')

    @admin.display(description='Kcal objetivo')
    def kcal_objetivo(self, obj):
        return obj.plan()['kcal']


@admin.register(Registro)
class RegistroAdmin(admin.ModelAdmin):
    list_display = ('fecha', 'usuario', 'momento', 'alimento', 'gramos', 'kcal')
    list_filter = ('momento', 'usuario', 'fecha')
    search_fields = ('alimento__nombre',)
    date_hierarchy = 'fecha'
    autocomplete_fields = ('alimento',)
    