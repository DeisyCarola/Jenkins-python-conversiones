"""Conversiones de medidas (ejercicio U4_9 Agentes en Jenkins)."""


def centimetrosApulgadas(cm):
    pulgadas = cm / 2.54
    return round(pulgadas, 4)


def pulgadasAcentimetros(pulgadas):
    cm = pulgadas * 2.54
    return round(cm, 4)


def piesAmetros(pies):
    metros = pies * 0.3048
    return round(metros, 4)


def metrosApies(metros):
    pies = metros / 0.3048
    return round(pies, 4)


def millasAkilometros(millas):
    km = millas * 1.609344
    return round(km, 4)


def kilometrosAmillas(km):
    millas = km / 1.609344
    return round(millas, 4)


def galonesAlitros(galones):
    litros = galones * 3.785411784
    return round(litros, 4)


def litrosAgalones(litros):
    galones = litros / 3.785411784
    return round(galones, 4)


def librasAkilogramos(libras):
    kg = libras * 0.45359237
    return round(kg, 4)


def kilogramosAlibras(kg):
    libras = kg / 0.45359237
    return round(libras, 4)
