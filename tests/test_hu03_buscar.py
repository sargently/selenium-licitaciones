"""HU-03: Listar y buscar licitaciones."""
from pages.form_page import FormPage
from pages.licitaciones_page import LicitacionesPage
from pages.login_page import LoginPage


def _sembrar(driver, base_url):
    LoginPage(driver, base_url).iniciar_sesion()
    form = FormPage(driver, base_url)
    form.registrar(codigo="L-100", institucion="Alcaldía Santo Domingo", rnc="401111111")
    form.registrar(codigo="L-200", institucion="Ministerio de Salud", rnc="402222222", ncf="B0100000002")
    return LicitacionesPage(driver, base_url)


def test_hu03_buscar_camino_feliz(driver, base_url):
    lista = _sembrar(driver, base_url).buscar("Salud")
    assert lista.codigos() == ["L-200"]


def test_hu03_buscar_por_rnc(driver, base_url):
    lista = _sembrar(driver, base_url).buscar("401111111")
    assert lista.codigos() == ["L-100"]


def test_hu03_buscar_negativo_sin_resultados(driver, base_url):
    lista = _sembrar(driver, base_url).buscar("NoExiste999")
    assert lista.filas() == []
    assert "No hay licitaciones" in lista.texto_sin_resultados()


def test_hu03_buscar_limites_vacio_y_caracteres_especiales(driver, base_url):
    lista = _sembrar(driver, base_url).buscar("")  # vacío -> lista todo
    assert len(lista.filas()) == 2
    lista.buscar("'; DROP TABLE licitaciones;--")  # no debe romper ni borrar nada
    assert lista.filas() == []
    lista.buscar("")
    assert len(lista.filas()) == 2
