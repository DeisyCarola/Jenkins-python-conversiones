import pytest
import Conversion as con


def test_pulgadas_cm():
    assert con.centimetrosApulgadas(5.08) == 2
    assert con.pulgadasAcentimetros(2) == 5.08


def test_pies_metros():
    assert con.piesAmetros(10) == 3.048
    assert con.metrosApies(3.048) == 10


def test_millas_km():
    assert con.millasAkilometros(1) == 1.6093
    assert con.kilometrosAmillas(16.09344) == 10


def test_galones_litros():
    assert con.galonesAlitros(1) == 3.7854
    assert con.litrosAgalones(37.85411784) == 10


def test_libras_kg():
    assert con.librasAkilogramos(10) == 4.5359
    assert con.kilogramosAlibras(4.5359237) == 10
