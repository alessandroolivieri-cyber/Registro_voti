from registro.voti import media


def test_media_normale():
    assert media([7, 8, 6]) == 7


def test_media_con_decimali():
    assert media([7, 8, 9]) == 8


def test_media_lista_vuota():
    import pytest
    with pytest.raises(ValueError):
        media([])