"""HU-04: Editar licitación y flujo de estados."""
import pytest

from pages.form_page import FormPage
from pages.licitaciones_page import LicitacionesPage
from pages.login_page import LoginPage


def _abrir_edicion(driver, base_url):
    LoginPage(driver, base_url).iniciar_sesion()
    form = FormPage(driver, base_url)
    form.registrar()
    lista = LicitacionesPage(driver, base_url)
    lista.editar("OFI-2026-001")
    return form, lista


def test_hu04_editar_camino_feliz_avanza_estado(driver, base_url):
    form, lista = _abrir_edicion(driver, base_url)
    form.reescribir("institucion", "Ministerio Modificado").elegir_estado("Adjudicada").guardar()
    assert "actualizada correctamente" in form.mensajes("ok")
    assert lista.celda("OFI-2026-001", "estado") == "Adjudicada"
    assert "Ministerio Modificado" in lista.fila("OFI-2026-001").text


def test_hu04_editar_flujo_completo_hasta_pagada(driver, base_url):
    form, lista = _abrir_edicion(driver, base_url)
    for estado in ("Adjudicada", "Facturada", "Pagada"):
        form.elegir_estado(estado).guardar()
        assert lista.celda("OFI-2026-001", "estado") == estado
        if estado != "Pagada":
            lista.editar("OFI-2026-001")


@pytest.mark.parametrize("destino", ["Facturada", "Pagada"], ids=["salta_a_facturada", "salta_a_pagada"])
def test_hu04_editar_negativo_salto_de_estado(driver, base_url, destino):
    """No se puede saltar etapas: En evaluación -> Facturada/Pagada está prohibido."""
    form, _ = _abrir_edicion(driver, base_url)
    form.elegir_estado(destino).guardar()
    assert "Transición de estado no permitida" in form.mensajes("error")


def test_hu04_editar_negativo_institucion_vacia(driver, base_url):
    form, _ = _abrir_edicion(driver, base_url)
    form.reescribir("institucion", "").guardar()
    assert "institución es obligatoria" in form.mensajes("error")


def test_hu04_editar_limites_monto_maximo_y_excedido(driver, base_url):
    form, lista = _abrir_edicion(driver, base_url)
    form.reescribir("monto", "1000000000").guardar()
    assert "excede el máximo" in form.mensajes("error")
    form.reescribir("monto", "999999999.99").guardar()
    assert "actualizada correctamente" in form.mensajes("ok")
    assert lista.celda("OFI-2026-001", "monto") == "999999999.99"


def test_hu04_editar_limites_anular_desde_cualquier_estado_salvo_pagada(driver, base_url):
    form, lista = _abrir_edicion(driver, base_url)
    form.elegir_estado("Anulada").guardar()
    assert lista.celda("OFI-2026-001", "estado") == "Anulada"
    lista.editar("OFI-2026-001")
    form.elegir_estado("Adjudicada").guardar()  # una anulada no revive
    assert "Transición de estado no permitida" in form.mensajes("error")
