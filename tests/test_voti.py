import pytest

from registro.voti import (
    media,
    voto_valido,
    esito,
    voto_massimo,
    voto_minimo
)


# TEST STUDENTE A - MEDIA

def test_media_normale():
    assert media([6, 8, 10]) == 8.00


def test_media_con_decimali():
    assert media([7, 8, 6]) == 7.00


def test_media_lista_vuota():
    with pytest.raises(ValueError):
        media([])


# TEST STUDENTE A - VOTO VALIDO

def test_voto_valido():
    assert voto_valido(8) is True


def test_voto_non_valido():
    assert voto_valido(11) is False


def test_voto_limite():
    assert voto_valido(1) is True
    assert voto_valido(10) is True


# TEST STUDENTE B - ESITO

def test_esito_promosso():
    assert esito([6, 7, 8]) == "Promosso"


def test_esito_insufficiente():
    assert esito([4, 5, 5]) == "Insufficiente"


def test_esito_lista_vuota():
    with pytest.raises(ValueError):
        esito([])


# TEST STUDENTE B - VOTO MASSIMO

def test_voto_massimo():
    assert voto_massimo([5, 8, 9, 6]) == 9


def test_voto_massimo_un_elemento():
    assert voto_massimo([7]) == 7


def test_voto_massimo_lista_vuota():
    with pytest.raises(ValueError):
        voto_massimo([])


# TEST STUDENTE B - VOTO MINIMO

def test_voto_minimo():
    assert voto_minimo([5, 8, 9, 6]) == 5


def test_voto_minimo_un_elemento():
    assert voto_minimo([7]) == 7


def test_voto_minimo_lista_vuota():
    with pytest.raises(ValueError):
        voto_minimo([])