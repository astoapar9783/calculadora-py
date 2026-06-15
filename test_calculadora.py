from calculadora import sumar, restar, multiplicar, dividir
import pytest


def test_sumar():
    assert sumar(3, 4) == 7
    assert sumar(-1, 1) == 0


def test_restar():
    assert restar(10, 3) == 7
    assert restar(0, 5) == -5


def test_multiplicar():
    assert multiplicar(2, 6) == 12
    assert multiplicar(-3, 4) == -12


def test_dividir():
    assert dividir(15, 3) == 5.0
    assert dividir(7, 2) == 3.5


def test_dividir_entre_cero():
    with pytest.raises(ValueError):
        dividir(5, 0)
