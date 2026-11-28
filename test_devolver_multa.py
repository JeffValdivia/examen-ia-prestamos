from datetime import date

import pytest

from prestamos import calcular_multa, devolver


def prestamo(id_, devuelto=None, limite=date(2026, 11, 10)):
    return {"id": id_, "libro_id": "L1", "usuario": "Ana", "fecha_prestamo": date(2026, 10, 27),
            "fecha_limite": limite, "devuelto": devuelto, "renovado": False}


def test_devolver_guarda_la_fecha_y_devuelve_el_prestamo():
    lista = [prestamo(1), prestamo(2)]
    p = devolver(lista, 2, date(2026, 11, 5))
    assert p is lista[1] and p["devuelto"] == date(2026, 11, 5)
    assert lista[0]["devuelto"] is None


def test_devolver_id_inexistente_da_error():
    with pytest.raises(ValueError, match="^No existe el préstamo 7$"):
        devolver([prestamo(1)], 7, date(2026, 11, 5))


def test_devolver_lista_vacia_da_error():
    with pytest.raises(ValueError, match="^No existe el préstamo 1$"):
        devolver([], 1, date(2026, 11, 5))


def test_devolver_ya_devuelto_da_error():
    with pytest.raises(ValueError, match="^El préstamo 7 ya fue devuelto$"):
        devolver([prestamo(7, devuelto=date(2026, 11, 1))], 7, date(2026, 11, 5))


@pytest.mark.parametrize("devuelto, multa", [
    (date(2026, 11, 9), 0),     # un día antes
    (date(2026, 11, 10), 0),    # justo en la fecha límite
    (date(2026, 11, 11), 50),   # un día tarde
    (date(2026, 11, 29), 950),  # 19 días
    (date(2026, 11, 30), 1000), # 20 días = tope exacto
    (date(2026, 12, 1), 1000),  # 21 días, no pasa del tope
    (date(2027, 3, 1), 1000),   # muchísimos días
])
def test_calcular_multa(devuelto, multa):
    resultado = calcular_multa(prestamo(1, devuelto=devuelto))
    assert resultado == multa and isinstance(resultado, int)


def test_calcular_multa_no_devuelto_da_error():
    with pytest.raises(ValueError, match="^El préstamo 7 no ha sido devuelto$"):
        calcular_multa(prestamo(7))
