from django.urls import path

from . import views

urlpatterns = [
    path('', views.hoy, name='hoy'),
]