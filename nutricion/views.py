from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone

from .models import Perfil, Registro


@login_required
def hoy(request):
    fecha_hoy = timezone.localdate()

    registros = (
        Registro.objects
        .filter(usuario=request.user, fecha=fecha_hoy)
        .select_related('alimento')
    )
    total = round(sum(r.kcal() for r in registros))

    # Agrupar por momento del día, en el orden de Registro.MOMENTO
    comidas = {}
    for clave, etiqueta in Registro.MOMENTO:
        lista = [r for r in registros if r.momento == clave]
        comidas[etiqueta] = {
            'registros': lista,
            'kcal': round(sum(r.kcal() for r in lista)),
        }

    # Puede que el usuario todavía no tenga perfil
    try:
        perfil = request.user.perfil
    except Perfil.DoesNotExist:
        perfil = None

    contexto = {
        'fecha': fecha_hoy,
        'perfil': perfil,
        'total': total,
        'comidas': comidas,
    }

    if perfil:
        plan = perfil.plan()
        restante = plan['kcal'] - total
        contexto.update({
            'plan': plan,
            'restante': restante,
            'exceso': -restante,
            'porcentaje': min(round(total * 100 / plan['kcal']), 100),
        })

    return render(request, 'nutricion/hoy.html', contexto)