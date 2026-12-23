import pytest
from nutricion.objetivos import (
    Objetivo, Definicion, Mantenimiento, Volumen, crear_objetivo,
)


def test_definicion_kcal_y_macros():
    d = Definicion(80)
    assert d.macros(2759) == {
        'kcal': 2259, 'proteina': 176, 'grasa': 63, 'carbohidratos': 247,
    }


def test_mantenimiento_hereda_proteina_del_padre():
    assert Mantenimiento(80).macros(2759)['proteina'] == 128   # 80 * 1.6


def test_volumen_superavit_por_defecto_y_personalizado():
    assert Volumen(80).kcal_diarias(2759) == 3059
    assert Volumen(80, superavit=500).kcal_diarias(2759) == 3259


def test_volumen_valida_peso_gracias_a_super():
    with pytest.raises(ValueError):
        Volumen(0)


def test_polimorfismo_todos_dan_consejo():
    for obj in [Definicion(70), Mantenimiento(70), Volumen(70)]:
        assert isinstance(obj, Objetivo)
        assert isinstance(obj.consejo(), str)


def test_objetivo_base_no_da_consejo():
    with pytest.raises(NotImplementedError):
        Objetivo(70).consejo()


def test_crear_objetivo_devuelve_la_clase_correcta():
    obj = crear_objetivo('definicion', 80)
    assert isinstance(obj, Definicion)
    assert str(obj) == 'Definición (-500 kcal)'


def test_crear_objetivo_clave_invalida():
    with pytest.raises(ValueError):
        crear_objetivo('perder_barriga', 80)