import pytest
from nutricion.calculos import calcular_tmb, calcular_gasto_diario, calcular_objetivo


def test_tmb_hombre():
    assert calcular_tmb(80, 180, 30, 'H') == 1780


def test_tmb_mujer():
    # 600 + 1031.25 - 125 - 161
    assert calcular_tmb(60, 165, 25, 'M') == 1345.25


def test_gasto_diario_moderado():
    assert calcular_gasto_diario(1780, 'moderado') == pytest.approx(2759)


def test_objetivo_definicion():
    assert calcular_objetivo(2759, 'definicion') == 2259


def test_sexo_incorrecto_lanza_error():
    with pytest.raises(ValueError):
        calcular_tmb(80, 180, 30, 'X')


def test_peso_negativo_lanza_error():
    with pytest.raises(ValueError):
        calcular_tmb(-5, 180, 30, 'H')


def test_actividad_inexistente_lanza_error():
    with pytest.raises(ValueError):
        calcular_gasto_diario(1780, 'sofá')