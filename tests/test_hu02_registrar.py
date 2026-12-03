"""HU-02: Registrar licitación (RNC, NCF, ITBIS, monto, fecha límite)."""
import csv
from pathlib import Path

import pytest

from pages.form_page import FormPage, fecha
from pages.licitaciones_page import LicitacionesPage
from pages.login_page import LoginPage

DATA = Path(__file__).parent / "data"


def leer(nombre):
    with open(DATA / nombre, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _sesion(driver, base_url):
    LoginPage(driver, base_url).iniciar_sesion()
    return FormPage(driver, base_url), LicitacionesPage(driver, base_url)


# ---------- Camino feliz ----------
def test_hu02_registrar_camino_feliz(driver, base_url):
    form, lista = _sesion(driver, base_url)
    form.registrar()
    assert "registrada correctamente" in form.mensajes("ok")
    assert lista.codigos() == ["OFI-2026-001"]
    assert lista.celda("OFI-2026-001", "estado") == "En evaluación"


@pytest.mark.parametrize("c", leer("itbis_casos.csv"), ids=lambda c: c["descripcion"][:25].replace(" ", "_"))
def test_hu02_registrar_itbis_calculado(driver, base_url, c):
    """El ITBIS (18 %) y el total se calculan automáticamente con redondeo half-up."""
    form, lista = _sesion(driver, base_url)
    form.registrar(monto=c["monto"])
    assert lista.celda("OFI-2026-001", "itbis") == c["itbis"]
    assert lista.celda("OFI-2026-001", "total") == c["total"]


# ---------- Pruebas negativas ----------
def test_hu02_registrar_negativo_campos_vacios(driver, base_url):
    form, _ = _sesion(driver, base_url)
    form.nueva().guardar()
    err = form.mensajes("error")
    for esperado in ("código del proceso es obligatorio", "institución es obligatoria", "RNC debe tener",
                     "NCF debe tener", "monto debe ser un número válido", "fecha límite debe tener"):
        assert esperado in err


def test_hu02_registrar_negativo_codigo_duplicado(driver, base_url):
    form, _ = _sesion(driver, base_url)
    form.registrar()
    form.registrar()
    assert "Ya existe una licitación con ese código" in form.mensajes("error")


@pytest.mark.parametrize("c", [c for c in leer("ncf_casos.csv")], ids=lambda c: c["descripcion"][:30].replace(" ", "_"))
def test_hu02_registrar_ncf_formato(driver, base_url, c):
    form, lista = _sesion(driver, base_url)
    form.registrar(ncf=c["ncf"])
    if c["valido"] == "si":
        assert "registrada correctamente" in form.mensajes("ok")
        assert lista.celda("OFI-2026-001", "estado") == "En evaluación"
    else:
        assert "NCF debe tener el formato" in form.mensajes("error")
        assert form.sigue_en_formulario()


# ---------- Pruebas de límites ----------
@pytest.mark.parametrize("c", leer("rnc_casos.csv"), ids=lambda c: c["descripcion"][:30].replace(" ", "_"))
def test_hu02_registrar_limites_rnc(driver, base_url, c):
    """Límites del RNC: 8, 9, 10, 11 y 12 dígitos y caracteres no numéricos."""
    form, _ = _sesion(driver, base_url)
    form.registrar(rnc=c["rnc"])
    if c["valido"] == "si":
        assert "registrada correctamente" in form.mensajes("ok")
    else:
        assert "RNC debe tener 9 u 11 dígitos" in form.mensajes("error")


@pytest.mark.parametrize(
    "monto,debe_registrar",
    [("0.01", True), ("999999999.99", True), ("0", False), ("-5", False), ("1000000000", False), ("abc", False)],
    ids=["minimo_0.01", "maximo", "cero", "negativo", "excede_maximo", "texto"],
)
def test_hu02_registrar_limites_monto(driver, base_url, monto, debe_registrar):
    form, _ = _sesion(driver, base_url)
    form.registrar(monto=monto)
    if debe_registrar:
        assert "registrada correctamente" in form.mensajes("ok")
    else:
        assert form.mensajes("error") != ""
        assert form.sigue_en_formulario()


@pytest.mark.parametrize("dias,debe_registrar", [(0, True), (1, True), (-1, False)],
                         ids=["hoy_ok", "manana_ok", "ayer_rechazada"])
def test_hu02_registrar_limites_fecha_limite(driver, base_url, dias, debe_registrar):
    form, _ = _sesion(driver, base_url)
    form.registrar(fecha_limite=fecha(dias))
    if debe_registrar:
        assert "registrada correctamente" in form.mensajes("ok")
    else:
        assert "fecha límite no puede ser anterior a hoy" in form.mensajes("error")


def test_hu02_registrar_limites_institucion_50_y_51(driver, base_url):
    form, _ = _sesion(driver, base_url)
    form.registrar(codigo="L-50", institucion="I" * 50)
    assert "registrada correctamente" in form.mensajes("ok")
    form.registrar(codigo="L-51", institucion="I" * 51)
    assert "no puede exceder 50 caracteres" in form.mensajes("error")
