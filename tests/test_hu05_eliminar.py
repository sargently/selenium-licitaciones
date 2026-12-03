"""HU-05: Eliminar licitación, cerrar sesión y proteger rutas."""
from pages.form_page import FormPage
from pages.licitaciones_page import LicitacionesPage
from pages.login_page import LoginPage


def test_hu05_eliminar_camino_feliz(driver, base_url):
    LoginPage(driver, base_url).iniciar_sesion()
    FormPage(driver, base_url).registrar()
    lista = LicitacionesPage(driver, base_url)
    lista.eliminar("OFI-2026-001")
    assert "eliminada correctamente" in lista.mensajes("ok")
    assert lista.filas() == []


def test_hu05_eliminar_negativo_sin_sesion_no_accede(driver, base_url):
    """Sin iniciar sesión, las rutas protegidas redirigen al login."""
    pagina = LoginPage(driver, base_url)
    pagina.abrir("/licitaciones")
    assert "/login" in pagina.url
    pagina.abrir("/licitaciones/nueva")
    assert "/login" in pagina.url


def test_hu05_eliminar_limites_ultimo_registro_y_cierre_de_sesion(driver, base_url):
    LoginPage(driver, base_url).iniciar_sesion()
    form = FormPage(driver, base_url)
    form.registrar(codigo="L-1")
    form.registrar(codigo="L-2", ncf="B0100000002")
    lista = LicitacionesPage(driver, base_url)
    lista.eliminar("L-1")
    assert lista.codigos() == ["L-2"]  # eliminar una no afecta a las demás
    lista.eliminar("L-2")
    assert lista.filas() == []
    assert lista.texto_sin_resultados()
    lista.cerrar_sesion()
    assert "/login" in lista.url
